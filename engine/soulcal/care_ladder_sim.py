"""Small steps or full programmes? A year in simulation (docs/34).

The same people as care_sim (problems that co-occur through shared processes, published effects, the floor effect
for people without a problem), followed week by week for 52 weeks. What changes is how help is given:

* programmes (the care_sim planner): each flagged problem's full programme, at most two at once, in a queue;
* all at once: every flagged problem's full programme from week 1;
* one programme at a time;
* ladder: the care_ladder policy (the step with most help per effort first, the next only when the current ones
  are becoming habits and the person says yes, effort growing by at most 30% a week, at most three steps);
* ladder variants that remove one piece each: fast (a new step every week, no readiness, no load ceiling),
  severity (start on the worst problem's own track, no keystones), no habit (effort never shrinks with habit).

Help is modelled on processes: every step or programme improves the processes it works on, and a problem improves
as the weighted average of its processes. A track done in full reaches the published effect of its programme on
its own problem (care_ladder.SCALE), so steps and programmes are on the same scale.

Engagement, the part that decides the comparison, is an assumption built from three findings: about 30% of people
do not complete internet treatments (the weekly dropout is calibrated to that for one 50-minute-a-week programme
over 8 weeks); spikes in load relative to the last four weeks raise breakdowns in sport (acute:chronic ratio,
Gabbett 2016), used here for dropout; early improvement predicts staying and recovering (Lutz et al. 2017). After
dropping out, gains decay by a quarter over the year unless they rest on habits.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from . import care, care_ladder as L, care_sim as cs

PROG_TRACK = {"sleep": "sleep", "activation": "activate", "worry": "worry", "social": "connect", "panic": "body",
              "stress": "calm"}
SATURATE = 1.0
CHECKPOINTS = {"60 days": 9, "90 days": 13, "120 days": 17, "1 year": 52}
STRATEGIES = ["programmes", "all_at_once", "one_at_a_time", "ladder", "ladder_deep", "ladder_review", "ladder_fast", "ladder_severity",
              "ladder_no_habit"]


@dataclass
class Engagement:
    hazard_50: float = 0.044     # weekly dropout at 50 minutes a week: ~30% over 8 weeks (calibrated)
    base_hazard: float = 0.004   # life happens, whatever the load
    spike: float = 2.0           # dropout multiplier per unit of acute:chronic ratio above 1.3
    early_win: float = 0.6       # dropout multiplier once the worst problem has improved by 0.15 SD
    decay_after_drop: float = 0.25
    accept: float = 0.8          # the person says yes to an offered step
    pick_top: float = 0.7        # ... and picks the top suggestion (otherwise the second)


@dataclass
class _Work:
    track: str
    full: bool                   # a full programme (all three rungs at once) or one rung
    rung: int
    weeks: float                 # weeks of practice for full effect
    minutes: float
    progress: float = 0.0
    days_done: int = 0
    base: int = -1               # lowest rung this work includes (a jump to the full programme includes the skipped ones)

    def deltas(self) -> dict[str, float]:
        if self.full:
            share = sum(L.RUNG_SHARE)
            base = {p: w * L.SCALE[self.track] for p, w in L.TRACKS[self.track]["targets"].items()}
            return {p: v * share * min(self.progress, 1.0) for p, v in base.items()}
        d: dict[str, float] = {}
        for r in range(self.rung if self.base < 0 else self.base, self.rung + 1):
            _merge(d, L.rung_deltas(self.track, r))
        return {p: v * min(self.progress, 1.0) for p, v in d.items()}

    weeks_in: int = 0

    def load(self, habit: bool) -> float:
        a = 1 - math.exp(-self.days_done / L.HABIT_DAYS)
        ramp = 1.0 if self.full else min(1.0, (self.weeks_in + 1) / L.RAMP_WEEKS)
        return self.minutes * ramp * ((1 - 0.6 * a) if habit else 1.0)


def _programme(track: str) -> _Work:
    prog = [k for k, v in PROG_TRACK.items() if v == track][0]
    return _Work(track, True, 2, care.PROGRAMMES[prog]["weeks"], care.PROGRAMMES[prog]["minutes_week"])


def _merge(earned: dict[str, float], d: dict[str, float]) -> None:
    for p, v in d.items():
        earned[p] = earned.get(p, 0.0) + v


def _run(rng, names, sev, cap, resp, motivation, strategy: str, e: Engagement, weeks: int = 52):
    """One person, one strategy. Returns per-checkpoint (gain per concern, engaged, minutes) and habits formed."""
    habit = strategy != "ladder_no_habit"
    done_earned: dict[str, float] = {}      # deltas from finished or replaced work
    active: list[_Work] = []
    queue: list[str] = []
    ladder = None
    if strategy in ("programmes", "all_at_once", "one_at_a_time"):
        order = [PROG_TRACK[p] for p in cs._planner_order(names, {c: sev[c] for c in names})]
        queue = list(dict.fromkeys(order))
        cap_active = {"programmes": care.MAX_ACTIVE, "all_at_once": 99, "one_at_a_time": 1}[strategy]
    else:
        ladder = L.Ladder({c: sev[c] for c in names}, allow_gate=True,   # confirmed by the check: the partner allows it
                          deepen_first=strategy == "ladder_deep")
    history, out, engaged, dropped_week = [], {}, True, None
    gains_at_drop = None
    days_log: dict[str, list[int]] = {}
    had: dict[str, int] = {}                # highest rung of each track already given
    for week in range(1, weeks + 1):
        if engaged:
            # what is on the plate this week
            if ladder is None:
                while len([w for w in active]) < cap_active and queue:
                    active.append(_programme(queue.pop(0)))
            else:
                offer = None
                if strategy == "ladder_fast":
                    cands = ladder.candidates()
                    if cands and len(ladder.steps) < L.MAX_ACTIVE:
                        offer = cands[0][1:]
                elif strategy == "ladder_severity" and not ladder.steps and not ladder.paused:
                    worst = max(names, key=lambda c: sev[c])
                    track = [k for k, t in L.TRACKS.items() if t["index"] == worst][0]
                    offer = (track, 0)
                else:
                    offer = ladder.offer(week)
                    if (strategy == "ladder_review" and week >= care.NOT_ON_TRACK_WEEK
                            and (week - care.NOT_ON_TRACK_WEEK) % care.REVIEW_WEEKS == 0):
                        worst = max(names, key=lambda c: sev[c])
                        g_now = _gains(done_earned, active, names, cap, resp)
                        if g_now[worst] < cs.RELIABLE * 0.5:
                            up = ladder.escalate(worst)
                            if up:
                                ladder.make_room(*up)
                                kept = {x.track for x in ladder.steps}
                                for w in list(active):
                                    if w.track not in kept:
                                        _merge(done_earned, w.deltas())
                                        active.remove(w)
                                offer = up
                if offer and (rng.random() < e.accept or not ladder.steps):
                    cands = [c[1:] for c in ladder.candidates()]
                    if strategy == "ladder" and len(cands) > 1 and offer == cands[0] and rng.random() > e.pick_top:
                        alt = cands[1]
                        tot = ladder.current_load() + L.TRACKS[alt[0]]["rungs"][alt[1]][1]
                        if not ladder.load_history or tot <= ladder.ceiling():
                            offer = alt
                    ladder.accept(offer[0], offer[1], week)
                    for w in list(active):                      # a higher rung includes the one before
                        if w.track == offer[0]:
                            _merge(done_earned, w.deltas())
                            active.remove(w)
                    r = offer[1]
                    base = had.get(offer[0], -1) + 1
                    had[offer[0]] = max(had.get(offer[0], -1), r)
                    active.append(_Work(offer[0], False, r, L.RUNG_WEEKS[r], L.TRACKS[offer[0]]["rungs"][r][1],
                                        base=base))
                    # keep _Work and ladder steps in step
                    days_log.setdefault(offer[0], [])
            load = sum(w.load(habit) for w in active)
            chronic = max(np.mean(history[-4:]), 10.0) if history else max(load, 10.0)
            ratio = load / chronic if load > chronic + L.SMALL_STEP else min(load / chronic, L.MAX_RATIO)
            p_do = motivation * (1 - 0.5 * min(1.0, load / 150))
            days = {}
            for w in active:
                d = int(rng.binomial(7, p_do))
                w.days_done += d
                w.weeks_in += 1
                w.progress += d / 7 / w.weeks
                days[w.track] = d
            history.append(load)
            if ladder is not None:
                ladder.record_week(days)
                kept = {s.track for s in ladder.steps}
                for w in list(active):
                    if w.track not in kept:                     # paused by the ladder
                        _merge(done_earned, w.deltas())
                        active.remove(w)
            else:
                for w in list(active):
                    if w.progress >= 1.0:
                        _merge(done_earned, w.deltas())
                        active.remove(w)
            g = _gains(done_earned, active, names, cap, resp)
            h = e.base_hazard + e.hazard_50 * (load / 50) ** 1.5 * (1 + e.spike * max(0.0, ratio - L.MAX_RATIO))
            if week >= 4 and max(g.values(), default=0) >= 0.15:
                h *= e.early_win
            if rng.random() < h:
                engaged, dropped_week = False, week
                gains_at_drop = g
                habit_share = {w.track: 1 - math.exp(-w.days_done / L.HABIT_DAYS) for w in active}
        if not engaged:
            frac = min(1.0, (week - dropped_week) / 52)
            keep = 1 - e.decay_after_drop * frac * (1 - np.mean(list(habit_share.values())) if habit_share else 1)
            g = {c: v * keep for c, v in gains_at_drop.items()}
        for lab, wk in CHECKPOINTS.items():
            if week == wk:
                out[lab] = (dict(g), engaged, history[-1] if engaged else 0.0, len(active) if engaged else 0)
    habits = len(ladder.habits) if ladder is not None else 0     # steps that became kept habits in the year
    return out, habits


def _gains(done, active, names, cap, resp):
    tot = dict(done)
    for w in active:
        _merge(tot, w.deltas())
    return {c: _saturate(L.concern_gain(tot, c)) * cap[cs.IDX[c]] * resp for c in names}


def _saturate(g: float) -> float:
    """Diminishing returns: beyond one full programme's worth (about 1 SD) more help adds a third as much."""
    return g if g <= SATURATE else SATURATE + (g - SATURATE) / 3


