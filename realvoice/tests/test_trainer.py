"""Tests for the training loop (docs/40): exact resume, mixed precision, two-process DDP on CPU, run records."""

import json
import os
import sys
from pathlib import Path

import numpy as np
import pytest

torch = pytest.importorskip("torch")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from voicehead import data as D  # noqa: E402
from voicehead.model import VoiceHead  # noqa: E402
from voicehead.trainer import EmbeddingDataset, Trainer, TrainerConfig, WaveDataset, augment  # noqa: E402


def _data():
    d = D.embeddings(speakers=6, dim=32, seed=3)
    tr = d["spk"] != "s05"
    return d, EmbeddingDataset(d["X"], d["y"], np.where(tr)[0]), EmbeddingDataset(d["X"], d["y"], np.where(~tr)[0])


def _model(d):
    torch.manual_seed(0)
    h = VoiceHead(32, 32)
    h.set_scaler(d["X"])
    return h


def test_training_learns_and_writes_a_traceable_record(tmp_path):
    d, tr, va = _data()
    t = Trainer(_model(d), tr, va, TrainerConfig(name="a", out=str(tmp_path), epochs=6, batch=32, ema=0.9, patience=0))
    hist = t.fit()
    assert hist[-1]["train_loss"] < hist[0]["train_loss"]
    run = json.loads((tmp_path / "a" / "run.json").read_text())
    assert run["config_hash"] and run["trainable_parameters"] > 0 and run["train_examples"] == len(tr)
    assert len((tmp_path / "a" / "log.jsonl").read_text().splitlines()) == 6
    assert (tmp_path / "a" / "best.pt").exists() and (tmp_path / "a" / "last.pt").exists()
    t.use_best()


def test_a_resumed_run_ends_exactly_like_an_uninterrupted_one(tmp_path):
    d, tr, va = _data()
    full = Trainer(_model(d), tr, va, TrainerConfig(name="full", out=str(tmp_path), epochs=4, batch=16))
    full.fit()
    part = Trainer(_model(d), tr, va, TrainerConfig(name="part", out=str(tmp_path), epochs=4, batch=16))
    part.fit(until=2)                                     # stopped half way, as a preempted job
    again = Trainer(_model(d), tr, va, TrainerConfig(name="part", out=str(tmp_path), epochs=4, batch=16, resume=True))
    assert again.epoch == 2
    again.fit()
    for k, v in full.module.state_dict().items():
        assert torch.allclose(v, again.module.state_dict()[k], atol=1e-6), k


def test_bfloat16_and_gradient_accumulation_run(tmp_path):
    d, tr, va = _data()
    t = Trainer(_model(d), tr, va, TrainerConfig(name="b", out=str(tmp_path), epochs=2, batch=8, accumulate=4,
                                                 precision="bf16"))
    assert t.dtype == torch.bfloat16
    t.fit()
    assert np.isfinite(t.history[-1]["val_loss"])


def test_wave_dataset_crops_pads_and_augments_reproducibly(tmp_path):
    sf = pytest.importorskip("soundfile")
    pytest.importorskip("librosa")  # WaveDataset decodes its files with librosa
    a = D.audio(speakers=1, clips_per_state=1, seconds=1.0)
    paths = []
    for i, w in enumerate(a["wave"]):
        p = tmp_path / f"{i}.wav"
        sf.write(p, w, a["sr"])
        paths.append(str(p))
    ds = WaveDataset(paths, a["y"], seconds=2.0, train=True)
    x1, _ = ds[0]
    x2, _ = ds[0]
    assert x1.shape == (32000,) and torch.equal(x1, x2)
    w = augment(a["wave"][0], np.random.default_rng(0))
    assert np.isfinite(w).all()


def _ddp_worker(rank, world, port, out):
    os.environ.update(RANK=str(rank), WORLD_SIZE=str(world), LOCAL_RANK=str(rank), MASTER_ADDR="127.0.0.1",
                      MASTER_PORT=str(port))
    d, tr, va = _data()
    t = Trainer(_model(d), tr, va, TrainerConfig(name="ddp", out=out, epochs=2, batch=16))
    t.fit()
    w = torch.cat([p.detach().flatten() for p in t.module.parameters()])
    torch.save(w, Path(out) / f"w{rank}.pt")
    torch.distributed.destroy_process_group()


def test_two_process_ddp_on_cpu_keeps_replicas_identical(tmp_path):
    import socket
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    torch.multiprocessing.spawn(_ddp_worker, args=(2, port, str(tmp_path)), nprocs=2, join=True)
    w0, w1 = torch.load(tmp_path / "w0.pt"), torch.load(tmp_path / "w1.pt")
    assert torch.allclose(w0, w1)
    assert len((tmp_path / "ddp" / "log.jsonl").read_text().splitlines()) == 2    # only rank 0 writes


def test_robustness_perturbations_hit_their_targets():
    from e71_robustness import CONDITIONS, perturb
    rng = np.random.default_rng(0)
    w = np.sin(np.linspace(0, 400 * np.pi, 16000)).astype(np.float32)
    noisy = perturb(w, rng, snr=10)
    snr = 10 * np.log10(np.mean(w ** 2) / np.mean((noisy - w) ** 2))
    assert abs(snr - 10) < 0.5
    assert len(perturb(w, rng, speed=1.1)) < len(w) < len(perturb(w, rng, speed=0.9))
    assert len(perturb(w, rng, half=True)) == len(w) // 2
    assert set(CONDITIONS) >= {"clean", "noise 5 dB", "first half only"}
