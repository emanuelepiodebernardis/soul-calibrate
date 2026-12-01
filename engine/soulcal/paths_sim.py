"""Open to everyone vs gated by a check: who is reached, and what it costs (docs/37).

The same population as care_sim, followed for a year with the small-steps engine (care_ladder_sim). Two ways in:

* **gated** (the clinical way, docs/33): a person flags a problem, a short check confirms it (85% sensitivity and
  specificity), and only confirmed problems get a path; the rest stay with the everyday layer;
* **open** (docs/37): anyone may choose a path. People with a problem choose it as often as they would flag it
  (75%); people without one choose a topic that interests them now and then (8% per topic). No check, no cut-off;
  the professional-only steps are never offered.

Measured at 90 days and one year: the gain on what weighs most for people who have a problem (and how many of them
are reached), and for people who chose a path without having the problem, whether time is wasted or something is
gained. People below a threshold have little room to improve (the floor effect of care_sim), so their gain is
small by construction; what matters is that it is not negative and costs little.
"""

from __future__ import annotations

import numpy as np

from . import care_ladder as L, care_ladder_sim as S, care_sim as cs

CHOOSE_WITHOUT = 0.08


def simulate(n: int = 2500, seed: int = 0) -> dict:
    a = cs.Assumptions()
    e = S.Engagement()
    gap = cs.calibrate_floor(np.random.default_rng(99))
    rng = np.random.default_rng(15000 + seed)
    z, thr = cs._population(rng, n)
    cap = cs._capacity(z, thr, gap)
    present = z > thr
    rows = {"gated": [], "open": []}
    for i in range(n):
        pr = np.random.default_rng([16000 + seed, i])
        flags = np.where(present[i], pr.random(len(cs.CONCERNS)) < a.flag_sensitivity, False)
        confirmed = flags & (pr.random(len(cs.CONCERNS)) < 0.85)
        curious = (~present[i]) & (pr.random(len(cs.CONCERNS)) < CHOOSE_WITHOUT)
        chosen = flags | curious
        resp = pr.lognormal(-0.125, 0.5)
        motivation = float(pr.beta(6, 3))
        has_problem = bool(present[i].any())
        for way, sel in (("gated", confirmed), ("open", chosen)):
            names = [c for c in cs.CONCERNS if sel[cs.IDX[c]]]
            if not names:
                rows[way].append({"problem": has_problem, "reached": False, "out": None})
                continue
            sev = {c: float(np.clip(z[i, cs.IDX[c]] - thr[cs.IDX[c]] + 0.5, 0.1, 3)) for c in names}
            out, _ = S._run(np.random.default_rng([17000 + seed, i]), names, sev, cap[i], resp, motivation, "ladder", e)
            worst_real = [c for c in names if present[i, cs.IDX[c]]]
            rows[way].append({"problem": has_problem, "reached": bool(worst_real), "out": out, "names": names,
                              "worst": max(worst_real, key=lambda c: z[i, cs.IDX[c]] - thr[cs.IDX[c]]) if worst_real else None,
                              "curious_only": not worst_real})
    return rows


def summarise(rows: dict) -> dict:
    t = {}
    for way, rr in rows.items():
        with_p = [r for r in rr if r["problem"]]
        reached = [r for r in with_p if r["reached"]]
        curious = [r for r in rr if r["out"] is not None and r.get("curious_only")]
        d = {"people_with_a_problem": len(with_p), "reached_share": len(reached) / max(len(with_p), 1),
             "people_on_a_path": sum(r["out"] is not None for r in rr)}
        for lab in ("90 days", "1 year"):
            # gain on the worst real problem, counting people not reached as 0 (population view)
            g = [r["out"][lab][0][r["worst"]] if r["reached"] else 0.0 for r in with_p]
            d[f"gain_problem_all_{lab}"] = float(np.mean(g))
            d[f"gain_problem_reached_{lab}"] = float(np.mean([r["out"][lab][0][r["worst"]] for r in reached])) if reached else 0.0
            if curious:
                d[f"gain_curious_{lab}"] = float(np.mean([np.mean(list(r["out"][lab][0].values())) for r in curious]))
                d[f"minutes_curious_{lab}"] = float(np.mean([r["out"][lab][2] for r in curious]))
        d["curious_people"] = len(curious)
        t[way] = d
    return t
