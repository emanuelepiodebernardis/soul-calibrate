"""The training loop the larger runs need (docs/40): data that does not fit in memory, mixed precision, checkpoints
that resume exactly, several GPUs or machines, and a record of every run.

``Trainer`` takes any ``nn.Module`` whose ``forward(batch_x)`` returns logits and a ``Dataset`` of ``(x, y)``:

* **Data**: ``EmbeddingDataset`` reads embeddings from a memory-mapped ``.npy`` file (millions of clips without
  loading them); ``WaveDataset`` reads audio files on demand, resamples, crops or pads to a fixed length and applies
  augmentation that keeps the feeling (gain, shift, noise at a random signal-to-noise ratio, speed).
* **Mixed precision**: bfloat16 autocast on CPU and on recent GPUs, float16 with a gradient scaler on older GPUs.
* **Optimisation**: AdamW, linear warm-up then cosine decay, gradient accumulation, gradient clipping, optional
  exponential moving average of the weights (often the better model to keep).
* **Checkpoints**: model, optimiser, scheduler, scaler, EMA, epoch, best score and every random state, written
  atomically; ``resume=True`` continues exactly where a run stopped (a test checks that a resumed run ends with the
  same weights as an uninterrupted one).
* **Distributed**: launched with ``torchrun --nproc_per_node N``, it uses DistributedDataParallel and a distributed
  sampler; only rank 0 writes checkpoints and logs. Without ``torchrun`` it is a single process.
* **Record**: every run writes ``runs/<name>/log.jsonl``, one line per epoch, and ``run.json`` with the
  configuration, its hash, the git commit, library versions and the device, so a result can always be traced back.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import platform
import random
import subprocess
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F
from torch.utils.data import DataLoader, Dataset


# ------------------------------------------------------------------------------------------------ data

class EmbeddingDataset(Dataset):
    """Embeddings in a memory-mapped .npy file (or an array) and integer labels."""

    def __init__(self, X, y, index=None):
        self.X = np.load(X, mmap_mode="r") if isinstance(X, (str, Path)) else X
        self.y = np.asarray(y)
        self.index = np.arange(len(self.y)) if index is None else np.asarray(index)

    def __len__(self):
        return len(self.index)

    def __getitem__(self, i):
        j = self.index[i]
        return torch.as_tensor(np.asarray(self.X[j], np.float32)), int(self.y[j])


class WaveDataset(Dataset):
    """Audio files read on demand, at ``sr``, cropped or padded to ``seconds``; augmented when ``train``."""

    def __init__(self, paths, y, sr: int = 16000, seconds: float = 3.0, train: bool = False, seed: int = 0,
                 snr_db: tuple = (10.0, 30.0), speed: tuple = (0.9, 1.1)):
        self.paths, self.y = list(paths), np.asarray(y)
        self.sr, self.n = sr, int(sr * seconds)
        self.train, self.seed, self.snr_db, self.speed = train, seed, snr_db, speed
        self.epoch = 0

    def __len__(self):
        return len(self.paths)

    def _load(self, p):
        import librosa
        w, _ = librosa.load(p, sr=self.sr)
        return w.astype(np.float32)

    def __getitem__(self, i):
        w = self._load(self.paths[i])
        rng = np.random.default_rng([self.seed, self.epoch, i])
        if self.train:
            w = augment(w, rng, self.sr, self.snr_db, self.speed)
        if len(w) >= self.n:
            start = int(rng.integers(0, len(w) - self.n + 1)) if self.train else (len(w) - self.n) // 2
            w = w[start:start + self.n]
        else:
            w = np.pad(w, (0, self.n - len(w)))
        return torch.as_tensor(w), int(self.y[i])


def augment(w: np.ndarray, rng: np.random.Generator, sr: int = 16000, snr_db=(10.0, 30.0),
            speed=(0.9, 1.1)) -> np.ndarray:
    """Changes that leave the feeling alone: loudness, a little speed, background noise at a random SNR."""
    s = rng.uniform(*speed)
    if abs(s - 1) > 1e-3:
        idx = np.arange(0, len(w) - 1, s)
        w = np.interp(idx, np.arange(len(w)), w).astype(np.float32)
    w = w * rng.uniform(0.6, 1.4)
    power = float(np.mean(w ** 2)) + 1e-10
    snr = rng.uniform(*snr_db)
    return (w + rng.normal(0, math.sqrt(power / 10 ** (snr / 10)), len(w))).astype(np.float32)


# ------------------------------------------------------------------------------------------------ config

@dataclass
class TrainerConfig:
    name: str = "run"
    out: str = "runs"
    epochs: int = 20
    batch: int = 32
    lr: float = 1e-3
    weight_decay: float = 1e-2
    warmup: float = 0.05              # share of steps
    accumulate: int = 1
    clip: float = 5.0
    label_smoothing: float = 0.05
    class_weights: list | None = None
    precision: str = "auto"           # auto | fp32 | bf16 | fp16
    ema: float = 0.0                  # e.g. 0.999; 0 turns it off
    patience: int = 0                 # early stopping on validation loss; 0 turns it off
    workers: int = 0
    seed: int = 0
    resume: bool = False
    save_every: int = 1
    extra: dict = field(default_factory=dict)

    def hash(self) -> str:
        d = asdict(self) | {"resume": None, "out": None}
        return hashlib.sha1(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()[:10]


# ------------------------------------------------------------------------------------------------ distributed

def dist_info() -> tuple[int, int, int]:
    """(rank, world size, local rank) from torchrun's environment; (0, 1, 0) when run as a single process."""
    return int(os.environ.get("RANK", 0)), int(os.environ.get("WORLD_SIZE", 1)), int(os.environ.get("LOCAL_RANK", 0))


