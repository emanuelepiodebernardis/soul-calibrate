"""Selective feedback: does the personal threshold shift keep the promised coverage? (docs/41, E72)

The engine shifts its conformal thresholds per person with adaptive conformal inference: a miss widens the sets, a
hit narrows them. That rule assumes every reading is checked. Here it is not:

* a **question** is answered whatever the truth was, but questions are only asked when two or three states are
  plausible;
* a **spoken reading** is only checked when it was wrong and the person bothers to say so. A right one is silent.

So misses are over-counted among spoken readings, and how much depends on how often the person corrects. This
simulation measures the real coverage (how often the person's state is in the set, known here because the people
are synthetic) for four rules, with population thresholds that are right (0.80), too narrow (0.60) or too wide
(0.93) for these people, and for people who correct 10%, 30% or 60% of wrong spoken readings:

* **current**: the engine's default, a fixed step on every answer and correction;
* **no shift**: the population thresholds, never moved;
* **decaying step**: the step shrinks as 1/sqrt(answers) (`EngineConfig.aci_decay`);
* **silent as a weak hit + decaying step**: an uncorrected spoken reading also counts as 0.3 of a hit
  (`EngineConfig.aci_silent_weight`).

People differ in how their face and voice are biased, how often they mask, their resting heart and how clearly each
channel shows their state. Synthetic people: this shows how the rules behave, not how real users are.
"""

from __future__ import annotations

import itertools
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from .engine import ASK, SPEAK, EngineConfig, SoulEngine
from .schema import STATES, Profile
from .synthetic import Person, generate

RULES = {
    "current": {},
    "no shift": {"aci_step": 0.0},
    "decaying step": {"aci_decay": True},
    "silent as a weak hit + decaying step": {"aci_decay": True, "aci_silent_weight": 0.3},
}
THRESHOLDS = (0.60, 0.80, 0.93)
CORRECTION_RATES = (0.1, 0.3, 0.6)
DAYS, WINDOW = 84, 28


def random_person(rng: np.random.Generator) -> Person:
    return Person(face_bias=tuple(rng.normal(0, 0.6, 4)), voice_bias=tuple(rng.normal(0, 0.4, 4)),
                  mask_prob=float(rng.uniform(0, 0.6)), hr_rest=float(rng.normal(68, 9)),
                  hrv_rest=float(rng.normal(50, 15)), stability=float(rng.uniform(0.7, 0.9)),
                  face_strength=float(rng.uniform(0.3, 1.0)), voice_strength=float(rng.uniform(0.4, 1.1)),
                  text_strength=float(rng.uniform(0.6, 1.3)))


def one_person(seed: int, cfg: EngineConfig, correct_p: float, slip: float = 0.05, days: int = DAYS) -> list[tuple]:
    """One person's stream. Per reading: (action, truth in the set, set size, right)."""
    rng = np.random.default_rng(1000 + seed)
    readings, truth, _ = generate(days=days, seed=seed, person=random_person(rng))
    eng = SoulEngine(Profile("u"), cfg)
    rows = []
    for r, y in zip(readings, truth):
        d = eng.observe(r)
        rows.append((d.action, y in d.plausible, len(d.plausible), max(d.proba, key=d.proba.get) == y))
        if d.action == ASK:
            if y in d.options and rng.random() < slip:
                y = str(rng.choice([o for o in d.options if o != y]))   # a slip: the wrong option tapped
            eng.answer(d.reading_index, y)
        elif d.action == SPEAK and d.state != y and rng.random() < correct_p:
            eng.correct(d.reading_index, y)
    return rows


def _cell(job: tuple) -> dict:
    rule, thr, correct_p, people = job
    cfg = EngineConfig(thresholds=[thr] * len(STATES), **RULES[rule])
    streams = [one_person(s, cfg, correct_p) for s in range(people)]
    out = {"rule": rule, "threshold": thr, "correction_rate": correct_p}
    for name, sl in (("first", slice(0, WINDOW * 3)), ("last", slice((DAYS - WINDOW) * 3, DAYS * 3))):
        rows = [x for st in streams for x in st[sl]]
        spoken = [x for x in rows if x[0] == SPEAK]
        out[name] = {"coverage": float(np.mean([x[1] for x in rows])), "set_size": float(np.mean([x[2] for x in rows])),
                     "speaks": len(spoken) / len(rows), "asks": float(np.mean([x[0] == ASK for x in rows])),
                     "right_when_speaking": float(np.mean([x[3] for x in spoken])) if spoken else float("nan"),
                     "accuracy": float(np.mean([x[3] for x in rows]))}
    return out


def simulate(people: int = 30, workers: int | None = None) -> list[dict]:
    jobs = [(r, t, c, people) for r, t, c in itertools.product(RULES, THRESHOLDS, CORRECTION_RATES)]
    if workers == 1:
        return [_cell(j) for j in jobs]
    with ProcessPoolExecutor(max_workers=workers) as ex:
        return list(ex.map(_cell, jobs))


def summarise(cells: list[dict], alpha: float = 0.10) -> dict:
    """Per rule: the range of last-month coverage over every setting, and the worst miss of the target either way."""
    out = {}
    for rule in RULES:
        cov = [c["last"]["coverage"] for c in cells if c["rule"] == rule]
        ok = [c for c in cells if c["rule"] == rule and c["threshold"] == 0.80]
        out[rule] = {"coverage_min": min(cov), "coverage_max": max(cov),
                     "worst_under": max(0.0, (1 - alpha) - min(cov)), "worst_over": max(0.0, max(cov) - (1 - alpha)),
                     "speaks_when_calibrated": float(np.mean([c["last"]["speaks"] for c in ok])),
                     "right_when_speaking_when_calibrated": float(np.mean([c["last"]["right_when_speaking"] for c in ok]))}
    return out


def table(cells: list[dict]) -> str:
    lines = ["| Population thresholds | Rule | " + " | ".join(f"corrects {int(c * 100)}%" for c in CORRECTION_RATES) + " |",
             "| --- | --- | " + " | ".join("---" for _ in CORRECTION_RATES) + " |"]
    label = {0.60: "too narrow (0.60)", 0.80: "right (0.80)", 0.93: "too wide (0.93)"}
    for thr in THRESHOLDS:
        for rule in RULES:
            row = []
            for cp in CORRECTION_RATES:
                m = next(c for c in cells if (c["rule"], c["threshold"], c["correction_rate"]) == (rule, thr, cp))["last"]
                row.append(f"{m['coverage']:.3f} · {m['speaks']:.0%} · {m['right_when_speaking']:.3f}")
            lines.append(f"| {label[thr]} | {rule} | " + " | ".join(row) + " |")
    return "\n".join(lines)
