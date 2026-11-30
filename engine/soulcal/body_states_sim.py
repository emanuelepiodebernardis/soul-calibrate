"""Can the readings tell the state, and the load? A simulation built from what the research says (docs/35).

Synthetic people live 28 days in half-hour windows. Each has hidden states (calm, energized, tense, low) and a body
that shows them in a personal way: the population map plus a personal offset, with the energized and tense states
close in the body, as the meta-analyses find. Walks raise the heart rate without any feeling. Tense moments that are
socially evaluative or uncontrollable (40% of them) also raise cortisol, with a 25-minute delay; a bad night adds
to the next morning. Every day a few picture answers arrive; 15% of people find it hard to say how they feel and
their answers are often wrong.

Questions: how well the four states are read from the body alone, with the population map, with the person's own
answers, and with both; how much better activation is read than pleasantness; how well a body load follows cortisol,
without and with saliva samples; and whether "looks like the moments you picked X" helps people who cannot name it,
or teaches the map its own errors.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from . import body_states as B
from .schema import STATES

IDX = {s: i for i, s in enumerate(STATES)}
WINDOWS_PER_DAY = 32          # waking half hours
DAYS = 28
CHECKPOINTS = (3, 7, 14, 28)  # days of answers before testing


@dataclass
class World:
    personal_sd: float = 0.55     # how much a person's body differs from the population map
    noise: float = 0.7           # window-to-window noise of the signals
    eda: bool = True             # the device measures skin conductance
    walk_share: float = 0.10
    answers_per_day: int = 3
    low_awareness_share: float = 0.15
    p_right: float = 0.8         # typical: picks a figure of the right state
    p_right_low: float = 0.45    # finds it hard to say
    social_share: float = 0.40   # tense moments that also raise cortisol (Dickerson & Kemeny 2004)
    accept_hint: float = 0.6     # an unsure person takes the mirror's suggestion


def _person(rng, w: World):
    centres = {s: np.asarray(B.POPULATION[s]) + rng.normal(0, w.personal_sd, 3) for s in STATES}
    freq = rng.dirichlet([3, 2, 2, 1.5])
    stay = rng.uniform(0.6, 0.85)
    low_aw = rng.random() < w.low_awareness_share
    return centres, freq, stay, low_aw


def _states(rng, freq, stay, n):
    s = [rng.choice(4, p=freq)]
    for _ in range(n - 1):
        s.append(s[-1] if rng.random() < stay else rng.choice(4, p=freq))
    return np.array(s)


def _signals(rng, centre, walking, w: World):
    act, rec, _ = centre + rng.normal(0, w.noise, 3)
    hr = 0.7 * act - 0.5 * rec + (1.5 if walking else 0.0) + rng.normal(0, 0.3)
    hrv = -0.5 * act + 0.7 * rec - (0.6 if walking else 0.0) + rng.normal(0, 0.3)
    eda = 0.8 * act + (0.4 if walking else 0.0) + rng.normal(0, 0.4) if w.eda else None
    motion = (2.5 if walking else 0.0) + rng.normal(0, 0.4)
    return B.Window(0, heart_rate=70 + 8 * hr, hrv_rmssd=40 + 10 * hrv,
                    eda=None if eda is None else 2 + eda, motion=motion)


NORMS = B.Norms(mean={"heart_rate": 70, "hrv_rmssd": 40, "eda": 2, "motion": 0},
                sd={"heart_rate": 8, "hrv_rmssd": 10, "eda": 1, "motion": 1})


def _answer(rng, true_state: int, low_aw: bool, w: World) -> str | None:
    p = w.p_right_low if low_aw else w.p_right
    if rng.random() < 0.08:
        return "neutral"
    s = STATES[true_state] if rng.random() < p else STATES[rng.choice([i for i in range(4) if i != true_state])]
    figs = [f for f, v in B.PICTURES.items() if v[0] == s]
    return figs[rng.integers(len(figs))]


def _answer_slots(k: int) -> set[int]:
    return {int(round(v)) for v in np.linspace(4, WINDOWS_PER_DAY - 4, k)} if k > 1 else {16}


def run_person(rng, w: World, hints: str = "none"):
    """One person, 28 days. hints: none | shown_excluded (mirror shown, hinted answers not learnt) | shown_learnt."""
    centres, freq, stay, low_aw = _person(rng, w)
    n = WINDOWS_PER_DAY * DAYS
    st = _states(rng, freq, stay, n)
    load = B.BodyLoad()
    maps = {"population": B.StateMap(shrink=1e9), "personal": B.StateMap(shrink=1e-6), "both": B.StateMap()}
    xs, results = [], {}
    night_bad = 0.0
    answers = right = 0
    cort_true, cort_x = [], []
    social_pulse = 0.0
    for t in range(n):
        day, slot = divmod(t, WINDOWS_PER_DAY)
        if slot == 0:                                       # the night before: worse after tense days
            tense_yday = np.mean(st[max(0, t - WINDOWS_PER_DAY):t] == IDX["tense"]) if t else 0.2
            for _ in range(6):
                nw = B.Window(minute=t * 30 - 1, asleep=True,
                              heart_rate=70 + 8 * (1.5 * tense_yday + rng.normal(0, 0.4)),
                              hrv_rmssd=40 + 10 * (-1.5 * tense_yday + rng.normal(0, 0.4)))
                a, r = B.axes(nw, NORMS)
                load.update(nw, a, r)
            night_bad = 1.5 * tense_yday
        walking = rng.random() < w.walk_share
        win = _signals(rng, centres[STATES[st[t]]], walking, w)
        win.minute = t * 30
        a, r = B.axes(win, NORMS)
        lv = load.update(win, a, r)
        x = (a, r, lv)
        xs.append(x)
        # cortisol (log units): daily rhythm + delayed response to socially evaluative tension + the night
        if st[t] == IDX["tense"] and rng.random() < w.social_share:
            social_pulse += 0.5
        social_pulse *= math.exp(-30 / 60)
        hours = slot * 0.5 + 0.5
        cort_true.append(B.CortisolAnchor.rhythm(hours) + 0.8 * social_pulse + 0.15 * night_bad
                         + rng.normal(0, 0.12))
        cort_x.append((hours, lv))
        # answers
        if slot in _answer_slots(w.answers_per_day):
            hint = maps["both"].mirror(x) if hints != "none" and low_aw else None
            fig = _answer(rng, st[t], low_aw, w)
            after_hint = False
            if hint and rng.random() < w.accept_hint:
                fig = [f for f, v in B.PICTURES.items() if v[0] == hint][0]
                after_hint = True
            s, _, _ = B.picture_answer(fig)
            if s:
                answers += 1
                right += s == STATES[st[t]]
                for m in maps.values():
                    m.learn(x, s, after_hint=after_hint and hints == "shown_excluded")
        if slot == WINDOWS_PER_DAY - 1 and day + 1 in CHECKPOINTS:
            results[day + 1] = {k: _copy(m) for k, m in maps.items()}
    return {"states": st, "x": xs, "maps": results, "low_aw": low_aw, "answers_right": right / max(answers, 1),
            "cort": np.array(cort_true), "cort_x": cort_x}


def _copy(m: B.StateMap) -> B.StateMap:
    c = B.StateMap(shrink=m.shrink)
    c.sums = {k: v.copy() for k, v in m.sums.items()}
    c.sq = {k: v.copy() for k, v in m.sq.items()}
    c.counts = dict(m.counts)
    return c


def _score(m: B.StateMap, xs, st, sample):
    pred = np.array([max((p := m.proba(xs[i])), key=p.get) for i in sample])
    truth = np.array([STATES[st[i]] for i in sample])
    active = lambda s: s in ("energized", "tense")
    pleasant = lambda s: s in ("energized", "calm")
    acc = float(np.mean(pred == truth))
    act = float(np.mean([active(a) == active(b) for a, b in zip(pred, truth)]))
    val = float(np.mean([pleasant(a) == pleasant(b) for a, b in zip(pred, truth)]))
    tense_p = np.array([m.proba(xs[i])["tense"] for i in sample])
    y = truth == "tense"
    auc = _auc(tense_p, y)
    return acc, act, val, auc


def _auc(score, y):
    pos, neg = score[y], score[~y]
    if len(pos) == 0 or len(neg) == 0:
        return float("nan")
    order = np.argsort(np.concatenate([pos, neg]))
    ranks = np.empty(len(order))
    ranks[order] = np.arange(1, len(order) + 1)
    return float((ranks[: len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg)))


def simulate(people: int = 200, seed: int = 0, w: World | None = None) -> dict:
    w = w or World()
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(people):
        r = run_person(np.random.default_rng([seed, i]), w)
        test = rng.choice(len(r["x"]), 300, replace=False)
        for day, maps in r["maps"].items():
            for k, m in maps.items():
                acc, act, val, auc = _score(m, r["x"], r["states"], test)
                rows.append({"day": day, "map": k, "acc": acc, "act": act, "val": val, "auc": auc,
                             "low_aw": r["low_aw"]})
        rows.append({"cortisol": _cortisol(r, np.random.default_rng([seed, i, 7]))})
    return {"rows": rows, "world": w}


def _cortisol(r, rng) -> dict:
    """Correlation with true log cortisol at held-out moments: rhythm only, plus load, plus saliva anchors."""
    n = len(r["cort"])
    test = rng.choice(n, 60, replace=False)
    pool = np.setdiff1d(np.arange(n), test)
    out = {}
    y = r["cort"][test]
    rh = np.array([B.CortisolAnchor.rhythm(r["cort_x"][i][0]) for i in test])
    out["rhythm"] = float(np.corrcoef(rh, y)[0, 1])
    load_only = np.array([r["cort_x"][i][1] for i in test])
    out["load_only"] = float(np.corrcoef(load_only, y)[0, 1])
    for k in (0, 4, 8, 16):
        anc = B.CortisolAnchor()
        for i in rng.choice(pool, k, replace=False):
            h, lv = r["cort_x"][i]
            anc.add(h, lv, r["cort"][i])
        est = np.array([anc.estimate(*r["cort_x"][i]) for i in test])
        out[f"anchored_{k}"] = float(np.corrcoef(est, y)[0, 1])
        out[f"anchored_{k}_beyond_rhythm"] = float(np.corrcoef(est - rh, y - rh)[0, 1])
    return out


def summarise(res: dict) -> dict:
    rows = [r for r in res["rows"] if "day" in r]
    t = {}
    for day in CHECKPOINTS:
        for k in ("population", "personal", "both"):
            for grp, sel in (("all", lambda r: True), ("finds it hard", lambda r: r["low_aw"]),
                             ("typical", lambda r: not r["low_aw"])):
                rr = [r for r in rows if r["day"] == day and r["map"] == k and sel(r)]
                if rr:
                    t[f"{k}|{day}|{grp}"] = {m: float(np.nanmean([r[m] for r in rr])) for m in ("acc", "act", "val", "auc")}
    cort = [r["cortisol"] for r in res["rows"] if "cortisol" in r]
    t["cortisol"] = {k: float(np.nanmean([c[k] for c in cort])) for k in cort[0]}
    return t


def hints_check(people: int = 150, seed: int = 3, w: World | None = None) -> dict:
    """People who find it hard to say: answers and the map, without the mirror, with it (hinted answers learnt or not)."""
    w = w or World(low_awareness_share=1.0)
    out = {}
    for mode in ("none", "shown_excluded", "shown_learnt"):
        acc, ans = [], []
        rng = np.random.default_rng(seed)
        for i in range(people):
            r = run_person(np.random.default_rng([seed, i]), w, hints=mode)
            test = rng.choice(len(r["x"]), 300, replace=False)
            acc.append(_score(r["maps"][28]["both"], r["x"], r["states"], test)[0])
            ans.append(r["answers_right"])
        out[mode] = {"map_acc_28d": float(np.mean(acc)), "answers_right": float(np.mean(ans))}
    return out


def answers_check(people: int = 80, seed: int = 2) -> dict:
    """Pictures take a second to answer; if that means more answers a day, how much does the map gain?"""
    out = {}
    for k in (1, 3, 6):
        t = summarise(simulate(people, seed, World(answers_per_day=k)))
        out[k] = {d: t[f"both|{d}|all"]["acc"] for d in CHECKPOINTS}
    return out


def sensitivity(people: int = 80) -> list[dict]:
    """How the reading depends on how different people's bodies are, on noise, and on skin conductance."""
    out = []
    for psd in (0.3, 0.55, 0.8):
        for noise in (0.5, 0.7, 0.9):
            for eda in (True, False):
                t = summarise(simulate(people, 11, World(personal_sd=psd, noise=noise, eda=eda)))
                out.append({"personal_sd": psd, "noise": noise, "eda": eda,
                            "population_28": t["population|28|all"]["acc"], "both_28": t["both|28|all"]["acc"],
                            "both_28_activation": t["both|28|all"]["act"], "both_28_pleasant": t["both|28|all"]["val"]})
    return out
