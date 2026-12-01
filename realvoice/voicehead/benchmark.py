"""E69: the PyTorch voice head against the scikit-learn head of E31, on the same speakers (docs/39).

Protocol of E31, leave one speaker out: for the held-out speaker, half of their clips are the calibration pool
(unlabeled baseline, answers, enrollment) and half the test. Every arm is scored on the same test clips.

Four questions, four groups of results:

1. **Reading a clip** (accuracy, balanced accuracy): scikit-learn head (E31) vs PyTorch head, generic and with the
   personal baseline; then with k answers, scikit-learn refit vs the PyTorch personal adapters (bias, affine, LoRA),
   each kept only if it helps on answers it did not see.
2. **Honest probabilities** (log-loss, Brier, expected calibration error): the engine trusts them as probabilities,
   so a head that is right but overconfident makes it speak when it should ask.
3. **Inside the engine**: the held-out speaker's test clips as voice notes into ``SoulEngine`` (voice channel only,
   answers when it asks), the probabilities and the signature-space point from each route. Right when speaking,
   share of moments it speaks, questions asked.
4. **On the phone**: parameters, size on disk, milliseconds per clip on one CPU thread, seconds to adapt.
"""

from __future__ import annotations

import io
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import torch

from . import STATES
from .model import VoiceHead
from .train import AdaptConfig, TrainConfig, fit_generic, personalise, speaker_normalise

KS = (2, 4, 8, 16)
LEVELS = ("bias", "affine", "lora", "auto")


# ------------------------------------------------------------------------------------------------ metrics

def metrics(y: np.ndarray, P: np.ndarray, bins: int = 10) -> dict:
    from sklearn.metrics import balanced_accuracy_score
    P = np.clip(P, 1e-7, 1)
    P = P / P.sum(1, keepdims=True)
    pred = P.argmax(1)
    conf = P.max(1)
    ece = 0.0
    edges = np.linspace(0, 1, bins + 1)
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (conf > lo) & (conf <= hi)
        if m.any():
            ece += m.mean() * abs(np.mean(pred[m] == y[m]) - conf[m].mean())
    onehot = np.eye(P.shape[1])[y]
    return {"accuracy": float(np.mean(pred == y)), "balanced": float(balanced_accuracy_score(y, pred)),
            "nll": float(-np.mean(np.log(P[np.arange(len(y)), y]))), "brier": float(np.mean(((P - onehot) ** 2).sum(1))),
            "ece": float(ece)}


def _sk_head():
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    return make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000, C=1.0))


def _sk_proba(h, X, n=4):
    P = np.zeros((len(X), n))
    P[:, h.classes_] = h.predict_proba(X)
    return P


@torch.no_grad()
def _torch_proba(head, X, adapter=None, calibrated=True):
    return torch.softmax(head(torch.as_tensor(X, dtype=torch.float32), adapter, calibrated), -1).numpy()


# ------------------------------------------------------------------------------------------------ inside the engine

