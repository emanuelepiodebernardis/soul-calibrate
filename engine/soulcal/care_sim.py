"""Does the two-layer design make sense? A simulation built from published effect sizes (docs/33).

What it is: a model of people with one or more problems (sleep, low mood, worry, social anxiety, panic, stress)
that co-occur as they do in symptom networks, followed for 12 weeks under different ways of offering help.
Programme effects, the bridge role of sleep and the gap between people with and without symptoms come from
the literature; everything else (who flags what, burden, dropout, how much light help does) is an assumption,
named below, and the checks vary the ones that decide the result.

What it is not: evidence that the design works. It tells whether the design is coherent, where it should beat
simpler designs, and which assumptions the pilot has to measure first.

Calibration targets (the model must reproduce them before anything else is read):
* digital CBT for insomnia in people with insomnia and depressive symptoms: insomnia g = 0.76, depressive
  symptoms g = 0.48 (Henry et al. 2021, J Sleep Res);
* apps for depression: g = 0.52 in samples with symptoms, 0.21 in unselected samples (Linardon et al. 2024).

Strategies compared (all Layer-2 strategies also get Layer 1, the two-weekly check, step-down and a person when
not on track, so they differ only in how flags turn into programmes):
* control: nothing;
* layer1: light offers for everyone, no programmes;
* generic: one transdiagnostic programme for anyone who flags anything (the Wellbeing Course: d = 0.58 on
  depression, 0.52 on anxiety; Titov et al. 2011);
* all_at_once: every flagged problem's programme at the same time;
* planner: the graph planner of care.py (clusters, leverage, at most two at a time, a queue);
* planner_reading: the planner, plus problems the reading suggests and the person accepts.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from . import care

CONCERNS = list(care.CONCERNS)
IDX = {c: i for i, c in enumerate(CONCERNS)}
PREVALENCE = {"sleep": 0.30, "low_mood": 0.22, "worry": 0.22, "social_anxiety": 0.10, "panic": 0.05, "stress": 0.30}
GENERIC_REACH = {"low_mood": 0.58, "worry": 0.52, "social_anxiety": 0.40, "panic": 0.40, "stress": 0.40, "sleep": 0.20}
GENERIC_WEEKS, GENERIC_MINUTES = 8, 50
WEEKS = 12
SLEEP_BRIDGE = 0.32      # extra improvement per unit of sleep improvement, times the concern's sleep weight (calibrated)
RELIABLE = 0.5           # reliable change, in SD units of the problem
MEASURE_NOISE = 0.35


@dataclass
class Assumptions:
    """The parts not taken from the literature. Defaults are the conservative round."""

    flag_sensitivity: float = 0.75    # P(flag | the problem is there)
    flag_false: float = 0.08          # P(flag | it is not)
    check_sens: float = 0.85          # the short check confirms a real problem
    check_spec: float = 0.85          # ... and rules out one that is not there
    app_vs_trial: float = 0.80        # engagement in an app relative to the trials the effects come from
    burden: float = 0.35              # each extra programme at once lowers engagement by this factor
    dropout_hazard: float = 0.012     # weekly dropout at 50 minutes a week; grows with minutes
    light_effect: float = 0.12        # Layer 1 on a problem that is there, over 12 weeks
    human_boost: float = 1.5          # a person added after "not on track" (human support roughly doubles effects)
    reading_sens: dict = field(default_factory=lambda: {"sleep": 0.80, "low_mood": 0.55, "worry": 0.55,
                                                       "social_anxiety": 0.30, "panic": 0.35, "stress": 0.40})
    accept_suggestion: float = 0.70


def _population(rng, n: int):
    """Latent severities with comorbidity from shared processes; a problem is 'there' above its prevalence cut."""
    k = len(CONCERNS)
    R = np.eye(k)
    for i, a in enumerate(CONCERNS):
        for j, b in enumerate(CONCERNS):
            if i != j:
                R[i, j] = 0.15 + 0.5 * care.overlap(a, b)
    w, v = np.linalg.eigh(R)
    R = v @ np.diag(np.clip(w, 1e-3, None)) @ v.T
    z = rng.multivariate_normal(np.zeros(k), R, size=n)
    thr = np.array([np.quantile(z[:, i], 1 - PREVALENCE[c]) for i, c in enumerate(CONCERNS)])
    return z, thr


def _capacity(z, thr, floor_gap: float):
    """How much room a person has to improve on each problem: the gap above a floor, scaled so that people with
    the problem average 1. People without it have little room (the floor effect behind g = 0.21 vs 0.52)."""
    floor = thr - floor_gap
    room = np.clip(z - floor, 0, None)
    mean_present = np.array([room[z[:, i] > thr[i], i].mean() for i in range(z.shape[1])])
    return np.clip(room / mean_present, 0, 2.5)


def calibrate_floor(rng, n: int = 20000, target: float = 0.21 / 0.52) -> float:
    z, thr = _population(rng, n)
    i = IDX["low_mood"]
    best, gap = 1e9, 1.0
    for g in np.linspace(0.2, 3.0, 57):
        cap = _capacity(z, thr, g)
        r = abs(cap[:, i].mean() - target)
        if r < best:
            best, gap = r, g
    return float(gap)


@dataclass
class _Prog:
    key: str
    weeks_done: float = 0.0
    boost: float = 1.0


def _reach(prog: str) -> np.ndarray:
    if prog == "generic":
        return np.array([GENERIC_REACH[c] for c in CONCERNS])
    eff = care.PROGRAMMES[prog]["effect"]
    return np.array([eff * care.programme_reach(prog, c) for c in CONCERNS])


REACH = {p: _reach(p) for p in list(care.PROGRAMMES) + ["generic"]}
LENGTH = {**{p: v["weeks"] for p, v in care.PROGRAMMES.items()}, "generic": GENERIC_WEEKS}
MINUTES = {**{p: v["minutes_week"] for p, v in care.PROGRAMMES.items()}, "generic": GENERIC_MINUTES}
SLEEP_W = np.array([care.CONCERNS[c]["processes"].get("sleep_disruption", 0.0) for c in CONCERNS])


def _gain(progs: list[_Prog], cap, resp, a: Assumptions, light: bool, k_active: int) -> np.ndarray:
    """Improvement so far (SD units of each problem) from the weeks done in each programme."""
    d = np.zeros(len(CONCERNS))
    for p in progs:
        dose = min(1.0, p.weeks_done / LENGTH[p.key])
        d += REACH[p.key] * dose * p.boost
    d = d + SLEEP_BRIDGE * SLEEP_W * d[IDX["sleep"]] * (np.arange(len(CONCERNS)) != IDX["sleep"])
    d = d * cap * resp
    if light:
        d = d + a.light_effect * cap
    return d


def _run_person(rng, z, thr, cap, strategy: str, a: Assumptions, present, flags, suggested):
    resp = rng.lognormal(-0.125, 0.5)                    # people differ in how much any help helps them
    light = strategy != "control"
    if strategy in ("control", "layer1") or not (flags.any() or suggested.any()):
        d = _gain([], cap, resp, a, light, 0)
        return d, 0.0, False, False, 0.0
    if strategy == "planner_reading":
        flags = flags | suggested
    # the short check: it confirms or rules out each flag
    confirmed = flags & np.where(present, rng.random(len(CONCERNS)) < a.check_sens,
                                 rng.random(len(CONCERNS)) > a.check_spec)
    if not confirmed.any():
        d = _gain([], cap, resp, a, light, 0)
        return d, 0.0, False, False, 0.0
    names = [c for c in CONCERNS if confirmed[IDX[c]]]
    if strategy == "generic":
        order = ["generic"]
    elif strategy == "all_at_once":
        order = [care.CONCERNS[c]["programme"] for c in names]
    else:
        order = _planner_order(names, {c: z[IDX[c]] - thr[IDX[c]] for c in names},
                               by_severity="severity" in strategy)
    max_active = 99 if strategy == "all_at_once" else (1 if strategy == "generic" else care.MAX_ACTIVE)
    if strategy.startswith("planner") and strategy[-1].isdigit():
        max_active = int(strategy[-1])
    queue = list(dict.fromkeys(order))
    active: list[_Prog] = []
    done: list[_Prog] = []
    stopped = set()
    base = z.copy()
    minutes = 0.0
    dropped = referred = False
    for week in range(1, WEEKS + 1):
        while len(active) < max_active and queue:
            nxt = queue.pop(0)
            if nxt in stopped:
                continue
            active.append(_Prog(nxt))
        if not active:
            break
        k = len(active)
        eng = a.app_vs_trial / (1 + a.burden * (k - 1))
        m = sum(MINUTES[p.key] for p in active)
        minutes += m
        if rng.random() < a.dropout_hazard * (m / 50) ** 1.5:
            dropped = True
            break
        for p in active:
            p.weeks_done += eng
        if week % care.REVIEW_WEEKS == 0:
            d = _gain(active + done, cap, resp, a, light, k)
            measured = base - d + rng.normal(0, MEASURE_NOISE, len(CONCERNS))
            for p in list(active):
                own = [c for c in names if care.CONCERNS[c]["programme"] == p.key] if p.key != "generic" else names
                gone = all(measured[IDX[c]] < thr[IDX[c]] and d[IDX[c]] >= RELIABLE * 0.5 for c in own)
                finished = p.weeks_done >= LENGTH[p.key]
                if gone or finished:
                    active.remove(p)
                    done.append(p)
                    if gone:
                        # its concern is back in Layer 1; programmes for concerns now below cut-off are skipped
                        for c in names:
                            if measured[IDX[c]] < thr[IDX[c]]:
                                stopped.add(care.CONCERNS[c]["programme"])
                elif week >= care.NOT_ON_TRACK_WEEK and all(d[IDX[c]] < RELIABLE * 0.5 for c in own) and p.boost == 1.0:
                    p.boost = a.human_boost
                    referred = True
    d = _gain(active + done, cap, resp, a, light, 0)
    wasted = sum(min(p.weeks_done, LENGTH[p.key]) for p in active + done
                 if p.key != "generic" and not any(present[IDX[c]] for c in CONCERNS if care.CONCERNS[c]["programme"] == p.key))
    return d, minutes / WEEKS, dropped, referred, wasted


def _planner_order(names: list[str], sev: dict[str, float], by_severity: bool = False) -> list[str]:
    """The planner's order with the person's own severities (care.plan with leverage on z). With by_severity the
    graph is ignored: the most severe problem first, then the next (the ablation)."""
    if by_severity:
        return [care.CONCERNS[c]["programme"] for c in sorted(names, key=lambda c: -sev[c])]
    groups = care.clusters_of(names)
    leads = []
    for g in groups:
        lev = {c: (1 + sev[c]) * (1 + sum(care.overlap(c, o) for o in names if o != c)) for c in g}
        ranked = sorted(g, key=lambda c: lev[c], reverse=True)
        leads.append((ranked, max(lev.values())))
    leads.sort(key=lambda x: -x[1])
    order = [care.CONCERNS[r[0]]["programme"] for r, _ in leads]
    for r, _ in leads:
        order += [care.CONCERNS[c]["programme"] for c in r[1:]]
    return order


STRATEGIES = ["control", "layer1", "generic", "all_at_once", "planner", "planner_reading"]


def simulate(n: int = 3000, seeds: int = 3, a: Assumptions | None = None, strategies=STRATEGIES) -> dict:
    a = a or Assumptions()
    gap = calibrate_floor(np.random.default_rng(99))
    out = {s: [] for s in strategies}
    for seed in range(seeds):
        rng = np.random.default_rng(7000 + seed)
        z, thr = _population(rng, n)
        cap = _capacity(z, thr, gap)
        present = z > thr
        flags = np.where(present, rng.random(z.shape) < a.flag_sensitivity, rng.random(z.shape) < a.flag_false)
        sens = np.array([a.reading_sens[c] for c in CONCERNS])
        suggested = present & ~flags & (rng.random(z.shape) < sens * a.accept_suggestion)
        for s in strategies:
            for i in range(n):
                r2 = np.random.default_rng([9000 + seed, i])   # the same person draws the same luck in every arm
                d, mins, drop, ref, waste = _run_person(r2, z[i], thr, cap[i], s, a, present[i], flags[i], suggested[i])
                out[s].append((i + seed * n, d, mins, drop, ref, waste, present[i].copy(), flags[i].any(), z[i] - thr))
    return {"assumptions": a, "floor_gap": gap, "rows": out}


def summarise(res: dict) -> dict:
    rows = res["rows"]
    table = {}
    for s, rs in rows.items():
        l2 = [r for r in rs if r[7] and r[6].any()]          # flagged something and has at least one problem
        l1 = [r for r in rs if not r[7] and r[6].any()]      # has a problem but flagged nothing (Layer 1 only)
        none = [r for r in rs if not r[6].any()]
        def gains(rr):
            return np.array([g for r in rr for g in r[1][r[6]]]) if rr else np.array([0.0])
        worst = np.array([r[1][int(np.argmax(np.where(r[6], r[8], -9)))] for r in l2])
        rem = np.array([np.all(r[8][r[6]] - r[1][r[6]] < 0) for r in l2])
        table[s] = {
            "people_layer2": len(l2),
            "gain_problems": float(gains(l2).mean()),
            "gain_worst": float(worst.mean()),
            "reliable_worst": float((worst >= RELIABLE).mean()),
            "all_below_cut": float(rem.mean()),
            "minutes_week": float(np.mean([r[2] for r in l2])),
            "dropout": float(np.mean([r[3] for r in l2])),
            "person_review": float(np.mean([r[4] for r in l2])),
            "wasted_weeks": float(np.mean([r[5] for r in l2])),
            "gain_layer1_people": float(gains(l1).mean()),
            "gain_no_problem": float(np.mean([r[1].mean() for r in none])) if none else 0.0,
            "by_problems": {},
        }
        for lab, lo, hi in (("1", 1, 1), ("2", 2, 2), ("3+", 3, 9)):
            rr = [r for r in l2 if lo <= r[6].sum() <= hi]
            if not rr:
                continue
            w = np.array([r[1][int(np.argmax(np.where(r[6], r[8], -9)))] for r in rr])
            table[s]["by_problems"][lab] = {"people": len(rr), "gain_worst": float(w.mean()),
                                            "gain_problems": float(gains(rr).mean()),
                                            "minutes_week": float(np.mean([r[2] for r in rr])),
                                            "dropout": float(np.mean([r[3] for r in rr]))}
    return table


def calibration_check(n: int = 20000, seed: int = 1) -> dict:
    """Reproduce the two literature targets with the model's own pieces at trial engagement."""
    rng = np.random.default_rng(seed)
    gap = calibrate_floor(np.random.default_rng(99))
    z, thr = _population(rng, n)
    cap = _capacity(z, thr, gap)
    present = z > thr
    both = present[:, IDX["sleep"]] & present[:, IDX["low_mood"]]
    a = Assumptions(app_vs_trial=1.0, light_effect=0.0)
    full = [_Prog("sleep", weeks_done=LENGTH["sleep"])]
    d = np.array([_gain(full, cap[i], 1.0, a, False, 1) for i in np.where(both)[0]])
    lm = IDX["low_mood"]
    act = [_Prog("activation", weeks_done=LENGTH["activation"])]
    g_all = np.array([_gain(act, cap[i], 1.0, a, False, 1)[lm] for i in range(n)])
    return {"sleep_on_sleep": float(d[:, IDX["sleep"]].mean()), "sleep_on_low_mood": float(d[:, lm].mean()),
            "target_sleep": 0.76, "target_low_mood": 0.48,
            "app_with_symptoms": float(g_all[present[:, lm]].mean()), "app_unselected": float(g_all.mean()),
            "target_with_symptoms": 0.52, "target_unselected": 0.21, "floor_gap": gap,
            "comorbid_sleep_low": float(both.mean())}


