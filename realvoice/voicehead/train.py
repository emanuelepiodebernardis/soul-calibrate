"""Generic training, calibration and personal fine-tuning (docs/39).

* **Personal baseline first.** Every speaker's embeddings are measured against their own unlabeled clips (z-scores),
  as the engine does with the body and E31 does with the voice: who is speaking is removed before what they feel is
  read. For a new person, the reference is their enrollment and their unlabeled voice notes; no label is needed.
* **Generic head.** AdamW, class weights (RAVDESS has twice as many calm clips), light label smoothing, mixup inside
  a batch, early stopping on speakers the head does not train on. Deterministic for a given seed.
* **Temperature.** One number, fitted on the held-out speakers by negative log-likelihood: the probabilities become
  honest without changing which state wins.
* **Population directions.** For the signature (docs/29): each training speaker's signature-space points against
  their own neutral clips, averaged per state.
* **Personal fine-tuning.** Only the adapter learns, from the person's answers, with a pull back to 'no change'.
  Before keeping it, the same fine-tuning is run on part of the answers and scored on the rest (k-fold): the adapter
  is kept only if it lowers the log-loss on answers it did not see, at the lower end of the uncertainty across
  folds. Otherwise the person keeps the generic reading.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

from .model import PersonalAdapter, VoiceHead


@dataclass
class TrainConfig:
    hidden: int = 256
    proj: int = 3                      # the signature space
    class_weights: bool = True         # weigh rarer states up (RAVDESS has twice as many calm clips)
    dropout: float = 0.2
    lr: float = 2e-3
    weight_decay: float = 1e-2
    batch: int = 64
    max_epochs: int = 300
    patience: int = 25
    label_smoothing: float = 0.05
    mixup: float = 0.2                 # Beta(a, a) mixing inside a batch; 0 turns it off
    val_speakers: float = 0.2          # share of training speakers held out for early stopping and temperature
    min_val_speakers: int = 3
    min_val_clips: int = 100           # below this the temperature is not fitted (T = 1): too little to be honest
    temperature_range: tuple = (0.5, 5.0)
    C: float = 1.0                     # inverse L2 strength of the linear head, as scikit-learn's LogisticRegression
    select: bool = True                # also train the linear head; keep whichever is better on held-out speakers
    folds: int = 3                     # speaker folds for that choice, the epochs and the temperature (1: one split)
    network_from: tuple = (16, 128)    # fewer speakers or a smaller input than this: the linear head, no contest (E69 B)
    refit_all: bool = True             # then retrain the chosen head on every training speaker, for the chosen epochs
    seed: int = 0


@dataclass
class AdaptConfig:
    level: str = "auto"                # auto: the largest level the answers can support, chosen by the guard
    rank: int = 4
    steps: int = 150
    lr: float = 0.05
    l2: float = 0.5                    # pull back to 'no change' (L2-SP), per answer-averaged loss
    folds: int = 4                     # k-fold guard before keeping the adapter
    min_answers: int = 2
    min_gain_nats: float = 0.01        # the adapter must lower held-out log-loss by more than this
    min_answers_for: tuple = (("bias", 2), ("affine", 8), ("lora", 16))   # what 'auto' may try at each count


# ------------------------------------------------------------------------------------------------ baseline

def speaker_normalise(X: np.ndarray, spk: np.ndarray, ref: dict | None = None) -> np.ndarray:
    """z-score each speaker's embeddings against their own reference clips (all their clips by default)."""
    out = np.empty_like(X, dtype=np.float32)
    for s in np.unique(spk):
        idx = np.where(spk == s)[0]
        r = X[ref[s]] if ref is not None and s in ref else X[idx]
        out[idx] = (X[idx] - r.mean(0)) / (r.std(0) + 1e-6)
    return out


def _t(a, dtype=torch.float32):
    return torch.as_tensor(np.asarray(a), dtype=dtype)


# ------------------------------------------------------------------------------------------------ generic

