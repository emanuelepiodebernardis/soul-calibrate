"""E70 on real voice: fine-tune the top transformer blocks of emotion2vec+ against the frozen encoder (docs/40).

emotion2vec+ base is a data2vec-style speech transformer: a convolutional front end, then 8 transformer blocks with
ALiBi position bias (about 94 million parameters). Fine-tuning it end to end needs a GPU. This script makes the
honest version of the comparison affordable on a CPU:

1. the front end and the lower ``8 - k`` blocks stay frozen, so their output is computed **once** per clip and cached
   (with the ALiBi bias for each sequence length);
2. the top ``k`` blocks, a final norm and the voice head (attention pooling, then ``voicehead.VoiceHead``) are
   trained, with layer-wise learning-rate decay, on the speakers of the training folds;
3. leave speakers out: ``--folds`` groups of RAVDESS actors, each held out once; the frozen route (mean-pooled final
   embedding + the same head, chosen as in ``train.fit_generic``) is scored on exactly the same folds.

    python realvoice/e70_finetune_emotion2vec.py --data data/RAVDESS --model path/to/emotion2vec_plus_base \\
        --top 2 --folds 4 --epochs 8 --out realvoice/results

Everything else (the reader, adapters, the engine) is unchanged: the fine-tuned route only changes the embedding.
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

sys.path.insert(0, str(Path(__file__).resolve().parent))


def load_model(path: str):
    from funasr import AutoModel
    return AutoModel(model=path, disable_update=True, disable_pbar=True, log_level="ERROR").model.eval()


@torch.no_grad()
def cache_prefix(net, paths: list[str], top: int) -> tuple[list[torch.Tensor], dict, int]:
    """Frozen part, once per clip: hidden states after block ``8 - top`` (float16) and the ALiBi bias per length."""
    import librosa
    fe = net.modality_encoders["AUDIO"]
    n_blocks = len(net.blocks)
    cut = n_blocks - top
    xs, alibi, scale = [], {}, None
    for p in paths:
        w, _ = librosa.load(p, sr=16000)
        src = torch.as_tensor(w)[None]
        if net.cfg.normalize:
            src = F.layer_norm(src, src.shape)
        out = fe(src, None, False, remove_masked=False, clone_batch=1, mask_seeds=None, precomputed_mask=None)
        x, ab, sc = out["x"], out.get("alibi_bias"), out.get("alibi_scale")
        for i in range(cut):
            b = ab if (ab is None or sc is None) else ab * (sc[i] if sc.size(0) > 1 else sc.squeeze(0)).type_as(ab)
            x, _ = net.blocks[i](x, padding_mask=None, alibi_bias=b)
        T = x.shape[1]
        scale = sc
        if T not in alibi and ab is not None:
            alibi[T] = ab.half()
        xs.append(x[0].half())
    alibi["_scale"] = scale
    return xs, alibi, fe.modality_cfg.num_extra_tokens


class TopBlocks(nn.Module):
    """The top ``k`` blocks of emotion2vec+, its final norm, attention pooling and the voice head."""

    def __init__(self, net, top: int, head: nn.Module, alibi: dict, extra: int):
        super().__init__()
        n = len(net.blocks)
        self.blocks = nn.ModuleList(copy.deepcopy(net.blocks[i]) for i in range(n - top, n))
        sc = alibi.get("_scale")
        self.scales = [None if sc is None else (sc[i] if sc.size(0) > 1 else sc.squeeze(0)).detach().clone()
                       for i in range(n - top, n)]
        self.norm = copy.deepcopy(net.norm) if net.norm is not None else nn.Identity()
        self.alibi, self.extra = alibi, extra
        self.score = nn.Linear(self.blocks[0].norm1.normalized_shape[0], 1)
        self.head = head

    def embed(self, x: torch.Tensor) -> torch.Tensor:
        ab = self.alibi.get(x.shape[1])
        for blk, sc in zip(self.blocks, self.scales):
            b = None if ab is None else (ab.float() * sc.float() if sc is not None else ab.float())
            x, _ = blk(x, padding_mask=None, alibi_bias=b)
        x = self.norm(x)[:, self.extra:]
        a = torch.softmax(self.score(x).squeeze(-1), -1)
        return (a.unsqueeze(-1) * x).sum(1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.head(self.embed(x), calibrated=False)


def run(args) -> dict:
    import e31_real_voice as E
    from voicehead.benchmark import metrics
    from voicehead.model import VoiceHead
    from voicehead.train import TrainConfig, fit_generic, speaker_normalise
    items = E.load_ravdess(Path(args.data))
    if args.limit:
        items = [it for it in items if int(it["speaker"]) <= args.limit]
    y = np.array([E.STATES.index(it["label"]) for it in items])
    spk = np.array([it["speaker"] for it in items])
    neutral = np.array([it["neutral"] for it in items])
    net = load_model(args.model)
    t0 = time.perf_counter()
    xs, alibi, extra = cache_prefix(net, [it["path"] for it in items], args.top)
    cache_s = time.perf_counter() - t0
    with torch.no_grad():                          # the frozen route's embedding: the full model, mean-pooled
        tmp = TopBlocks(net, args.top, nn.Identity(), alibi, extra).eval()
        frozen = []
        for x in xs:
            h = x.float()[None]
            ab = alibi.get(h.shape[1])
            for blk, sc in zip(tmp.blocks, tmp.scales):
                b = None if ab is None else (ab.float() * sc.float() if sc is not None else ab.float())
                h, _ = blk(h, padding_mask=None, alibi_bias=b)
            frozen.append(tmp.norm(h)[0, extra:].mean(0).numpy())
    frozen = np.stack(frozen).astype(np.float32)
    groups = np.array_split(np.random.default_rng(args.seed).permutation(np.unique(spk)), args.folds)
    rows, per_fold = {}, []
    for f, held in enumerate(groups):
        te, tr = np.isin(spk, held), ~np.isin(spk, held)
        res = {}
        # frozen route, generic and with the personal baseline, head chosen as in fit_generic
        hd, rep = fit_generic(frozen[tr], y[tr], spk[tr], TrainConfig(seed=args.seed), neutral[tr])
        with torch.no_grad():
            res["frozen encoder + head"] = metrics(y[te], torch.softmax(hd(torch.as_tensor(frozen[te])), -1).numpy())
        Fn = speaker_normalise(frozen, spk)
        hb, _ = fit_generic(Fn[tr], y[tr], spk[tr], TrainConfig(seed=args.seed), neutral[tr])
        with torch.no_grad():
            res["frozen encoder + personal baseline + head"] = metrics(
                y[te], torch.softmax(hb(torch.as_tensor(Fn[te])), -1).numpy())
        # fine-tuned route
        torch.manual_seed(args.seed)
        head = VoiceHead(frozen.shape[1], 256)
        head.set_scaler(frozen[tr])
        model = TopBlocks(net, args.top, head, alibi, extra)
        groups_lr = [{"params": list(model.head.parameters()) + list(model.score.parameters()), "lr": args.lr_head}]
        for d, i in enumerate(range(len(model.blocks) - 1, -1, -1)):
            groups_lr.append({"params": list(model.blocks[i].parameters()), "lr": args.lr_top * args.decay ** d})
        groups_lr.append({"params": list(model.norm.parameters()), "lr": args.lr_top})
        opt = torch.optim.AdamW(groups_lr, weight_decay=1e-2)
        counts = np.bincount(y[tr], minlength=4)
        w = torch.tensor(counts.sum() / (4 * np.maximum(counts, 1)), dtype=torch.float32)
        order_rng = np.random.default_rng(args.seed + f)
        tr_idx = np.where(tr)[0]
        t1 = time.perf_counter()
        steps = args.epochs * int(np.ceil(len(tr_idx) / args.accumulate))
        sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / max(1, steps // 20)) *
                                                  0.5 * (1 + np.cos(np.pi * min(1, s / steps))))
        for ep in range(args.epochs):
            model.train()
            for k, i in enumerate(order_rng.permutation(tr_idx)):
                x = xs[i].float()[None]
                if args.augment:                     # SpecAugment-style time masking on the cached states
                    T = x.shape[1]
                    m = int(order_rng.integers(0, max(1, T // 8)))
                    s0 = int(order_rng.integers(0, max(1, T - m)))
                    x = x.clone()
                    x[:, s0:s0 + m] = 0
                loss = F.cross_entropy(model(x), torch.tensor([y[i]]), w, label_smoothing=0.05) / args.accumulate
                loss.backward()
                if (k + 1) % args.accumulate == 0:
                    torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0)
                    opt.step()
                    opt.zero_grad()
                    sched.step()
        model.eval()
        with torch.no_grad():
            P = torch.softmax(torch.cat([model(xs[i].float()[None]) for i in np.where(te)[0]]), -1).numpy()
            E_ft = np.stack([model.embed(x.float()[None])[0].numpy() for x in xs])
        res[f"top {args.top} blocks fine-tuned + head"] = metrics(y[te], P)
        En = speaker_normalise(E_ft, spk)
        hf, _ = fit_generic(En[tr], y[tr], spk[tr], TrainConfig(seed=args.seed), neutral[tr])
        with torch.no_grad():
            res[f"top {args.top} blocks fine-tuned + personal baseline + head"] = metrics(
                y[te], torch.softmax(hf(torch.as_tensor(En[te])), -1).numpy())
        res["_seconds"] = {"train": time.perf_counter() - t1}
        per_fold.append(res)
        print(f"fold {f}: " + ", ".join(f"{k} {v['balanced']:.3f}" for k, v in res.items() if not k.startswith("_")),
              flush=True)
    keys = [k for k in per_fold[0] if not k.startswith("_")]
    mean = {k: {m: float(np.mean([r[k][m] for r in per_fold])) for m in per_fold[0][k]} for k in keys}
    trainable = sum(p.numel() for p in TopBlocks(net, args.top, VoiceHead(768, 256), alibi, extra).parameters())
    return {"mean": mean, "folds": per_fold, "clips": len(items), "speakers": int(len(np.unique(spk))),
            "top": args.top, "epochs": args.epochs, "cache_seconds": cache_s, "trainable_parameters": trainable,
            "encoder_parameters": sum(p.numel() for p in net.parameters())}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--top", type=int, default=2)
    ap.add_argument("--folds", type=int, default=4)
    ap.add_argument("--epochs", type=int, default=8)
    ap.add_argument("--accumulate", type=int, default=16)
    ap.add_argument("--lr-head", type=float, default=1e-3)
    ap.add_argument("--lr-top", type=float, default=5e-5)
    ap.add_argument("--decay", type=float, default=0.8)
    ap.add_argument("--augment", action="store_true")
    ap.add_argument("--limit", type=int, default=0, help="only actors 1..N (quick runs)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default="realvoice/results")
    a = ap.parse_args()
    torch.set_num_threads(max(1, torch.get_num_threads()))
    res = run(a)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"E70_emotion2vec_top{a.top}.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    t = [f"# E70: fine-tuning the top {a.top} blocks of emotion2vec+ vs the frozen encoder", "",
         f"RAVDESS speech, {res['clips']} clips, {res['speakers']} actors, {a.folds} folds of held-out actors, "
         f"{a.epochs} epochs. Trainable: {res['trainable_parameters']:,} of {res['encoder_parameters']:,} encoder "
         "parameters (plus the head).", "",
         "| Route | Accuracy | Balanced | Log-loss | ECE |", "| --- | --- | --- | --- | --- |"]
    for k, v in res["mean"].items():
        t.append(f"| {k} | {v['accuracy']:.3f} | {v['balanced']:.3f} | {v['nll']:.3f} | {v['ece']:.3f} |")
    (out / f"E70_emotion2vec_top{a.top}.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    print("\n".join(t))


if __name__ == "__main__":
    main()
