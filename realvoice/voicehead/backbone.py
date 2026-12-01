"""Fine-tuning the top of the speech model itself (docs/39, E70). Optional: for a team with recordings and a GPU.

The head (``model``) reads a *frozen* embedding. This module goes one step further: it unfreezes the top ``n`` layers
of a self-supervised speech encoder (wav2vec 2.0, HuBERT, WavLM from Hugging Face; any module that maps a waveform to
a sequence of hidden states and exposes its transformer layers), with

* **layer-wise learning-rate decay**: the top layer learns at the head's rate times ``decay``, the one below at
  ``decay²`` and so on, so general knowledge of speech in the lower layers is kept;
* **attention pooling** over time instead of a plain mean: the moments that carry the feeling weigh more;
* **augmentation** that keeps the feeling: gain, small time shifts, background noise;
* the **same head, temperature and personal adapters** as the frozen route, so everything downstream (the reader,
  the engine, the signature) is unchanged.

This changes the shared model and is done once, on many speakers, never for one person on the phone. For one person
the adapters are enough and far safer (``train.personalise``). E70 compares the two routes on the same speakers.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

from .model import VoiceHead


@dataclass
class BackboneConfig:
    unfreeze_top: int = 2
    lr_head: float = 1e-3
    lr_top: float = 5e-5
    layer_decay: float = 0.8
    epochs: int = 10
    batch: int = 8
    weight_decay: float = 1e-2
    augment: bool = True
    seed: int = 0


class AttentionPool(nn.Module):
    def __init__(self, dim: int):
        super().__init__()
        self.score = nn.Linear(dim, 1)

    def forward(self, h: torch.Tensor, mask: torch.Tensor | None = None) -> torch.Tensor:
        s = self.score(h).squeeze(-1)
        if mask is not None:
            s = s.masked_fill(~mask, float("-inf"))
        return (torch.softmax(s, -1).unsqueeze(-1) * h).sum(1)


class TinyEncoder(nn.Module):
    """A small waveform encoder with the same interface as the real ones, for tests: conv front end, then layers."""

    def __init__(self, dim: int = 64, layers: int = 4):
        super().__init__()
        self.front = nn.Sequential(nn.Conv1d(1, dim, 400, 160), nn.GELU(), nn.Conv1d(dim, dim, 3, 2), nn.GELU())
        self.layers = nn.ModuleList(nn.TransformerEncoderLayer(dim, 4, dim * 2, 0.1, batch_first=True)
                                    for _ in range(layers))
        self.dim = dim

    def forward(self, wave: torch.Tensor) -> torch.Tensor:
        h = self.front(wave.unsqueeze(1)).transpose(1, 2)
        for layer in self.layers:
            h = layer(h)
        return h


class HFEncoder(nn.Module):
    """Wraps a Hugging Face speech encoder (needs ``transformers`` and a download on first use)."""

    def __init__(self, name: str = "facebook/wav2vec2-base"):
        super().__init__()
        from transformers import AutoModel
        self.model = AutoModel.from_pretrained(name)
        self.layers = self.model.encoder.layers
        self.dim = self.model.config.hidden_size

    def forward(self, wave: torch.Tensor) -> torch.Tensor:
        wave = (wave - wave.mean(-1, keepdim=True)) / (wave.std(-1, keepdim=True) + 1e-7)
        return self.model(wave).last_hidden_state


class SpeechClassifier(nn.Module):
    def __init__(self, encoder: nn.Module, head: VoiceHead | None = None):
        super().__init__()
        self.encoder = encoder
        self.pool = AttentionPool(encoder.dim)
        self.head = head or VoiceHead(encoder.dim, hidden=128)

    def embed(self, wave: torch.Tensor) -> torch.Tensor:
        return self.pool(self.encoder(wave))

    def forward(self, wave: torch.Tensor, adapter=None, calibrated: bool = True) -> torch.Tensor:
        return self.head(self.embed(wave), adapter, calibrated)


def _augment(w: torch.Tensor, g: torch.Generator) -> torch.Tensor:
    gain = torch.empty(len(w), 1).uniform_(0.7, 1.3, generator=g)
    shift = int(torch.randint(-800, 801, (1,), generator=g))
    w = torch.roll(w * gain, shift, dims=1)
    return w + 0.005 * torch.randn(w.shape, generator=g)


def param_groups(model: SpeechClassifier, cfg: BackboneConfig) -> list[dict]:
    """Freeze the encoder, unfreeze its top layers with decaying learning rates."""
    for p in model.encoder.parameters():
        p.requires_grad_(False)
    groups = [{"params": list(model.head.parameters()) + list(model.pool.parameters()), "lr": cfg.lr_head}]
    n = len(model.encoder.layers)
    for depth, i in enumerate(range(n - 1, max(n - 1 - cfg.unfreeze_top, -1), -1)):
        ps = list(model.encoder.layers[i].parameters())
        for p in ps:
            p.requires_grad_(True)
        groups.append({"params": ps, "lr": cfg.lr_top * cfg.layer_decay ** depth})
    return groups


def finetune(model: SpeechClassifier, wave: np.ndarray, y: np.ndarray, cfg: BackboneConfig | None = None,
             val: tuple[np.ndarray, np.ndarray] | None = None) -> dict:
    cfg = cfg or BackboneConfig()
    torch.manual_seed(cfg.seed)
    g = torch.Generator().manual_seed(cfg.seed)
    opt = torch.optim.AdamW(param_groups(model, cfg), weight_decay=cfg.weight_decay)
    W, Y = torch.as_tensor(wave), torch.as_tensor(y, dtype=torch.long)
    hist = []
    for _ in range(cfg.epochs):
        model.train()
        perm = torch.randperm(len(W), generator=g)
        tot = 0.0
        for i in range(0, len(W), cfg.batch):
            b = perm[i:i + cfg.batch]
            xb = _augment(W[b], g) if cfg.augment else W[b]
            loss = F.cross_entropy(model(xb, calibrated=False), Y[b], label_smoothing=0.05)
            opt.zero_grad()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0)
            opt.step()
            tot += loss.item() * len(b)
        hist.append(tot / len(W))
    model.eval()
    out = {"train_loss": hist, "trainable": sum(p.numel() for p in model.parameters() if p.requires_grad),
           "total": sum(p.numel() for p in model.parameters())}
    if val is not None:
        with torch.no_grad():
            pred = model(torch.as_tensor(val[0])).argmax(-1).numpy()
        out["val_accuracy"] = float(np.mean(pred == val[1]))
    return out


@torch.no_grad()
def embed_all(model: SpeechClassifier, wave: np.ndarray, batch: int = 16) -> np.ndarray:
    """Pooled embeddings, to train the frozen-route head on the same encoder (the E70 comparison)."""
    model.eval()
    return np.concatenate([model.embed(torch.as_tensor(wave[i:i + batch])).numpy()
                           for i in range(0, len(wave), batch)])
