"""E69 and E70: the voice channel in PyTorch, benchmarked (docs/39).

Real recordings (a machine with internet access; features are cached by E31's encoder):

    pip install -r realvoice/requirements.txt
    python realvoice/e69_voicehead.py --data path/to/RAVDESS --encoder emotion2vec --out realvoice/results
    python realvoice/e69_voicehead.py --data path/to/RAVDESS --encoder mfcc --out realvoice/results
    python realvoice/e69_voicehead.py --data path/to/RAVDESS --backbone facebook/wav2vec2-base --out realvoice/results

Synthetic voices (no download; what this repository's results come from until the real run):

    python realvoice/e69_voicehead.py --synthetic --out realvoice/results

E69 compares the PyTorch head (calibrated, with personal adapters) with the scikit-learn head of E31 on the same
leave-one-speaker-out folds, then puts both into the engine. E70 (``--backbone``) fine-tunes the top layers of a
speech encoder and compares it with the frozen route on the same encoder.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))


def _real(args):
    import e31_real_voice as E
    items = E.load_csv(Path(args.csv)) if args.csv else E.load_ravdess(Path(args.data))
    X, _ = E.encode(items, args.encoder, Path(args.out) / "cache", args.model)
    y = np.array([E.STATES.index(it["label"]) for it in items])
    spk = np.array([it["speaker"] for it in items])
    neutral = np.array([it.get("neutral", False) for it in items])
    return X.astype(np.float32), y, spk, (neutral if neutral.any() else None)


def _backbone(args):
    """E70: frozen encoder + head vs top layers fine-tuned, leave-speakers-out (a few folds: it is costly)."""
    import librosa
    import torch
    import e31_real_voice as E
    from voicehead import backbone as B
    from voicehead.benchmark import metrics
    from voicehead.train import TrainConfig, fit_generic
    items = E.load_ravdess(Path(args.data))
    wave = np.stack([np.pad(w := librosa.load(it["path"], sr=16000)[0][:48000], (0, max(0, 48000 - len(w))))
                     for it in items]).astype(np.float32)
    y = np.array([E.STATES.index(it["label"]) for it in items])
    spk = np.array([it["speaker"] for it in items])
    folds = np.array_split(np.unique(spk), args.folds)
    rows = {}
    for f, test_spk in enumerate(folds):
        te = np.isin(spk, test_spk)
        frozen = B.SpeechClassifier(B.HFEncoder(args.backbone))
        Xall = B.embed_all(frozen, wave)                       # mean of the frozen encoder, attention pool untrained
        head, _ = fit_generic(Xall[~te], y[~te], spk[~te], TrainConfig(seed=f))
        with torch.no_grad():
            P0 = torch.softmax(head(torch.as_tensor(Xall[te])), -1).numpy()
        model = B.SpeechClassifier(B.HFEncoder(args.backbone))
        B.finetune(model, wave[~te], y[~te], B.BackboneConfig(unfreeze_top=args.unfreeze, epochs=args.epochs, seed=f))
        with torch.no_grad():
            P1 = torch.softmax(torch.cat([model(torch.as_tensor(wave[te][i:i + 8])) for i in
                                          range(0, te.sum(), 8)]), -1).numpy()
        rows[f"fold {f}"] = {"frozen + head": metrics(y[te], P0), f"top {args.unfreeze} layers fine-tuned": metrics(y[te], P1)}
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data")
    ap.add_argument("--csv")
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--synthetic-audio", action="store_true", help="waveforms -> MFCC -> head, end to end")
    ap.add_argument("--encoder", default="emotion2vec", choices=["emotion2vec", "mfcc"])
    ap.add_argument("--model", default="iic/emotion2vec_plus_base")
    ap.add_argument("--backbone", help="E70: Hugging Face encoder to fine-tune, e.g. facebook/wav2vec2-base")
    ap.add_argument("--unfreeze", type=int, default=2)
    ap.add_argument("--epochs", type=int, default=8)
    ap.add_argument("--folds", type=int, default=4)
    ap.add_argument("--seeds", type=int, default=1)
    ap.add_argument("--speakers", type=int, default=24)
    ap.add_argument("--dim", type=int, default=768)
    ap.add_argument("--no-engine", action="store_true")
    ap.add_argument("--out", default="realvoice/results")
    a = ap.parse_args()
    from voicehead import benchmark as BM, data as D
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.backbone:
        rows = _backbone(a)
        (out / "E70_backbone.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
        print(json.dumps(rows, indent=1))
        return
    runs = []
    for seed in range(a.seeds):
        if a.synthetic_audio:
            import librosa
            d = D.audio(speakers=a.speakers, clips_per_state=12, seconds=1.0, seed=seed)
            X = np.stack([np.concatenate([(m := librosa.feature.mfcc(y=w, sr=d["sr"], n_mfcc=40)).mean(1), m.std(1)])
                          for w in d["wave"]]).astype(np.float32)
            y, spk, neutral = d["y"], d["spk"], None
            tag, note = "synthetic_audio", ("Synthetic waveforms (realvoice/voicehead/data.py: pitch, loudness and "
                                            "syllable rate per state, a personal pitch and pace per speaker), 40 MFCCs "
                                            "mean and spread, as E31's mfcc encoder. Not evidence about real voices.")
        elif a.synthetic:
            d = D.embeddings(speakers=a.speakers, dim=a.dim, seed=seed)
            X, y, spk, neutral = d["X"], d["y"], d["spk"], d["neutral"]
            tag, note = "synthetic", ("Synthetic voices (realvoice/voicehead/data.py): RAVDESS layout, a speaker "
                                      "offset larger than the emotion signal, flat voices and personal mixing of "
                                      f"states, a nonlinear map to {a.dim} numbers. Not evidence about real voices.")
        else:
            X, y, spk, neutral = _real(a)
            tag = a.encoder
            note = f"Real recordings, encoder {a.encoder}" + (f" ({a.model})" if a.encoder == "emotion2vec" else "")
        runs.append(BM.evaluate(X, y, spk, neutral, seed=seed, engine=not a.no_engine))
    res = runs[0]
    if len(runs) > 1:                                          # average the means over seeds
        res["mean"] = {k: {m: float(np.nanmean([r["mean"][k][m] for r in runs])) for m in res["mean"][k]}
                       for k in res["mean"]}
        note += f" Mean of {len(runs)} seeds."
    phone = BM.on_the_phone(in_dim=X.shape[1])
    (out / f"E69_{tag}.json").write_text(json.dumps({"mean": res["mean"], "extra": res["extra"], "phone": phone,
                                                     "speakers": res["speakers"]}, indent=1), encoding="utf-8")
    md = BM.report(res, phone, f"E69: the voice channel in PyTorch ({tag})", note)
    (out / f"E69_{tag}.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main()