def _engine_run(P: np.ndarray, Z: np.ndarray | None, y: np.ndarray, enroll_Z: np.ndarray | None,
                population, seed: int, config=None) -> dict:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "engine"))
    from soulcal.engine import SoulEngine
    from soulcal.schema import Profile, Reading
    eng = SoulEngine(Profile("bench"), config)
    if Z is not None and population is not None:
        eng.set_signature_population(population)
        for z in (enroll_Z if enroll_Z is not None else []):
            eng.enroll(z)
    t0 = datetime(2026, 1, 5, 8)
    order = np.random.default_rng(seed).permutation(len(y))
    learn, score = order[: len(order) // 2], order[len(order) // 2:]   # learns on one half, scored on the other
    spoke = right = asked = 0
    for n, i in enumerate(np.concatenate([learn, score])):
        r = Reading("bench", t0 + timedelta(hours=3 * n), voice={s: float(P[i, k]) for k, s in enumerate(STATES)},
                    voice_features=None if Z is None else list(map(float, Z[i])))
        d = eng.observe(r)
        if n < len(learn):
            if d.action == "ask":
                eng.answer(d.reading_index, STATES[y[i]])
            continue
        if d.action == "speak":
            spoke += 1
            right += STATES.index(d.state) == y[i]
        elif d.action == "ask":
            asked += 1
            eng.answer(d.reading_index, STATES[y[i]])
    m = len(score)
    return {"right_when_speaking": right / spoke if spoke else float("nan"), "speaks": spoke / m, "asks": asked / m}


# ------------------------------------------------------------------------------------------------ the benchmark

def evaluate(X: np.ndarray, y: np.ndarray, spk: np.ndarray, neutral: np.ndarray | None = None, seed: int = 0,
             ks=KS, levels=LEVELS, train: TrainConfig | None = None, engine: bool = True,
             answer_weight: float = 5.0, max_speakers: int | None = None) -> dict:
    rng = np.random.default_rng(seed)
    train = train or TrainConfig(seed=seed)
    out, extra = {}, {}
    speakers = np.unique(spk)[:max_speakers] if max_speakers else np.unique(spk)
    for s in speakers:
        idx = np.where(spk == s)[0]
        rng.shuffle(idx)
        pool, test = idx[: len(idx) // 2], idx[len(idx) // 2:]
        others = np.where(spk != s)[0]
        res = {}
        # --- scikit-learn, as in E31
        g = _sk_head().fit(X[others], y[others])
        res["E31 sklearn: generic"] = metrics(y[test], _sk_proba(g, X[test]))
        ref = {o: np.where(spk == o)[0] for o in np.unique(spk[others])} | {s: pool}
        Xn = speaker_normalise(X, spk, ref)
        b = _sk_head().fit(Xn[others], y[others])
        P_sk = _sk_proba(b, Xn[test])
        res["E31 sklearn: + personal baseline"] = metrics(y[test], P_sk)
        # --- PyTorch, generic on raw and on the personal baseline
        hr, _ = fit_generic(X[others], y[others], spk[others], train,
                            None if neutral is None else neutral[others])
        res["PyTorch: generic"] = metrics(y[test], _torch_proba(hr, X[test]))
        t0 = time.perf_counter()
        head, rep = fit_generic(Xn[others], y[others], spk[others], train,
                                None if neutral is None else neutral[others])
        extra.setdefault("train_seconds", []).append(time.perf_counter() - t0)
        extra.setdefault("epochs", []).append(rep["epochs"])
        extra.setdefault("temperature", []).append(rep["temperature"])
        res["PyTorch: + personal baseline, uncalibrated"] = metrics(y[test], _torch_proba(head, Xn[test],
                                                                                          calibrated=False))
        P_t = _torch_proba(head, Xn[test])
        res["PyTorch: + personal baseline"] = metrics(y[test], P_t)
        best = {}
        for k in ks:
            ans = pool[: min(k, len(pool))]
            Xa = np.vstack([Xn[others], Xn[ans]])
            ya = np.concatenate([y[others], y[ans]])
            w = np.concatenate([np.ones(len(others)), np.full(len(ans), answer_weight)])
            h = _sk_head()
            h.fit(Xa, ya, logisticregression__sample_weight=w)
            res[f"E31 sklearn: + {k} answers (refit)"] = metrics(y[test], _sk_proba(h, Xn[test]))
            for lv in levels:
                t1 = time.perf_counter()
                a, info = personalise(head, Xn[ans], y[ans], AdaptConfig(level=lv), seed)
                extra.setdefault(f"adapt_seconds_{lv}", []).append(time.perf_counter() - t1)
                extra.setdefault(f"kept_{lv}_{k}", []).append(bool(info["kept"]))
                P = _torch_proba(head, Xn[test], a)
                res[f"PyTorch: + {k} answers ({lv} adapter)"] = metrics(y[test], P)
                if k == max(ks) and lv == "auto":
                    best = {"P": P, "a": a}
        # --- inside the engine
        if engine:
            with torch.no_grad():
                Z = head.features(torch.as_tensor(Xn[test], dtype=torch.float32), best.get("a")).numpy()
                enr = pool[neutral[pool]] if neutral is not None and neutral[pool].sum() >= 2 else pool[:4]
                Ze = head.features(torch.as_tensor(Xn[enr], dtype=torch.float32)).numpy()
            res["engine: E31 sklearn probabilities"] = _engine_run(P_sk, None, y[test], None, None, seed)
            res["engine: PyTorch probabilities"] = _engine_run(P_t, None, y[test], None, None, seed)
            from .reader import VoiceReader
            res["engine: PyTorch + signature replacing the voice (docs/29 default)"] = _engine_run(
                P_t, Z, y[test], Ze, rep["population"], seed)
            res["engine: PyTorch + signature added at 0.25 (VoiceReader.engine_config)"] = _engine_run(
                P_t, Z, y[test], Ze, rep["population"], seed, VoiceReader.engine_config())
            if best:
                res[f"engine: PyTorch + {max(ks)} answers (auto adapter) + signature at 0.25"] = _engine_run(
                    best["P"], Z, y[test], Ze, rep["population"], seed, VoiceReader.engine_config())
        out[str(s)] = res
    settings = list(next(iter(out.values())).keys())
    mean = {k: {m: float(np.nanmean([out[s][k][m] for s in out])) for m in out[next(iter(out))][k]}
            for k in settings}
    return {"mean": mean, "per_speaker": out, "speakers": len(out), "extra": {k: (float(np.mean(v)) if v else None)
                                                                             for k, v in extra.items()}}


def on_the_phone(in_dim: int = 768, hidden: int = 256, reps: int = 300) -> dict:
    """Size and speed of the head on one CPU thread (the phone's budget, roughly)."""
    torch.set_num_threads(1)
    head = VoiceHead(in_dim, hidden).eval()
    x = torch.randn(1, in_dim)
    scripted = torch.jit.trace(head, x)
    buf = io.BytesIO()
    torch.jit.save(scripted, buf)
    with torch.no_grad():
        for _ in range(20):
            scripted(x)
        ts = []
        for _ in range(reps):
            t = time.perf_counter()
            scripted(x)
            ts.append(time.perf_counter() - t)
    # int8 weights for the linear layers (one byte each, one float scale per layer), the rest kept in float32
    lin = sum(m.weight.numel() for m in head.modules() if isinstance(m, torch.nn.Linear))
    int8_bytes = lin + 4 * (head.n_params() - lin) + 4 * sum(isinstance(m, torch.nn.Linear) for m in head.modules())
    return {"parameters": head.n_params(), "kilobytes": len(buf.getvalue()) / 1024,
            "kilobytes_int8": int8_bytes / 1024, "ms_per_clip": 1000 * float(np.median(ts)),
            "in_dim": in_dim, "hidden": hidden}


def report(res: dict, phone: dict, title: str, note: str) -> str:
    m = res["mean"]
    t = [f"# {title}", "", note, "", f"Speakers: {res['speakers']}, leave one speaker out; test clips never used for "
         "training, baseline or answers.", "", "## Reading a clip, and honest probabilities", "",
         "| Setting | Accuracy | Balanced | Log-loss | Brier | ECE |", "| --- | --- | --- | --- | --- | --- |"]
    for k, v in m.items():
        if k.startswith("engine:"):
            continue
        t.append(f"| {k} | {v['accuracy']:.3f} | {v['balanced']:.3f} | {v['nll']:.3f} | {v['brier']:.3f} | "
                 f"{v['ece']:.3f} |")
    eng = [k for k in m if k.startswith("engine:")]
    if eng:
        t += ["", "## Inside the engine (voice channel only; learns on half the test clips, scored on the other half)", "",
              "| Voice input | Right when speaking | Speaks | Asks |", "| --- | --- | --- | --- |"]
        for k in eng:
            v = m[k]
            t.append(f"| {k[8:]} | {v['right_when_speaking']:.3f} | {v['speaks']:.2f} | {v['asks']:.2f} |")
    ex = res["extra"]
    kept = {k: v for k, v in ex.items() if k.startswith("kept_")}
    t += ["", "## Personal adapters kept (share of speakers where the k-fold guard accepted the adapter)", "",
          "| Level | " + " | ".join(f"{k} answers" for k in KS) + " |", "| --- |" + " --- |" * len(KS)]
    for lv in LEVELS:
        t.append(f"| {lv} | " + " | ".join(f"{kept.get(f'kept_{lv}_{k}', float('nan')):.0%}" for k in KS) + " |")
    t += ["", "## On the phone", "",
          f"* head: {phone['parameters']:,} parameters, {phone['kilobytes']:.0f} KB as TorchScript, "
          f"{phone['kilobytes_int8']:.0f} KB with int8 weights; {phone['ms_per_clip']:.2f} ms per clip on one CPU "
          f"thread (input {phone['in_dim']}, hidden {phone['hidden']})",
          f"* training the shared head: {ex.get('train_seconds', 0):.1f} s per fold on CPU "
          f"({ex.get('epochs', 0):.0f} epochs with early stopping); temperature {ex.get('temperature', 1):.2f}",
          "* personal fine-tuning, including the k-fold guard: " + ", ".join(
              f"{lv} {1000 * ex.get(f'adapt_seconds_{lv}', 0):.0f} ms" for lv in LEVELS),
          "* stored per person: 4 numbers (bias), 16 (affine), 1,040 (LoRA rank 4), plus the baseline "
          "(two vectors the size of the embedding)"]
    return "\n".join(t) + "\n"