def fit_generic(X: np.ndarray, y: np.ndarray, spk: np.ndarray, cfg: TrainConfig | None = None,
                neutral: np.ndarray | None = None) -> tuple[VoiceHead, dict]:
    """Train the shared head on speaker-normalised embeddings. Returns the head and a report.

    With ``cfg.select`` the network and the linear head are both trained on the same split and the one with the lower
    log-loss on the held-out speakers is kept: with few speakers or small inputs the linear head often wins, and
    the network should never be worse than the head it replaces."""
    cfg = cfg or TrainConfig()
    rng = np.random.default_rng(cfg.seed)
    speakers = rng.permutation(np.unique(spk))
    if cfg.folds > 1 and len(speakers) >= 2 * cfg.folds:
        groups = [set(g.tolist()) for g in np.array_split(speakers, cfg.folds)]
    else:
        n_val = min(max(cfg.min_val_speakers, int(round(len(speakers) * cfg.val_speakers))), len(speakers) - 2)
        groups = [set(speakers[:n_val].tolist())] if n_val > 0 else []
    small = len(speakers) < cfg.network_from[0] or X.shape[1] < cfg.network_from[1]
    if small and cfg.select:
        cands = [0]                    # too few speakers to tell a network from the linear head reliably
    else:
        cands = [cfg.hidden, 0] if (cfg.select and cfg.hidden and groups) else [cfg.hidden]
    # every candidate on every fold: held-out loss, best epoch, and out-of-fold logits for the temperature
    loss = {h: [] for h in cands}
    eps = {h: [] for h in cands}
    oof = {h: np.zeros((len(y), 4), np.float32) for h in cands}
    held = np.zeros(len(y), bool)
    for g in groups:
        va = np.isin(spk, list(g))
        tr = ~va
        held |= va
        for h in cands:
            m, v, e = _fit_one(X, y, tr, va, cfg, h)
            loss[h].append(v)
            eps[h].append(e)
            with torch.no_grad():
                oof[h][va] = m(_t(X[va]), calibrated=False).numpy()
    if groups:
        # compare candidates as the engine will use them: each with its own temperature, on out-of-fold clips
        temps, cal = {}, {}
        for h in cands:
            temps[h] = _temperature_from_logits(oof[h][held], y[held], cfg.temperature_range) \
                if held.sum() >= cfg.min_val_clips else 1.0
            cal[h] = F.cross_entropy(_t(oof[h][held]) / temps[h], _t(y[held], torch.long)).item()
        hidden = min(cands, key=lambda h: cal[h])
        epochs = int(np.median(eps[hidden])) or cfg.max_epochs
        t = temps[hidden]
    else:
        hidden, epochs, t = cands[0], cfg.max_epochs, 1.0
    everyone = np.ones(len(y), bool)
    # the held-out speakers chose the head, its epochs and its temperature; now every speaker teaches it
    head, _, _ = _fit_one(X, y, everyone, ~everyone, cfg, hidden, epochs=epochs)
    head.log_t.fill_(float(np.log(t)))
    head.eval()
    return head, {"epochs": epochs, "val_loss": cal[hidden] if groups else None, "temperature": t,
                  "folds": len(groups), "kind": "linear" if head.linear else f"network ({head.hidden} hidden)",
                  "candidates": {("linear" if h == 0 else f"network {h}"): round(cal[h], 4)
                                 for h in cands} if groups else {},
                  "population": population_directions(head, X, y, spk, neutral)}


def _fit_linear(X, y, tr, va, cfg: TrainConfig) -> tuple[VoiceHead, float, int]:
    """The linear head as a multinomial logistic regression: convex, full batch, L-BFGS, L2 = 1 / (2 C n)."""
    torch.manual_seed(cfg.seed)
    n_states = max(int(y.max()) + 1 if len(y) else 4, 4)
    head = VoiceHead(X.shape[1], 0, cfg.proj, n_states=n_states)
    head.set_scaler(X[tr])
    counts = np.bincount(y[tr], minlength=n_states).astype(float)
    w = _t(np.where(counts > 0, counts.sum() / (len(counts) * np.maximum(counts, 1)), 0.0)) if cfg.class_weights \
        else None
    Xt, yt = _t(X[tr]), _t(y[tr], torch.long)
    params = [p for p in head.parameters() if p.requires_grad]
    lam = 1.0 / (2 * cfg.C * max(len(yt), 1))
    opt = torch.optim.LBFGS(params, lr=1.0, max_iter=500, history_size=20, line_search_fn="strong_wolfe")

    def closure():
        opt.zero_grad()
        loss = F.cross_entropy(head(Xt, calibrated=False), yt, w) + lam * sum((p ** 2).sum() for n, p in
                                                                               head.named_parameters() if "weight" in n)
        loss.backward()
        return loss
    opt.step(closure)
    head.eval()
    if va.any():
        with torch.no_grad():
            v = F.cross_entropy(head(_t(X[va]), calibrated=False), _t(y[va], torch.long), w).item()
    else:
        v = float("inf")
    return head, v, 0