ABLATIONS = ["all_at_once", "planner", "planner_severity", "planner_max1", "planner_severity_max1", "planner_max3"]


def ablation(n: int = 3000, seeds: int = 3) -> dict:
    """Which parts of the planner matter: the graph order (vs severity alone) and how many programmes at once."""
    t = summarise(simulate(n, seeds, None, ABLATIONS))
    return {s: {"gain_worst": t[s]["gain_worst"], "gain_problems": t[s]["gain_problems"],
                "minutes_week": t[s]["minutes_week"], "dropout": t[s]["dropout"],
                "three_plus": t[s]["by_problems"].get("3+", {})} for s in t}


def sensitivity(n: int = 1500, seeds: int = 2) -> list[dict]:
    """Vary the assumptions that decide the comparison: burden, how well people flag, engagement."""
    rows = []
    for burden in (0.0, 0.35, 0.7):
        for fs in (0.6, 0.75, 0.9):
            for avt in (0.8, 1.0):
                a = Assumptions(burden=burden, flag_sensitivity=fs, app_vs_trial=avt)
                t = summarise(simulate(n, seeds, a, ["generic", "all_at_once", "planner", "planner_reading"]))
                rows.append({"burden": burden, "flag_sensitivity": fs, "app_vs_trial": avt,
                             **{f"{s}_worst": t[s]["gain_worst"] for s in t},
                             **{f"{s}_minutes": t[s]["minutes_week"] for s in t},
                             **{f"{s}_dropout": t[s]["dropout"] for s in t}})
    return rows