def simulate(n: int = 2500, seeds: int = 2, e: Engagement | None = None, strategies=STRATEGIES,
             a: cs.Assumptions | None = None) -> dict:
    e = e or Engagement()
    a = a or cs.Assumptions()
    gap = cs.calibrate_floor(np.random.default_rng(99))
    rows = {s: [] for s in strategies}
    for seed in range(seeds):
        rng = np.random.default_rng(11000 + seed)
        z, thr = cs._population(rng, n)
        cap = cs._capacity(z, thr, gap)
        present = z > thr
        flags = np.where(present, rng.random(z.shape) < a.flag_sensitivity, rng.random(z.shape) < a.flag_false)
        for i in range(n):
            conf = flags[i] & present[i]          # flags the check confirms (false flags are dropped here)
            if not conf.any():
                continue
            names = [c for c in cs.CONCERNS if conf[cs.IDX[c]]]
            sev = {c: float(np.clip(z[i, cs.IDX[c]] - thr[cs.IDX[c]] + 0.5, 0.1, 3)) for c in names}
            pr = np.random.default_rng([12000 + seed, i])
            resp = pr.lognormal(-0.125, 0.5)
            motivation = float(pr.beta(6, 3))
            for s in strategies:
                r2 = np.random.default_rng([13000 + seed, i])
                out, habits = _run(r2, names, sev, cap[i], resp, motivation, s, e)
                worst = max(names, key=lambda c: sev[c])
                rows[s].append({"problems": len(names), "worst": worst, "out": out, "habits": habits})
    return {"rows": rows, "engagement": e}


