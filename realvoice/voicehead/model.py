"""The head, its temperature, and the personal adapters (docs/39).

Shape of the head, on a frozen speech embedding ``x`` (768 numbers for emotion2vec+ base):

    x ─ standardise ─ Dropout ─ Linear(d, hidden) ─ GELU ─ Dropout ─ Linear(hidden, 3) = z ─ fixed basis Q = logits
                                                                                    │
                                                                       voice_features (the signature space)

The 3-dimensional ``z`` is the space of the logits themselves, in a fixed orthonormal basis: four states have three
degrees of freedom (logits are defined up to a constant), so nothing is lost, and the same numbers serve the
classifier and the person's voice signature (``anchors.SignatureModel``). With ``hidden=0`` the head is exactly a
multinomial logistic regression (the E31 head), trained as one: convex, full batch, L-BFGS. The temperature ``T`` is fitted after training on speakers the
head has never heard, so the probabilities mean what they say.

A personal adapter changes a few numbers for one person and starts as "no change" (all zeros), so with no answers the
reading is exactly the generic one:

=========  =======================================================  ==========================================
level      what it learns                                           parameters (hidden 256, d 768)
=========  =======================================================  ==========================================
bias       how often this person is in each state, as heard        4
affine     how their voice moves in the signature space             3×3 + 3 + 4 = 16
lora       also how their voice differs in the embedding itself    16 + rank × hidden, 1,040 at rank 4
=========  =======================================================  ==========================================

LoRA here keeps its down-projection A fixed (random, seeded) and learns only B, as in LoRA-FA: half the numbers, and
with a dozen answers the half that matters. Nothing of the shared head is ever changed for one person.
"""

from __future__ import annotations

import torch
from torch import nn

from . import STATES


class VoiceHead(nn.Module):
    def __init__(self, in_dim: int, hidden: int = 256, proj: int = 3, n_states: int = len(STATES),
                 dropout: float = 0.2):
        super().__init__()
        # hidden = 0 is the linear head (the E31 head, with the same 3-dimensional bottleneck): chosen when there are
        # too few speakers for a network to beat it (train.fit_generic picks on held-out speakers)
        self.in_dim, self.hidden, self.proj_dim, self.n_states = in_dim, hidden or in_dim, proj, n_states
        self.linear = hidden == 0
        # standardisation learnt from the training clips (as E31's StandardScaler), not a per-clip LayerNorm, which
        # would erase how loud or how high a whole clip is, the very cues of activation
        self.register_buffer("mu", torch.zeros(in_dim))
        self.register_buffer("sd", torch.ones(in_dim))
        self.drop_in = nn.Identity() if self.linear else nn.Dropout(dropout)
        self.fc = nn.Identity() if self.linear else nn.Linear(in_dim, hidden)
        self.act = nn.Identity() if self.linear else nn.GELU()
        self.drop = nn.Identity() if self.linear else nn.Dropout(dropout)
        self.proj = nn.Linear(self.hidden, proj)
        if proj == n_states - 1:
            # the signature space *is* the space of the logits: four states have three degrees of freedom (logits are
            # defined up to a constant), so a fixed orthonormal basis Q loses nothing and keeps z interpretable
            q = torch.linalg.qr(torch.cat([torch.ones(n_states, 1), torch.eye(n_states)[:, :proj]], 1))[0][:, 1:]
            self.register_buffer("Q", q.contiguous())
            self.cls = None
            self.cls_bias = nn.Parameter(torch.zeros(n_states))
        else:
            self.register_buffer("Q", None)
            self.cls = nn.Linear(proj, n_states)
            self.cls_bias = None
        self.register_buffer("log_t", torch.zeros(()))          # temperature, fitted after training

    @property
    def temperature(self) -> float:
        return float(self.log_t.exp())

    def set_scaler(self, X) -> None:
        X = torch.as_tensor(X, dtype=torch.float32)
        self.mu.copy_(X.mean(0))
        self.sd.copy_(X.std(0).clamp_min(1e-6))

    def norm(self, x: torch.Tensor) -> torch.Tensor:
        return (x - self.mu) / self.sd

    def features(self, x: torch.Tensor, adapter: "PersonalAdapter | None" = None) -> torch.Tensor:
        """The signature space z (what goes to ``Reading.voice_features``)."""
        xn = self.drop_in(self.norm(x))
        h = self.fc(xn)
        if adapter is not None and adapter.lora_a is not None:
            h = h + xn @ adapter.lora_a.T @ adapter.lora_b.T
        z = self.proj(self.drop(self.act(h)))
        if adapter is not None and adapter.affine is not None:
            z = z + z @ adapter.affine.T + adapter.shift
        return z

    def forward(self, x: torch.Tensor, adapter: "PersonalAdapter | None" = None,
                calibrated: bool = True) -> torch.Tensor:
        z = self.features(x, adapter)
        logits = z @ self.Q.T + self.cls_bias if self.cls is None else self.cls(z)
        if adapter is not None:
            logits = logits + adapter.bias
        return logits / self.log_t.exp() if calibrated else logits

    def n_params(self) -> int:
        return sum(p.numel() for p in self.parameters())


class PersonalAdapter(nn.Module):
    """A few numbers that belong to one person; zero means 'no change'."""

    LEVELS = ("bias", "affine", "lora")

    def __init__(self, head: VoiceHead, level: str = "affine", rank: int = 4):
        super().__init__()
        if level not in self.LEVELS:
            raise ValueError(f"unknown adapter level {level!r}; expected one of {self.LEVELS}")
        self.level = level
        self.bias = nn.Parameter(torch.zeros(head.n_states))
        self.affine = self.shift = self.lora_b = None
        self.register_buffer("lora_a", None)
        if level in ("affine", "lora"):
            self.affine = nn.Parameter(torch.zeros(head.proj_dim, head.proj_dim))
            self.shift = nn.Parameter(torch.zeros(head.proj_dim))
        if level == "lora":
            g = torch.Generator().manual_seed(0)
            self.lora_a = torch.randn(rank, head.in_dim, generator=g) / head.in_dim ** 0.5   # fixed, seeded
            self.lora_b = nn.Parameter(torch.zeros(head.hidden, rank))   # zero: starts as no change

    def penalty(self) -> torch.Tensor:
        """Distance from 'no change' (L2-SP): the person's answers have to earn every step away from the generic head."""
        ps = [self.bias] + [p for p in (self.affine, self.shift, self.lora_b) if p is not None]
        return sum((p ** 2).sum() for p in ps)

    def n_params(self) -> int:
        """Numbers learnt and stored for the person (A is a fixed, seeded projection: never stored)."""
        return sum(p.numel() for p in self.parameters())

    def state(self) -> dict:
        """What is stored for the person: a few lists of numbers, saved with the engine's state."""
        return {k: v.detach().tolist() for k, v in self.named_parameters()} | {"level": self.level}

    @classmethod
    def from_state(cls, head: VoiceHead, d: dict) -> "PersonalAdapter":
        rank = len(d["lora_b"][0]) if "lora_b" in d else 4
        a = cls(head, d["level"], rank)
        with torch.no_grad():
            for k, p in a.named_parameters():
                if k in d:
                    p.copy_(torch.tensor(d[k]))
        return a