def setup_distributed() -> tuple[int, int, torch.device]:
    rank, world, local = dist_info()
    if world > 1 and not torch.distributed.is_initialized():
        backend = "nccl" if torch.cuda.is_available() else "gloo"
        torch.distributed.init_process_group(backend)
    if torch.cuda.is_available():
        torch.cuda.set_device(local)
        return rank, world, torch.device("cuda", local)
    return rank, world, torch.device("cpu")


def seed_everything(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def _git_commit() -> str | None:
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                              cwd=Path(__file__).parent, timeout=5).stdout.strip() or None
    except Exception:
        return None


# ------------------------------------------------------------------------------------------------ trainer

class Trainer:
    def __init__(self, model: nn.Module, train: Dataset, val: Dataset | None = None,
                 cfg: TrainerConfig | None = None, params=None):
        self.cfg = cfg or TrainerConfig()
        self.rank, self.world, self.device = setup_distributed()
        seed_everything(self.cfg.seed + self.rank)
        self.dir = Path(self.cfg.out) / self.cfg.name
        if self.rank == 0:
            self.dir.mkdir(parents=True, exist_ok=True)
        self.model = model.to(self.device)
        self.module = self.model
        if self.world > 1:
            self.model = nn.parallel.DistributedDataParallel(
                self.model, device_ids=[self.device.index] if self.device.type == "cuda" else None,
                find_unused_parameters=True)
        self.train_ds, self.val_ds = train, val
        g = torch.Generator().manual_seed(self.cfg.seed)
        self.sampler = (torch.utils.data.distributed.DistributedSampler(train, self.world, self.rank,
                                                                        seed=self.cfg.seed)
                        if self.world > 1 else None)
        self.train_dl = DataLoader(train, self.cfg.batch, shuffle=self.sampler is None, sampler=self.sampler,
                                   num_workers=self.cfg.workers, generator=g, drop_last=False)
        self.val_dl = DataLoader(val, self.cfg.batch * 2, num_workers=self.cfg.workers) if val is not None else None
        trainable = params if params is not None else [p for p in self.module.parameters() if p.requires_grad]
        self.opt = torch.optim.AdamW(trainable, lr=self.cfg.lr, weight_decay=self.cfg.weight_decay) \
            if not (trainable and isinstance(trainable[0], dict)) else torch.optim.AdamW(trainable,
                                                                                       weight_decay=self.cfg.weight_decay)
        steps = max(1, self.cfg.epochs * math.ceil(len(self.train_dl) / self.cfg.accumulate))
        warm = max(1, int(steps * self.cfg.warmup))
        self.sched = torch.optim.lr_scheduler.LambdaLR(
            self.opt, lambda s: min(1.0, (s + 1) / warm) * 0.5 * (1 + math.cos(math.pi * min(1.0, s / steps))))
        self.dtype = self._precision()
        self.scaler = torch.amp.GradScaler("cuda", enabled=self.dtype == torch.float16)
        self.ema = ({k: v.detach().clone().float() for k, v in self.module.state_dict().items()}
                    if self.cfg.ema > 0 else None)
        self.weights = torch.tensor(self.cfg.class_weights, device=self.device) if self.cfg.class_weights else None
        self.epoch, self.best, self.bad, self.history = 0, float("inf"), 0, []
        if self.cfg.resume and (self.dir / "last.pt").exists():
            self.load(self.dir / "last.pt")

    def _precision(self):
        """None means float32. Auto: bfloat16 on GPUs that have it, float16 (with a scaler) on older GPUs, float32 on
        CPU, where bfloat16 autocast is often slower than it saves."""
        p, cuda = self.cfg.precision, self.device.type == "cuda"
        if p == "fp32" or (p == "auto" and not cuda):
            return None
        if p == "bf16" or (p == "auto" and torch.cuda.is_bf16_supported()):
            return torch.bfloat16
        return torch.float16 if cuda else torch.bfloat16

    # ---------------------------------------------------------------------------------- loop
    def _loss(self, x, y):
        with torch.autocast(self.device.type, dtype=self.dtype or torch.float32, enabled=self.dtype is not None):
            logits = self.model(x)
        return F.cross_entropy(logits.float(), y, self.weights, label_smoothing=self.cfg.label_smoothing)

    def train_epoch(self) -> float:
        self.model.train()
        if self.sampler is not None:
            self.sampler.set_epoch(self.epoch)
        if hasattr(self.train_ds, "epoch"):
            self.train_ds.epoch = self.epoch
        total, n = 0.0, 0
        self.opt.zero_grad(set_to_none=True)
        for i, (x, y) in enumerate(self.train_dl):
            x, y = x.to(self.device), y.to(self.device)
            loss = self._loss(x, y) / self.cfg.accumulate
            self.scaler.scale(loss).backward()
            if (i + 1) % self.cfg.accumulate == 0 or i + 1 == len(self.train_dl):
                self.scaler.unscale_(self.opt)
                torch.nn.utils.clip_grad_norm_([p for g in self.opt.param_groups for p in g["params"]], self.cfg.clip)
                self.scaler.step(self.opt)
                self.scaler.update()
                self.opt.zero_grad(set_to_none=True)
                self.sched.step()
                if self.ema is not None:
                    with torch.no_grad():
                        for k, v in self.module.state_dict().items():
                            if v.dtype.is_floating_point:
                                self.ema[k].mul_(self.cfg.ema).add_(v.float(), alpha=1 - self.cfg.ema)
            total += loss.item() * self.cfg.accumulate * len(y)
            n += len(y)
        return total / max(n, 1)

    @torch.no_grad()
    def evaluate(self, dl=None) -> dict:
        dl = dl or self.val_dl
        self.model.eval()
        losses, correct, n = 0.0, 0, 0
        for x, y in dl:
            x, y = x.to(self.device), y.to(self.device)
            with torch.autocast(self.device.type, dtype=self.dtype or torch.float32, enabled=self.dtype is not None):
                logits = self.module(x).float()
            losses += F.cross_entropy(logits, y, reduction="sum").item()
            correct += (logits.argmax(-1) == y).sum().item()
            n += len(y)
        return {"loss": losses / max(n, 1), "accuracy": correct / max(n, 1)}

    def fit(self, until: int | None = None) -> list[dict]:
        """Train to ``cfg.epochs`` (or stop after epoch ``until``, as a preempted job would)."""
        if self.rank == 0:
            self._write_run()
        stop = min(self.cfg.epochs, until or self.cfg.epochs)
        while self.epoch < stop:
            t = time.perf_counter()
            tr = self.train_epoch()
            row = {"epoch": self.epoch + 1, "train_loss": tr, "lr": self.sched.get_last_lr()[0],
                   "seconds": time.perf_counter() - t}
            if self.val_dl is not None:
                v = self.evaluate()
                row |= {"val_loss": v["loss"], "val_accuracy": v["accuracy"]}
                improved = v["loss"] < self.best - 1e-4
                if improved:
                    self.best, self.bad = v["loss"], 0
                    if self.rank == 0:
                        self._save(self.dir / "best.pt")
                else:
                    self.bad += 1
            self.epoch += 1
            self.history.append(row)
            if self.rank == 0:
                with open(self.dir / "log.jsonl", "a", encoding="utf-8") as f:
                    f.write(json.dumps(row) + "\n")
                if self.epoch % self.cfg.save_every == 0:
                    self._save(self.dir / "last.pt")
            if self.cfg.patience and self.bad >= self.cfg.patience:
                break
        if self.world > 1:
            torch.distributed.barrier()
        return self.history

    def use_best(self) -> None:
        """Load the weights with the best validation loss (or the EMA weights, when kept)."""
        if (self.dir / "best.pt").exists():
            ck = torch.load(self.dir / "best.pt", map_location=self.device, weights_only=False)
            self.module.load_state_dict(ck["ema"] if ck.get("ema") is not None else ck["model"])

    # ---------------------------------------------------------------------------------- state
    def _state(self) -> dict:
        return {"model": self.module.state_dict(), "opt": self.opt.state_dict(), "sched": self.sched.state_dict(),
                "scaler": self.scaler.state_dict(), "ema": self.ema, "epoch": self.epoch, "best": self.best,
                "bad": self.bad, "history": self.history, "config": asdict(self.cfg),
                "rng": {"python": random.getstate(), "numpy": np.random.get_state(),
                        "torch": torch.get_rng_state(), "loader": self.train_dl.generator.get_state()
                        if self.train_dl.generator is not None else None}}

    def _save(self, path: Path) -> None:
        tmp = path.with_suffix(".tmp")
        torch.save(self._state(), tmp)
        os.replace(tmp, path)                      # atomic: a crash never leaves a half-written checkpoint

    def load(self, path: Path) -> None:
        ck = torch.load(path, map_location=self.device, weights_only=False)
        self.module.load_state_dict(ck["model"])
        self.opt.load_state_dict(ck["opt"])
        self.sched.load_state_dict(ck["sched"])
        self.scaler.load_state_dict(ck["scaler"])
        self.ema = ck["ema"]
        self.epoch, self.best, self.bad, self.history = ck["epoch"], ck["best"], ck["bad"], ck["history"]
        random.setstate(ck["rng"]["python"])
        np.random.set_state(ck["rng"]["numpy"])
        torch.set_rng_state(ck["rng"]["torch"])
        if ck["rng"]["loader"] is not None and self.train_dl.generator is not None:
            self.train_dl.generator.set_state(ck["rng"]["loader"])

    def _write_run(self) -> None:
        info = {"config": asdict(self.cfg), "config_hash": self.cfg.hash(), "git": _git_commit(),
                "torch": torch.__version__, "numpy": np.__version__, "python": platform.python_version(),
                "device": str(self.device), "world_size": self.world,
                "precision": str(self.dtype) if self.dtype else "fp32",
                "trainable_parameters": sum(p.numel() for p in self.module.parameters() if p.requires_grad),
                "train_examples": len(self.train_ds), "val_examples": len(self.val_ds) if self.val_ds else 0}
        (self.dir / "run.json").write_text(json.dumps(info, indent=1, default=str), encoding="utf-8")