def summarise(res: dict) -> dict:
    table = {}
    for s, rows in res["rows"].items():
        t = {}
        for group, sel in (("all", lambda r: True), ("1", lambda r: r["problems"] == 1),
                           ("2", lambda r: r["problems"] == 2), ("3+", lambda r: r["problems"] >= 3)):
            rr = [r for r in rows if sel(r)]
            if not rr:
                continue
            g = {}
            for lab in CHECKPOINTS:
                worst = np.array([r["out"][lab][0][r["worst"]] for r in rr])
                allg = np.array([np.mean(list(r["out"][lab][0].values())) for r in rr])
                eng = np.array([r["out"][lab][1] for r in rr])
                mins = np.array([r["out"][lab][2] for r in rr if r["out"][lab][1]])
                g[lab] = {"gain_worst": float(worst.mean()), "gain_all": float(allg.mean()),
                          "engaged": float(eng.mean()), "minutes_week": float(mins.mean()) if len(mins) else 0.0}
            g["people"] = len(rr)
            g["habits_1y"] = float(np.mean([r["habits"] for r in rr]))
            t[group] = g
        table[s] = t
    return table


def first_steps(n: int = 4000, seed: int = 5) -> dict:
    """Which first step the ladder proposes, by the person's mix of problems (the top suggestion)."""
    rng = np.random.default_rng(seed)
    z, thr = cs._population(rng, n)
    present = z > thr
    from collections import Counter
    by = {"1": Counter(), "2": Counter(), "3+": Counter()}
    for i in range(n):
        names = [c for c in cs.CONCERNS if present[i, cs.IDX[c]]]
        if not names:
            continue
        sev = {c: float(np.clip(z[i, cs.IDX[c]] - thr[cs.IDX[c]] + 0.5, 0.1, 3)) for c in names}
        top = L.Ladder(sev).candidates()[0]
        key = "1" if len(names) == 1 else ("2" if len(names) == 2 else "3+")
        by[key][top[1]] += 1
    return {k: {t: c / sum(v.values()) for t, c in v.most_common()} for k, v in by.items()}


def sensitivity(n: int = 1000, seeds: int = 1) -> list[dict]:
    """Vary what the comparison rests on: base dropout, how much is lost after stopping, and how much of a track's
    effect its small rungs carry (the largest unknown: 25/35/40 by default, down to 10/20/70)."""
    out = []
    keep = L.RUNG_SHARE
    try:
        for share in ((0.25, 0.35, 0.40), (0.15, 0.25, 0.60), (0.10, 0.20, 0.70)):
            L.RUNG_SHARE = share
            for h in (0.03, 0.044, 0.06):
                for decay in (0.25, 0.6):
                    e = Engagement(hazard_50=h, decay_after_drop=decay)
                    t = summarise(simulate(n, seeds, e, ["programmes", "one_at_a_time", "ladder"]))
                    row = {"rung_share": list(share), "hazard_50": h, "decay_after_drop": decay}
                    for s in t:
                        for grp in ("1", "3+"):
                            for lab, short in (("90 days", "90d"), ("120 days", "120d"), ("1 year", "1y")):
                                row[f"{s}_{grp}_{short}"] = t[s][grp][lab]["gain_worst"]
                    out.append(row)
    finally:
        L.RUNG_SHARE = keep
    return out
