"""The object the app calls for every voice note (docs/39).

    reader = VoiceReader.load("voicehead_model")          # shared head, the same for everyone
    reader.enroll(embedding)                              # first days: the person's usual voice (no label)
    voice, features = reader.read(embedding)              # every voice note
    reader.answer(embedding, "tense")                     # when the person names the state
    reader.adapt()                                        # now and then, on the phone: kept only if it helps

    Reading(user, when, voice=voice, voice_features=features, text=..., heart_rate=...)   # into the engine

``read`` returns exactly the two inputs the engine takes from a voice note: calibrated probabilities over the four
states (``Reading.voice``) and the signature-space point (``Reading.voice_features``, 3 numbers). The engine then
weighs voice against words, face and body (``FusionHead``), and the person's signature against the population
(``SignatureModel``), as before. What the person teaches stays in a few numbers that can be saved with the engine.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import torch

from . import STATES
from .model import PersonalAdapter, VoiceHead
from .train import AdaptConfig, personalise


class VoiceReader:
    def __init__(self, head: VoiceHead, population: list[list[float]] | None = None,
                 adapt: AdaptConfig | None = None, min_enrollment: int = 3, max_answers: int = 200,
                 halflife: float | None = 30.0):
        self.head = head.eval()
        self.population = np.asarray(population if population is not None else
                                     np.zeros((head.n_states, head.proj_dim)), float)
        self.cfg = adapt or AdaptConfig()
        self.min_enrollment = min_enrollment
        self.max_answers = max_answers
        # the person's usual voice: a running baseline that forgets with a half-life of ``halflife`` clips, so it
        # follows where and how they record now (E71: a baseline from clean clips lost the benefit in noise)
        self.halflife = halflife
        self._n, self._mean, self._m2 = 0, np.zeros(head.in_dim), np.zeros(head.in_dim)
        self.answers: list[tuple[np.ndarray, int]] = []
        self.adapter: PersonalAdapter | None = None
        self.last_adapt: dict = {}

    # -------------------------------------------------------------------------------- the person's usual voice
    def enroll(self, embedding: np.ndarray) -> None:
        """An unlabeled clip of the person (the fixed sentence, or any voice note): updates their baseline."""
        e = self._check(embedding)
        self._n += 1
        # Welford's update while there are few clips; past the half-life, an exponentially weighted one
        rate = 1.0 / self._n
        if self.halflife and self._n > self.halflife:
            rate = 1 - 0.5 ** (1 / self.halflife)
        d = e - self._mean
        self._mean += rate * d
        if rate == 1.0 / self._n:
            self._m2 += d * (e - self._mean)
        else:
            var = self._m2 / max(self._n - 2, 1)
            var = (1 - rate) * (var + rate * d * d)
            self._m2 = var * max(self._n - 1, 1)

    @property
    def ready(self) -> bool:
        return self._n >= self.min_enrollment

    def _normalise(self, e: np.ndarray) -> np.ndarray:
        if not self.ready:
            return e        # before a baseline exists the head sees raw input; the probabilities say how unsure it is
        sd = np.sqrt(self._m2 / max(self._n - 1, 1)) + 1e-6
        return (e - self._mean) / sd

    def _check(self, embedding) -> np.ndarray:
        e = np.asarray(embedding, float).reshape(-1)
        if e.shape[0] != self.head.in_dim:
            raise ValueError(f"embedding has {e.shape[0]} numbers, the head expects {self.head.in_dim}")
        if not np.all(np.isfinite(e)):
            raise ValueError("embedding has non-finite values")
        return e

    # -------------------------------------------------------------------------------- reading
    @torch.no_grad()
    def read(self, embedding) -> tuple[dict[str, float], list[float]]:
        x = torch.as_tensor(self._normalise(self._check(embedding)), dtype=torch.float32)[None]
        p = torch.softmax(self.head(x, self.adapter), -1)[0].numpy()
        z = self.head.features(x, self.adapter)[0].numpy()
        return {s: float(p[i]) for i, s in enumerate(STATES)}, z.tolist()

    # -------------------------------------------------------------------------------- learning the person
    def answer(self, embedding, state: str) -> None:
        if state not in STATES:
            raise ValueError(f"unknown state {state!r}")
        self.answers.append((self._check(embedding), STATES.index(state)))
        self.answers = self.answers[-self.max_answers:]

    def adapt(self, seed: int = 0) -> dict:
        """Fine-tune the personal adapter on the answers so far; keep it only if it helps on unseen answers."""
        if not self.answers:
            self.last_adapt = {"kept": False, "why": "no answers"}
            return self.last_adapt
        X = np.stack([self._normalise(e) for e, _ in self.answers]).astype(np.float32)
        y = np.array([k for _, k in self.answers])
        a, info = personalise(self.head, X, y, self.cfg, seed)
        if a is not None:
            self.adapter = a
        self.last_adapt = info | {"answers": len(y)}
        return self.last_adapt

    @staticmethod
    def engine_config(**overrides):
        """How the engine should take this voice channel (E69): the head already knows the person (baseline,
        adapter) and is calibrated, so the voice signature is added at a quarter weight instead of replacing it;
        replacing it, the docs/29 default for a generic voice model, lowered 'right when speaking' from 1.00 to 0.80."""
        import sys
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "engine"))
        from soulcal.engine import EngineConfig
        return EngineConfig(**({"signature_replaces_voice": False, "signature_weight": 0.25} | overrides))

    def signature_population(self) -> np.ndarray:
        """Population directions for ``anchors.SignatureModel(n_features=3, population=...)``."""
        return self.population

    # -------------------------------------------------------------------------------- saving
    def save(self, folder: str | Path) -> None:
        """Shared head as TorchScript (``head.pt``) plus its numbers; the person's part as small JSON."""
        f = Path(folder)
        f.mkdir(parents=True, exist_ok=True)
        torch.save({"state": self.head.state_dict(), "in_dim": self.head.in_dim,
                    "hidden": 0 if self.head.linear else self.head.hidden,
                    "proj": self.head.proj_dim, "population": self.population.tolist()}, f / "head.pt")
        scripted = torch.jit.trace(self.head, torch.zeros(1, self.head.in_dim))
        scripted.save(str(f / "head_scripted.pt"))
        person = {"n": self._n, "mean": self._mean.tolist(), "m2": self._m2.tolist(),
                  "adapter": self.adapter.state() if self.adapter is not None else None}
        (f / "person.json").write_text(json.dumps(person), encoding="utf-8")

    def export_onnx(self, path: str | Path, with_adapter: bool = True) -> Path:
        """The head (and the person's adapter, if any) as ONNX: probabilities and signature-space point from an
        embedding already normalised by the person's baseline. Runs with ONNX Runtime on iOS and Android."""
        adapter = self.adapter if with_adapter else None

        class _Export(torch.nn.Module):
            def __init__(self, head, adapter):
                super().__init__()
                self.head, self.adapter = head, adapter

            def forward(self, x):
                return torch.softmax(self.head(x, self.adapter), -1), self.head.features(x, self.adapter)

        path = Path(path)
        torch.onnx.export(_Export(self.head.eval(), adapter).eval(), torch.zeros(1, self.head.in_dim), str(path),
                          input_names=["embedding"], output_names=["voice", "voice_features"],
                          dynamic_axes={"embedding": {0: "batch"}, "voice": {0: "batch"}, "voice_features": {0: "batch"}},
                          opset_version=17, dynamo=False)
        return path

    @classmethod
    def load(cls, folder: str | Path, adapt: AdaptConfig | None = None) -> "VoiceReader":
        f = Path(folder)
        d = torch.load(f / "head.pt", weights_only=False)
        head = VoiceHead(d["in_dim"], d["hidden"], d["proj"])
        head.load_state_dict(d["state"])
        r = cls(head, d["population"], adapt)
        p = f / "person.json"
        if p.exists():
            s = json.loads(p.read_text(encoding="utf-8"))
            r._n, r._mean, r._m2 = s["n"], np.asarray(s["mean"]), np.asarray(s["m2"])
            if s["adapter"]:
                r.adapter = PersonalAdapter.from_state(head, s["adapter"])
        return r