def _fit_one(X, y, tr, va, cfg: TrainConfig, hidden: int, epochs: int | None = None) -> tuple[VoiceHead, float, int]:
    """One head; with ``epochs`` it trains for exactly that many (the refit), otherwise until the held-out
    speakers stop improving, and reports the epoch of its best held-out loss."""
    if hidden == 0:
        return _fit_linear(X, y, tr, va, cfg)
    torch.manual_seed(cfg.seed)
    rng = np.random.default_rng(cfg.seed)
    n_states = int(y.max()) + 1 if len(y) else 4
    head = VoiceHead(X.shape[1], hidden, cfg.proj, n_states=max(n_states, 4), dropout=cfg.dropout)
    head.set_scaler(X[tr])
    counts = np.bincount(y[tr], minlength=head.n_states).astype(float)
    w = _t(np.where(counts > 0, counts.sum() / (len(counts) * np.maximum(counts, 1)), 0.0)) if cfg.class_weights \
        else None
    opt = torch.optim.AdamW(head.parameters(), lr=cfg.lr, weight_decay=cfg.weight_decay)
    n_ep = epochs or cfg.max_epochs
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=cfg.max_epochs)
    Xt, yt = _t(X[tr]), _t(y[tr], torch.long)
    Xv, yv = (_t(X[va]), _t(y[va], torch.long)) if va.any() else (None, None)
    best, best_state, bad, best_epoch = float("inf"), None, 0, n_ep
    g = torch.Generator().manual_seed(cfg.seed)
    for epoch in range(n_ep):
        head.train()
        perm = torch.randperm(len(Xt), generator=g)
        for i in range(0, len(Xt), cfg.batch):
            b = perm[i:i + cfg.batch]
            xb, yb = Xt[b], yt[b]
            if cfg.mixup > 0 and len(b) > 1:
                lam = float(rng.beta(cfg.mixup, cfg.mixup))
                j = torch.randperm(len(b), generator=g)
                logits = head(lam * xb + (1 - lam) * xb[j], calibrated=False)
                loss = lam * F.cross_entropy(logits, yb, w, label_smoothing=cfg.label_smoothing) + \
                    (1 - lam) * F.cross_entropy(logits, yb[j], w, label_smoothing=cfg.label_smoothing)
            else:
                loss = F.cross_entropy(head(xb, calibrated=False), yb, w, label_smoothing=cfg.label_smoothing)
            opt.zero_grad()
            loss.backward()
            opt.step()
        sched.step()
        if Xv is None:
            continue
        head.eval()
        with torch.no_grad():
            v = F.cross_entropy(head(Xv, calibrated=False), yv, w).item()
        if v < best - 1e-4:
            best, bad, best_epoch = v, 0, epoch + 1
            best_state = {k: t.clone() for k, t in head.state_dict().items()}
        else:
            bad += 1
            if bad >= cfg.patience:
                break
    if best_state is not None:
        head.load_state_dict(best_state)
    head.eval()
    return head, best, best_epoch


def fit_temperature(head: VoiceHead, X: np.ndarray, y: np.ndarray, bounds: tuple = (0.5, 5.0)) -> float:
    """One number that makes the probabilities honest on speakers the head did not train on."""
    with torch.no_grad():
        logits = head(_t(X), calibrated=False).numpy()
    t = _temperature_from_logits(logits, y, bounds)
    with torch.no_grad():
        head.log_t.fill_(float(np.log(t)))
    return head.temperature


def _temperature_from_logits(logits: np.ndarray, y: np.ndarray, bounds: tuple = (0.5, 5.0)) -> float:
    logits = _t(logits)
    yt = _t(y, torch.long)
    log_t = torch.zeros((), requires_grad=True)
    opt = torch.optim.LBFGS([log_t], lr=0.1, max_iter=100)

    def closure():
        opt.zero_grad()
        loss = F.cross_entropy(logits / log_t.exp(), yt)
        loss.backward()
        return loss
    opt.step(closure)
    return float(log_t.detach().clamp(float(np.log(bounds[0])), float(np.log(bounds[1]))).exp())


