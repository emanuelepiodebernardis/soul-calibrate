"""E71: does the voice channel hold up when the recording is worse? (docs/40)

Real recordings (RAVDESS speech) through a real encoder (emotion2vec+ or emotion2vec), held-out actors only:

* the heads are trained on the **clean** clips of the other actors (embeddings cached by E31's encoder);
* the held-out actors' clips are re-encoded under each condition: background noise at 20, 10 and 5 dB SNR, speech
  10% slower and 10% faster, and only the first half of each clip;
* scored: E31's scikit-learn head and the PyTorch head (docs/39), generic and with the personal baseline taken from
  the same actor's unlabeled clips **in the same condition** (a person who always records in the same place), and the
  PyTorch head with the baseline from **clean** clips (enrolled at home, then used in the street).

    python realvoice/e71_robustness.py --data data/RAVDESS --model path/to/emotion2vec_plus_base --out realvoice/results
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))

CONDITIONS = {"clean": {}, "noise 20 dB": {"snr": 20}, "noise 10 dB": {"snr": 10}, "noise 5 dB": {"snr": 5},
              "10% slower": {"speed": 0.9}, "10% faster": {"speed": 1.1}, "first half only": {"half": True}}


def perturb(w: np.ndarray, rng: np.random.Generator, snr=None, speed=None, half=False) -> np.ndarray:
    if speed:
        idx = np.arange(0, len(w) - 1, speed)
        w = np.interp(idx, np.arange(len(w)), w)
    if half:
        w = w[: len(w) // 2]
    if snr is not None:
        p = float(np.mean(w ** 2)) + 1e-10
        w = w + rng.normal(0, np.sqrt(p / 10 ** (snr / 10)), len(w))
    return w.astype(np.float32)


def main() -> None:
    import librosa
    from funasr import AutoModel
    import e31_real_voice as E
    from voicehead.benchmark import _sk_head, _sk_proba, metrics
    from voicehead.train import TrainConfig, fit_generic, speaker_normalise
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--cache", default="realvoice/results/cache")
    ap.add_argument("--held", type=int, default=6, help="number of held-out actors")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default="realvoice/results")
    a = ap.parse_args()
    items = E.load_ravdess(Path(a.data))
    X, _ = E.encode(items, "emotion2vec", Path(a.cache), a.model)
    y = np.array([E.STATES.index(it["label"]) for it in items])
    spk = np.array([it["speaker"] for it in items])
    neutral = np.array([it["neutral"] for it in items])
    held = np.random.default_rng(a.seed).permutation(np.unique(spk))[: a.held]
    te, tr = np.isin(spk, held), ~np.isin(spk, held)
    # heads on clean training actors
    Xn = speaker_normalise(X, spk)
    sk_g = _sk_head().fit(X[tr], y[tr])
    sk_b = _sk_head().fit(Xn[tr], y[tr])
    pt_g, _ = fit_generic(X[tr], y[tr], spk[tr], TrainConfig(seed=a.seed), neutral[tr])
    pt_b, rep = fit_generic(Xn[tr], y[tr], spk[tr], TrainConfig(seed=a.seed), neutral[tr])
    model = AutoModel(model=a.model, disable_update=True, disable_pbar=True, log_level="ERROR")
    idx = np.where(te)[0]
    waves = [librosa.load(items[i]["path"], sr=16000)[0] for i in idx]
    clean = X[idx]
    res = {}
    for name, kw in CONDITIONS.items():
        rng = np.random.default_rng([a.seed, len(name)])
        if not kw:
            Z = clean
        else:
            Z = np.stack([np.asarray(model.generate(perturb(w, rng, **kw), granularity="utterance",
                                                    extract_embedding=True, disable_pbar=True)[0]["feats"]).reshape(-1)
                          for w in waves]).astype(np.float32)
        Zs = speaker_normalise(Z, spk[idx])                                  # baseline in the same condition
        ref_clean = {s: np.where(spk[idx] == s)[0] for s in np.unique(spk[idx])}
        Zc = np.empty_like(Z)
        for s, j in ref_clean.items():                                        # baseline from clean clips
            Zc[j] = (Z[j] - clean[j].mean(0)) / (clean[j].std(0) + 1e-6)
        with torch.no_grad():
            P = lambda h, M: torch.softmax(h(torch.as_tensor(M)), -1).numpy()  # noqa: E731
            res[name] = {"E31 sklearn: generic": metrics(y[idx], _sk_proba(sk_g, Z)),
                         "E31 sklearn: + personal baseline": metrics(y[idx], _sk_proba(sk_b, Zs)),
                         "PyTorch: generic": metrics(y[idx], P(pt_g, Z)),
                         "PyTorch: + personal baseline": metrics(y[idx], P(pt_b, Zs)),
                         "PyTorch: + baseline from clean clips": metrics(y[idx], P(pt_b, Zc))}
        print(name, {k: round(v["balanced"], 3) for k, v in res[name].items()}, flush=True)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    tag = Path(a.model).name
    (out / f"E71_{tag}.json").write_text(json.dumps({"held_out": held.tolist(), "results": res}, indent=1),
                                         encoding="utf-8")
    arms = list(next(iter(res.values())))
    t = [f"# E71: robustness of the voice channel ({tag})", "",
         f"RAVDESS speech, {len(idx)} clips of {a.held} held-out actors re-encoded under each condition; heads trained "
         "on the clean clips of the other actors. Balanced accuracy (log-loss in brackets).", "",
         "| Condition | " + " | ".join(arms) + " |", "| --- |" + " --- |" * len(arms)]
    for name, r in res.items():
        t.append(f"| {name} | " + " | ".join(f"{r[k]['balanced']:.3f} ({r[k]['nll']:.2f})" for k in arms) + " |")
    (out / f"E71_{tag}.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    print("\n".join(t))


if __name__ == "__main__":
    main()