def sequence_check(n: int = 20000, seed: int = 3, weeks: int = WEEKS, engagement: float = 0.8) -> dict:
    """People with both poor sleep and low mood, one programme at a time: sleep first, or mood first?"""
    rng = np.random.default_rng(seed)
    gap = calibrate_floor(np.random.default_rng(99))
    z, thr = _population(rng, n)
    cap = _capacity(z, thr, gap)
    both = (z[:, IDX["sleep"]] > thr[IDX["sleep"]]) & (z[:, IDX["low_mood"]] > thr[IDX["low_mood"]])
    a = Assumptions(light_effect=0.0)
    out = {}
    for name, order in (("sleep first", ["sleep", "activation"]), ("mood first", ["activation", "sleep"])):
        progs, left = [], weeks * engagement
        for p in order:
            w = min(LENGTH[p], left)
            progs.append(_Prog(p, weeks_done=w))
            left -= w / 1.0
        g = np.array([_gain(progs, cap[i], 1.0, a, False, 1) for i in np.where(both)[0]])
        out[name] = {"sleep": float(g[:, IDX["sleep"]].mean()), "low_mood": float(g[:, IDX["low_mood"]].mean()),
                     "worry": float(g[:, IDX["worry"]].mean())}
    out["people"] = int(both.sum())
    return out