@torch.no_grad()
def population_directions(head: VoiceHead, X: np.ndarray, y: np.ndarray, spk: np.ndarray,
                          neutral: np.ndarray | None = None) -> list[list[float]]:
    """Typical direction of each state in the signature space, in each speaker's own z units (docs/29)."""
    Z = head.features(_t(X)).numpy()
    zs, ys = [], []
    for s in np.unique(spk):
        idx = np.where(spk == s)[0]
        r = idx[neutral[idx]] if neutral is not None and neutral[idx].sum() >= 2 else idx
        zs.append((Z[idx] - Z[r].mean(0)) / (Z[r].std(0) + 1e-3))
        ys.append(y[idx])
    zs, ys = np.vstack(zs), np.concatenate(ys)
    return [zs[ys == k].mean(0).tolist() if np.any(ys == k) else [0.0] * Z.shape[1] for k in range(head.n_states)]


# ------------------------------------------------------------------------------------------------ personal

def _fit_adapter(head: VoiceHead, X: np.ndarray, y: np.ndarray, cfg: AdaptConfig) -> PersonalAdapter:
    head.eval()
    for p in head.parameters():
        p.requires_grad_(False)
    a = PersonalAdapter(head, cfg.level, cfg.rank)
    opt = torch.optim.Adam(a.parameters(), lr=cfg.lr)
    Xt, yt = _t(X), _t(y, torch.long)
    for _ in range(cfg.steps):
        loss = F.cross_entropy(head(Xt, a), yt) + cfg.l2 * a.penalty() / max(len(y), 1) ** 0.5
        opt.zero_grad()
        loss.backward()
        opt.step()
    for p in head.parameters():
        p.requires_grad_(True)
    return a


def _nll(head, X, y, a=None) -> float:
    with torch.no_grad():
        return F.cross_entropy(head(_t(X), a), _t(y, torch.long)).item()


def personalise(head: VoiceHead, X: np.ndarray, y: np.ndarray, cfg: AdaptConfig | None = None,
                seed: int = 0) -> tuple[PersonalAdapter | None, dict]:
    """Fine-tune a personal adapter on the person's answers; keep it only if it helps on answers it did not see.

    With ``level="auto"`` every level the number of answers allows is tried under the same guard and the one with
    the largest gain on unseen answers is kept (a few answers can move a bias; it takes more to bend the space)."""
    cfg = cfg or AdaptConfig()
    if cfg.level != "auto":
        return _personalise_level(head, X, y, cfg, seed)
    from dataclasses import replace
    best, tried = (None, {"kept": False, "why": "too few answers"}), {}
    for level, need in cfg.min_answers_for:
        if len(y) < need:
            continue
        a, info = _personalise_level(head, X, y, replace(cfg, level=level), seed)
        tried[level] = round(info.get("gain_nats", 0.0), 4)
        if a is not None and (best[0] is None or info["gain_nats"] > best[1]["gain_nats"]):
            best = (a, info | {"level": level})
    if best[0] is None and tried:
        best = (None, {"kept": False, "why": "did not help on unseen answers"})
    return best[0], best[1] | {"tried": tried}


def _personalise_level(head: VoiceHead, X: np.ndarray, y: np.ndarray, cfg: AdaptConfig,
                       seed: int) -> tuple[PersonalAdapter | None, dict]:
    torch.manual_seed(seed)
    if len(y) < cfg.min_answers:
        return None, {"kept": False, "why": "too few answers"}
    folds = min(cfg.folds, len(y))
    order = np.random.default_rng(seed).permutation(len(y))
    gains = []
    for f in range(folds):
        te = order[f::folds]
        tr = np.setdiff1d(order, te)
        if len(tr) == 0:
            continue
        a = _fit_adapter(head, X[tr], y[tr], cfg)
        gains.append(_nll(head, X[te], y[te]) - _nll(head, X[te], y[te], a))
    gain = float(np.mean(gains)) if gains else 0.0
    # keep it only if the gain holds at the lower end of its uncertainty across folds, not just on average:
    # with a handful of answers the average alone accepted adapters that then made things worse (E69)
    lower = gain - (float(np.std(gains, ddof=1)) / np.sqrt(len(gains)) if len(gains) > 1 else abs(gain))
    if lower <= cfg.min_gain_nats:
        return None, {"kept": False, "why": "did not help on unseen answers", "gain_nats": gain, "lower": lower}
    return _fit_adapter(head, X, y, cfg), {"kept": True, "gain_nats": gain, "lower": lower}
