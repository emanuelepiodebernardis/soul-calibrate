"""Synthetic voices for tests and for the benchmark when no real recordings are at hand (docs/39).

Built to have the properties that make the real problem hard, so that a method that wins here has a reason to:

* **RAVDESS layout**: 8 emotions mapped to the four states, 60 clips per speaker (neutral 4, the others 8), so the
  states are unbalanced as in the real data (calm 12, energized 16, tense 24, low 8);
* **who is speaking dominates**: a large personal offset per speaker, larger than the emotion signal;
* **personal habits**: a flat voice (a weaker signal), and a personal mixing of how states are expressed (one person's
  tense sounds like another's energized), the part only the person's answers can teach;
* **not linear**: emotions live in a small latent space mapped to the embedding through a fixed nonlinear map, as a
  speech model's embedding is, so a small network has something to gain over a linear head.

``audio`` makes one-second waveforms with the same structure (pitch, loudness, rate of syllables per state, a
personal pitch per speaker), for the end-to-end checks and the backbone fine-tuning test.
"""

from __future__ import annotations

import numpy as np

# RAVDESS emotions -> engine states, and how many clips each emotion has per speaker
EMOTIONS = [("neutral", "calm", 4), ("calm", "calm", 8), ("happy", "energized", 8), ("sad", "low", 8),
            ("angry", "tense", 8), ("fearful", "tense", 8), ("disgust", "tense", 8), ("surprised", "energized", 8)]
STATE_IDX = {"calm": 0, "energized": 1, "tense": 2, "low": 3}


def embeddings(speakers: int = 24, dim: int = 256, latent: int = 16, signal: float = 1.0, offset: float = 2.5,
               habit: float = 0.5, flat: tuple[float, float] = (0.45, 1.2), noise: float = 0.6,
               seed: int = 0) -> dict:
    rng = np.random.default_rng(seed)
    world = np.random.default_rng(1000)                      # the speech model: the same for every dataset seed
    W1 = world.normal(0, 1 / np.sqrt(latent), (latent * 3, latent))
    W2 = world.normal(0, 1 / np.sqrt(latent * 3), (dim, latent * 3))
    proto = world.normal(0, signal, (len(EMOTIONS), latent))
    proto[0] *= 0.15                                         # neutral sits near the speaker's usual voice
    X, y, spk, neutral, emo = [], [], [], [], []
    for s in range(speakers):
        off = rng.normal(0, offset, latent)
        g = rng.uniform(*flat)                               # how much this voice moves at all
        R = np.eye(latent) + rng.normal(0, habit / np.sqrt(latent), (latent, latent))   # personal mixing
        for e, (name, state, n) in enumerate(EMOTIONS):
            for _ in range(n):
                h = off + g * R @ proto[e] + rng.normal(0, noise, latent)
                X.append(W2 @ np.tanh(W1 @ h) + rng.normal(0, noise * 0.3, dim))
                y.append(STATE_IDX[state])
                spk.append(f"s{s:02d}")
                neutral.append(name == "neutral")
                emo.append(name)
    return {"X": np.asarray(X, np.float32), "y": np.asarray(y), "spk": np.asarray(spk),
            "neutral": np.asarray(neutral), "emotion": np.asarray(emo)}


def audio(speakers: int = 6, clips_per_state: int = 6, sr: int = 16000, seconds: float = 1.0,
          seed: int = 0) -> dict:
    """Waveforms: pitch, loudness and syllable rate per state, a personal pitch and pace per speaker."""
    rng = np.random.default_rng(seed)
    pitch = {0: 1.0, 1: 1.25, 2: 1.15, 3: 0.85}
    rate = {0: 3.0, 1: 5.5, 2: 6.5, 3: 2.2}
    loud = {0: 0.5, 1: 0.9, 2: 1.0, 3: 0.35}
    t = np.arange(int(sr * seconds)) / sr
    W, y, spk = [], [], []
    for s in range(speakers):
        f0 = rng.uniform(100, 220)
        pace = rng.uniform(0.8, 1.2)
        for k in range(4):
            for _ in range(clips_per_state):
                f = f0 * pitch[k] * (1 + 0.03 * np.sin(2 * np.pi * rng.uniform(4, 7) * t)) * rng.uniform(0.95, 1.05)
                phase = 2 * np.pi * np.cumsum(f) / sr
                env = 0.5 * (1 + np.sin(2 * np.pi * rate[k] * pace * t + rng.uniform(0, 6.28))) ** 2
                wave = loud[k] * env * (np.sin(phase) + 0.4 * np.sin(2 * phase) + 0.2 * np.sin(3 * phase))
                wave += rng.normal(0, 0.02, len(t))
                W.append(wave.astype(np.float32))
                y.append(k)
                spk.append(f"a{s}")
    return {"wave": np.stack(W), "y": np.asarray(y), "spk": np.asarray(spk), "sr": sr}
