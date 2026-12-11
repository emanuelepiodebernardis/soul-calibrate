"""Command line.

    python -m soulcal demo --out demo_out            synthetic people, today's reading vs SOUL-Calibrate
    python -m soulcal run --readings my.csv --out o  your own readings (CSV format in soulcal/schema.py)
    python -m soulcal bench --readings my.csv        SOUL-Bench ladder B0-B6 against the self_report column
    python -m soulcal archetypes --out demo_out      future phase: archetypes from a synthetic cohort
    python -m soulcal support --out demo_out         when and how the bracelet should pulse (synthetic)
    python -m soulcal channels --out demo_out        voice, words, face and body; stronger speech front ends (synthetic)
    python -m soulcal haptics --out demo_out         how the pulse is tuned to each person (synthetic)
    python -m soulcal anchors --out demo_out         personal voice-and-body signatures from a fixed sentence (synthetic)
    python -m soulcal understanding --out demo_out   the understanding layer, people drawn from open ESM data
    python -m soulcal lenses --out demo_out          one reading in four lenses; goals, sharing and the weekly overview
    python -m soulcal care --out demo_out            two layers of care: the care graph, a plan, the 12-week simulation
    python -m soulcal ladder --out demo_out          small steps first: one person's first year, and the year simulated
    python -m soulcal body --out demo_out            what the body can say: states, load, cortisol anchors, pictures
    python -m soulcal asking --out demo_out          one tap, many answers: four weeks asked three ways
    python -m soulcal feedback --out demo_out        selective feedback: is the promised coverage kept? (E72)
                          [--birth-date 1990-05-17]  only for the optional reflection layer
"""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path

import numpy as np

from . import patterns
from .bench import bench_table, soul_bench
from .engine import EngineConfig
from .run import run_stream, write_decisions
from .schema import Profile, read_csv, write_csv
from .synthetic import generate


def _fmt(values) -> str:
    v = np.array(values, dtype=float)
    v = v[~np.isnan(v)]
    return f"{v.mean():.2f} ± {v.std():.2f}" if len(v) else "–"


def demo(out: Path, people: int, weeks: int) -> None:
    out.mkdir(parents=True, exist_ok=True)
    variants = {
        "Today: generic reading (population norms, no questions)": (EngineConfig(personal=False, max_questions_per_day=0), False),
        "Personal baseline only (no questions)": (EngineConfig(max_questions_per_day=0), False),
        "SOUL-Calibrate: baseline + questions + corrections + memory": (EngineConfig(), True),
    }
    table: dict[str, list] = {}
    extra = {"inc_asks": 0, "inc_masking": 0, "masking": 0, "trust": []}
    first = None
    for name, (cfg, learn) in variants.items():
        rows = []
        for sd in range(people):
            readings, truth, masking = generate(days=7 * weeks, seed=sd)
            res = run_stream(readings, truth, Profile(readings[0].user_id), cfg, learn=learn, seed=sd, masking=masking)
            rows.append(res.weekly)
            if learn:
                inc = [d for d in res.decisions if d["reason"].startswith("your words")]
                extra["inc_asks"] += len(inc)
                extra["inc_masking"] += sum(d["masking"] for d in inc)
                extra["masking"] += sum(masking)
                extra["trust"].append(res.trust)
                if sd == 0:
                    first = (readings, truth, res)
        table[name] = rows

    lines = ["# soulcal demo: today's reading vs SOUL-Calibrate", "",
             f"{people} synthetic people, {weeks} weeks, 3 evening readings a day, every channel Nightlet reads "
             "(face, voice, words, heart rate, HRV, skin temperature, movement), with channels missing at "
             "realistic rates. Each person has a weekly routine, a serious-looking face, a flat voice, masks "
             "tension in words half of the time, and a resting heart rate far from the population average. "
             "At most one question a day. Synthetic data: the numbers show how the code behaves, not real users.", ""]
    for metric, label in (("accuracy", "Accuracy (4 states, chance 0.25)"), ("speak_share", "Share of readings where Nightlet speaks"),
                          ("accuracy_when_speaking", "Accuracy when Nightlet speaks"), ("questions", "Questions per week")):
        lines += [f"## {label}", "", "| Setting | " + " | ".join(f"Week {w + 1}" for w in range(weeks)) + " |",
                  "| --- | " + " | ".join("---" for _ in range(weeks)) + " |"]
        for name, rows in table.items():
            cells = [_fmt([r[w][metric] for r in rows if len(r) > w]) for w in range(weeks)]
            lines.append(f"| {name} | " + " | ".join(cells) + " |")
        lines.append("")
    prec = extra["inc_masking"] / max(extra["inc_asks"], 1)
    base_rate = extra["masking"] / (people * weeks * 21)
    trust = {c: np.mean([t[c] for t in extra["trust"]]) for c in extra["trust"][0]}
    lines += ["## Words vs expression",
              "",
              f"Questions triggered by an unusual disagreement between words and face, voice and body: {extra['inc_asks']}. "
              f"{prec:.0%} of them came at moments when the person was really masking tension "
              f"(masking happens at {base_rate:.0%} of readings).", "",
              "## What the head learned to trust (mean weight per channel; start: face 0.50, voice 0.60, words 0.80)", "",
              "| Face | Voice | Words |", "| --- | --- | --- |",
              f"| {trust['face']:.2f} | {trust['voice']:.2f} | {trust['text']:.2f} |", ""]
    ladder: dict[str, list] = {}
    for sd in range(people):
        readings, truth, _ = generate(days=7 * weeks, seed=sd)
        for name, m in soul_bench(readings, truth, seed=sd).items():
            ladder.setdefault(name, []).append(m)
    mean = {name: {k: float(np.nanmean([m[k] for m in ms])) for k in ms[0]} for name, ms in ladder.items()}
    lines += ["## SOUL-Bench ladder (mean over people)", "",
              "Every rung reads the same readings and is scored before it learns from them. "
              "Generic = population norms, no personal correction.", "", bench_table(mean), ""]
    (out / "DEMO.md").write_text("\n".join(lines), encoding="utf-8")

    readings, truth, res = first
    write_csv(readings, out / "example_readings.csv")
    write_decisions(res, out / "example_decisions.csv")
    res.engine.save(out / "example_engine_state.json")
    # Pattern graph as in a consented diary study (every reading labelled), see docs/22
    links = patterns.find_patterns(readings, truth)
    patterns.write(links, readings[0].user_id, out)
    print((out / "DEMO.md").read_text(encoding="utf-8"))
    print((out / "PATTERNS.md").read_text(encoding="utf-8"))


def run(readings_path: Path, out: Path, birth: date | None) -> None:
    out.mkdir(parents=True, exist_ok=True)
    readings = read_csv(readings_path)
    users = sorted({r.user_id for r in readings})
    summary = {}
    for u in users:
        rs = [r for r in readings if r.user_id == u]
        labels = [r.self_report for r in rs]
        res = run_stream(rs, labels, Profile(u, birth), EngineConfig(), learn=True)
        write_decisions(res, out / f"{u}_decisions.csv")
        res.engine.save(out / f"{u}_engine_state.json")
        links = patterns.find_patterns(rs, labels, birth)
        patterns.write(links, u, out / u)
        summary[u] = {"readings": len(rs), "weekly": res.weekly, "channel_trust": res.trust}
    (out / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print(json.dumps(summary, indent=1))


def bench(readings_path: Path, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    readings = read_csv(readings_path)
    text = ["# SOUL-Bench on your readings", "", "Ground truth: the self_report column. Scored before learning.", ""]
    for u in sorted({r.user_id for r in readings}):
        rs = [r for r in readings if r.user_id == u]
        text += [f"## {u}", "", bench_table(soul_bench(rs, [r.self_report for r in rs], u)), ""]
    (out / "BENCH.md").write_text("\n".join(text), encoding="utf-8")
    print("\n".join(text))


def archetypes_demo(out: Path, seeds: int) -> None:
    from .archetypes import synthetic_check
    out.mkdir(parents=True, exist_ok=True)
    res = synthetic_check(seeds=seeds)
    weeks = len(next(iter(res.values()))["generic"])
    head = " | ".join(f"Week {w + 1}" for w in range(weeks))
    text = ["# Archetypes (future phase, synthetic people only)", "",
            f"A cohort of 24 consenting synthetic people (three types, 8 each) answers questions for 6 weeks; their "
            f"first 4 days of readings give a label-free signature, grouped into 3 archetypes. New people are matched "
            f"after 4 days and start from their archetype's fusion head. Control: one fusion head pooled over the whole "
            f"cohort. All starts keep asking up to 1 question a day. Accuracy per week, {seeds} seeds, 8 new people per type and seed.", "",
            f"| New person | Start | {head} | Matched to an archetype |",
            "| --- | --- | " + " | ".join("---" for _ in range(weeks)) + " | --- |"]
    for name, r in res.items():
        text.append(f"| {name} | generic | " + " | ".join(f"{v:.3f}" for v in r["generic"]) + " | |")
        text.append(f"| {name} | cohort, pooled | " + " | ".join(f"{v:.3f}" for v in r["pooled"]) + " | |")
        text.append(f"| {name} | archetype | " + " | ".join(f"{v:.3f}" for v in r["archetype"]) + f" | {r['matched']:.0%} |")
    (out / "ARCHETYPES.md").write_text("\n".join(text) + "\n", encoding="utf-8")
    (out / "archetypes.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("\n".join(text))


def support_demo(out: Path, seeds: int) -> None:
    from .support_sim import support_check
    out.mkdir(parents=True, exist_ok=True)
    res = support_check(seeds=seeds)
    text = ["# When to pulse (synthetic people; the effect of a pulse is an assumption)", "",
            f"20 synthetic people per seed, {seeds} seeds, 6 weeks, 3 evening readings a day. A pulse helps only when "
            "the person is tense: the pattern that suits them adds about 1.0 to recovery, the other about 0.2. Each "
            "false pulse makes the person turn pulses off with probability 5%. Same gates for every policy: bracelet "
            "worn, not moving, at most 3 a day, 90 minutes apart; 20% of eligible moments held out to measure the effect.",
            "", "| When to pulse | Pulses per week | Pulses at tense moments | Pulses at excitement | "
            "Tense moments helped (pulse or accepted offer) | Extra recovery per tense moment | People who turned pulses off |",
            "| --- | --- | --- | --- | --- | --- | --- |"]
    for r in res.values():
        text.append(f"| {r['label']} | {r['pulses_per_week']:.2f} | {r['precision']:.0%} | {r['false_on_excitement']:.0%} | "
                    f"{r['tense_moments_helped']:.0%} | {r['extra_recovery_per_tense_moment']:.2f} | {r['turned_pulses_off']:.0%} |")
    lr = res["learned"]
    text += ["", f"Pattern learned per person after 6 weeks: the one that suits them in {lr['right_pattern']:.0%} of people "
             f"(50% by chance); error of the measured effect against the true one {lr['effect_error']:.2f} (true effect about 1.0)."]
    (out / "SUPPORT.md").write_text("\n".join(text) + "\n", encoding="utf-8")
    (out / "support.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("\n".join(text))


def channels_demo(out: Path, seeds: int) -> None:
    from .channels_sim import app_use_check, checkin_check, frontend_check, sources_check
    out.mkdir(parents=True, exist_ok=True)
    a, b, c = sources_check(seeds=seeds), app_use_check(seeds=seeds), checkin_check(seeds=seeds)
    d = frontend_check(seeds=seeds)
    f = lambda v: "–" if v != v else f"{v:.2f}"  # noqa: E731
    t = ["# Voice, words, face and body (synthetic people)", "",
         f"Engine demo people, {seeds} seeds x 20 people, up to 1 question a day, 6 weeks; scored on weeks 5-6, before learning.", "",
         "## A. One set of sources at a time, present at every moment", "",
         "| Sources | Accuracy | Speaks | Right when it speaks |", "| --- | --- | --- | --- |"]
    for k, v in a.items():
        t.append(f"| {k} | {f(v['accuracy'])} | {v['speak_share']:.0%} | {f(v['speak_accuracy'])} |")
    t += ["", "## B. The bracelet is always on; the app is used in a share of moments", "",
          "| Moments with the app | Accuracy, all | With the app | Body-only moments | Tense moments reached (pulse or offer) | Pulses at tense moments |",
          "| --- | --- | --- | --- | --- | --- |"]
    for k, v in b.items():
        t.append(f"| {float(k):.0%} | {f(v['accuracy_all'])} | {f(v['accuracy_app'])} | {f(v['accuracy_body_only'])} | "
                 f"{v['tense_reached']:.0%} | {v['pulse_precision']:.0%} |")
    t += ["", "## C. The body triggers, the voice decides (app used in 25% of moments)", "",
          "At a body-only moment, body aroused and tension possible: a 5-second voice note is invited (at most 1 a day; "
          "half of the invitations answered).", "",
          "| Policy | Accuracy, body-only moments | Tense moments reached | Pulses at tense moments | Invitations per week |",
          "| --- | --- | --- | --- | --- |"]
    for k, v in c.items():
        t.append(f"| {k} | {f(v['accuracy_body_only_moments'])} | {v['tense_reached']:.0%} | {v['pulse_precision']:.0%} | "
                 f"{v['invitations_per_week']:.1f} |")
    t += ["", "## D. Stronger speech front ends (open speech-recognition and speech-emotion models)", "",
          "How clearly voice and words show the state is multiplied; each person's habits (flat voice, serious face, "
          "saying 'fine' when tense) stay the same.", "",
          "| Front end | Generic reading | With personal calibration | Gain |", "| --- | --- | --- | --- |"]
    for k, v in d.items():
        t.append(f"| {k} | {f(v['generic'])} | {f(v['calibrated'])} | {v['calibrated'] - v['generic']:+.2f} |")
    (out / "CHANNELS.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    (out / "channels.json").write_text(json.dumps({"sources": a, "app_use": b, "checkin": c, "frontend": d}, indent=1),
                                       encoding="utf-8")
    print("\n".join(t))


def haptics_demo(out: Path, seeds: int) -> None:
    from .haptics_sim import haptics_check
    out.mkdir(parents=True, exist_ok=True)
    r = haptics_check(seeds=seeds)
    t = ["# Tuning the pulse to each person (synthetic; the effects are assumptions from the literature)", "",
         f"{seeds} seeds x 200 people, 24 tense moments each. Effect = calming effect of one pulse (1.0 = full).", "",
         "| Rhythm | Mean effect | Effect, last 8 moments | Heartbeat pulses faster than the heart |", "| --- | --- | --- | --- |"]
    for v in r.values():
        t.append(f"| {v['label']} | {v['effect']:.2f} | {v['effect_last8']:.2f} | {v['faster_than_heart']:.1%} |")
    (out / "HAPTICS.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    (out / "haptics.json").write_text(json.dumps(r, indent=1), encoding="utf-8")
    print("\n".join(t))


def understanding_demo(out: Path, seeds: int) -> None:
    from .understanding_sim import load_profiles, understanding_check
    out.mkdir(parents=True, exist_ok=True)
    prof = load_profiles()
    na = np.array([p["na_mean"] for p in prof])
    dif = np.array([p["neg_diff"] for p in prof])
    rank = lambda v: np.argsort(np.argsort(v))
    rho = float(np.corrcoef(rank(na), rank(dif))[0, 1])
    r = understanding_check(seeds=seeds)
    r["real_data"] = {"people": len(prof), "spearman_negative_affect_vs_differentiation": rho}
    t = ["# Understanding layer (docs/30)", "",
         f"People drawn from open experience-sampling data: {len(prof)} people from five studies. In the real data, "
         f"people with more negative affect tell their negative emotions apart less well (Spearman rho = {rho:.2f}). "
         f"'Needs the layer' = top quarter of negative affect or bottom quarter of differentiation: "
         f"{r['need_share']:.0%} of people. Effects of the layer are assumptions from published studies; "
         f"{seeds} seeds, 8 weeks, reading scored on weeks 7-8.", ""]
    for rn, res in r["rounds"].items():
        t += [f"## {rn}", "", "| Condition | Group | Reading right | Tense/low confusion | Negative affect | Prompts a week | Layer on, week 8 | Pointed to a person |",
              "| --- | --- | --- | --- | --- | --- | --- | --- |"]
        for c, v in res.items():
            for g, lab in (("need", "needs it"), ("well", "doing well")):
                x = v[g]
                t.append(f"| {c} | {lab} | {x['reading_right']:.2f} | {x['confusion_start']:.2f} -> {x['confusion_end']:.2f} | "
                         f"{x['negative_affect_change']:+.1%} | {x['prompts_per_week']:.1f} | {x['layer_on_at_week_8']:.0%} | {x['bridge_offered']:.0%} |")
        t.append("")
    from .understanding_sim import answers_check
    ans = answers_check(seeds=seeds)
    r["answers"] = ans
    t += ["## A person who does not know what they feel", "",
          f"The {ans['hard_share']:.0%} of people with the lowest differentiation in the real data, against the others. "
          "Instead of asking for the name of the feeling: ask what it is like (pleasant or unpleasant, a lot of energy or "
          "little, with 'not sure' allowed), show their own body signals first, and weigh each answer by how much this "
          "person's answers can be trusted.", ""]
    for rn, res in ans["rounds"].items():
        t += [f"### {rn}", "", "| How the system asks and learns | Answers right (hard / others) | 'Not sure' | Reading right, weeks 7-8 (hard / others) |",
              "| --- | --- | --- | --- |"]
        for c, v in res.items():
            h, o = v["hard"], v["others"]
            t.append(f"| {c} | {h['answers_right']:.2f} / {o['answers_right']:.2f} | {h['not_sure']:.0%} / {o['not_sure']:.0%} | "
                     f"{h['reading_right']:.2f} / {o['reading_right']:.2f} |")
        t.append("")
    (out / "UNDERSTANDING.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    (out / "understanding.json").write_text(json.dumps(r, indent=1), encoding="utf-8")
    print("\n".join(t))


def anchors_demo(out: Path, seeds: int) -> None:
    from .anchors_sim import anchors_check
    out.mkdir(parents=True, exist_ok=True)
    r = anchors_check(seeds=seeds)
    t = ["# Personal voice-and-body signatures from a fixed sentence (synthetic people)", "",
         f"{seeds} seeds x 40 people; 6 prosodic features and 3 body signals; enrollment 7 days x 3 neutral readings; "
         "tagged readings in days 8-21 when the person is in that state; scored on free voice notes in days 22-42 "
         "(4 states, chance 25%).", "", "| Reference | Accuracy on free voice notes |", "| --- | --- |"]
    t += [f"| {k} | {v:.2f} |" for k, v in r.items()]
    from .anchors import seconds_per_week
    from .anchors_sim import modes_check
    md = modes_check(seeds=seeds)
    t += ["", "## Voluntary modes: how fast each learns the person", "",
          "Week 1 enrollment, then the evening anchor and the optional tagged sentences of each mode. Accuracy on "
          "free voice notes, by week.", "",
          "| Mode | Enrollment / day (week 1) | Anchors / week | Tagged sentences / week | Week 2 | Week 3 | Week 4 | Week 5 | Week 6 |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for k, v in md.items():
        t.append(f"| {k} | {v['enroll_pd']} | {v['anchors_pw']} | {v['tagged_pw']} | " + " | ".join(f"{x:.2f}" for x in v["weekly"]) + " |")
    t += ["", "Estimated time a week (anchor 5 s, tagged sentence 10 s, question 3 s): " +
          ", ".join(f"{m} {seconds_per_week(m) / 60:.1f} min" for m in ("light", "standard", "fast")) + "."]
    from .anchors_sim import engine_check
    en = engine_check()
    t += ["", "## The signature inside the engine", "",
          "The full SoulEngine on two free voice notes a day: a generic speech model reads the voice channel, the "
          "bracelet the body; one question a day, answered truthfully. With the signature, the person's voice-and-body "
          "signature reads the voice channel instead (softened to the scale of the other channels) and the body is not "
          "counted twice: voice and body become one reading of the person's state. Scored on days 22-42, 4 seeds x 25 people not used to choose the settings.", "",
          "| Engine | Most likely state right | Speaks | Right when it speaks |", "| --- | --- | --- | --- |"]
    t += [f"| {k} | {v['accuracy']:.2f} | {v['spoken_share']:.0%} | {v['spoken_correct']:.0%} |" for k, v in en.items()]
    (out / "ANCHORS.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    (out / "anchors.json").write_text(json.dumps({"ladder": r, "modes": md, "engine": en}, indent=1), encoding="utf-8")
    print("\n".join(t))


def lenses_demo(out: Path, seeds: int) -> None:
    """One reading in four lenses, the goals' configuration, a real person's week, and how sharing changes things."""
    import json as _json
    from .presentation import (GOALS, LENS_NAMES, SHARING, Settings, configure, present, question, reappraisal,
                               week_overview)
    from .understanding import FINER
    from .understanding_sim import _ar, load_profiles, settings_check
    out.mkdir(parents=True, exist_ok=True)
    t = ["# One reading, four lenses (docs/31)", "",
         "The engine reads the same state from the same signals. The person chooses how it is said (lens), what they "
         "want (goal) and how much they share. Every answer, in any lens, maps to the same choice underneath.", "",
         "## The same reading", "", "Reading: tense, confidence 72%, heart rate 12 bpm above the person's usual.", ""]
    body = [("heart rate", 12.0)]
    _, plan_perf = configure(Settings(goal="perform"))
    t += ["| Lens | The reading | Pleasant? | Energy? | Pushing or holding back? | Before an exam (goal: challenges) |",
          "| --- | --- | --- | --- | --- | --- |"]
    for lens, name in LENS_NAMES.items():
        q = [question(k, lens) for k in ("valence", "energy", "direction")]
        t.append(f"| {name} | {present('tense', 0.72, lens, body=body, sign='Scorpio')} | " +
                 " | ".join(f"{x['text']} ({' / '.join(x['options'])})" for x in q) +
                 f" | {reappraisal('tense', True, 'the exam', lens, plan_perf)} |")
    t += ["", "## What the goal switches on", "",
          "| Goal | Questions a day (sharing: daily) | Easy questions first | Understanding layer | 'Pushing or holding back?' | Tension before a challenge as fuel | The week shows first |",
          "| --- | --- | --- | --- | --- | --- | --- |"]
    yn = lambda b: "yes" if b else "no"
    for g, gname in GOALS.items():
        cfg, pl = configure(Settings(goal=g, sharing="daily"))
        t.append(f"| {gname} | {cfg.max_questions_per_day:g} | {yn(pl.scaffold)} | {pl.layer} | {yn(pl.direction)} | "
                 f"{yn(pl.reappraise)} | {', '.join(pl.weekly_first)} |")
    t += ["", "Questions a day by sharing level, whatever the goal: " + ", ".join(f"{k} {v[0]:g}" for k, v in SHARING.items()) +
          ". The bridge to people when hard days last is always on.", ""]
    # a week of a real person (75th percentile of negative affect in the open data), four readings a day;
    # before the exam and the presentation negative affect and energy rise (challenges)
    prof = sorted(load_profiles(), key=lambda p: p["na_mean"])
    p = prof[int(len(prof) * 0.75)]
    rng = np.random.default_rng(7)
    na = _ar(rng, 28, p["na_mean"], p["na_sd"], p["na_ar1"])
    pa = _ar(rng, 28, p["pa_mean"], 0.15, 0.3)
    sit = {2: "exam", 9: "training", 14: "call with a friend", 18: "presentation", 23: "family dinner"}
    entries = []
    challenge = {2, 18}
    for i in range(28):
        x = na[i] + (0.25 if i in challenge else 0.0)
        if i in challenge:
            s = "tense" if x > 0.25 else "energized"
        else:
            s = ("tense" if rng.random() < 0.55 else "low") if x > 0.25 else ("energized" if pa[i] > 0.55 else "calm")
        e = {"day": f"day {i // 4 + 1}", "state": s, "word": str(rng.choice(FINER[s])), "confirmed": rng.random() < 0.6}
        if i in sit:
            e["situation"] = sit[i]
            if s in ("tense", "energized"):
                e["direction"] = "pushing" if rng.random() < 0.5 else "holding back"
        entries.append(e)
    weeks = {}
    t += ["## A week, four ways", "",
          f"Four readings a day for seven days, from one real person in the open data (at the 75th percentile of negative affect), "
          "with five situations. Goal: keep an eye on how I am.", ""]
    _, pl_track = configure(Settings(goal="track"))
    for lens, name in LENS_NAMES.items():
        w = week_overview(entries, pl_track, lens)
        weeks[lens] = w
        t.append(f"- **{name}:** {w['title']}")
    w = weeks["feeling"]
    sc_ = w["scores"]
    t += ["", f"Scores, with no good or bad: {sc_['pleasant']}% of readings pleasant, {sc_['energy']}% with high energy, "
          f"{sc_['range']} different feelings named, back to a pleasant state after {sc_['recovery']} readings on average, "
          f"{sc_['challenges']} challenges, {sc_['push']}% of them met with energy that pushed, emodiversity "
          f"{sc_['emodiversity']} (0 = one feeling all week, 1 = an even mix).", "",
          "What the week held: " + "; ".join(f"{d}: {s} at the {x}" + (f" ({dr})" if dr else "") for d, s, x, dr in w["held"]) + ".",
          "", f"_{w['note']}_", ""]
    # the symbolic lenses as their audience already reads them (traditions.py)
    from datetime import date as _date, datetime as _dt
    from .traditions import CARDS, chart, data_element, mirror, population_elements, week_spread
    t += ["## Cards and stars, as people already read them", "",
          "The cards lens uses the Waite-Smith tarot (1909): the card is chosen by the reading and the finer word the "
          "person confirmed, with its common modern reading and a reflective question. The week becomes a three-card "
          "spread drawn from the data.", "",
          "| Feeling confirmed | Card | Suit (element) | Common reading | Question |", "| --- | --- | --- | --- | --- |"]
    from .traditions import WORD_CARD
    for wd, cn in WORD_CARD.items():
        suit, up, _rev, q = CARDS[cn]
        t.append(f"| {wd} | {cn} | {suit} | {up} | {q} |")
    t += ["", "The week above as a spread: " + "; ".join(f"**{c['position']}**: {c['card']} ({c['meaning']})"
                                                       for c in week_spread(entries)) + ".", ""]
    pe = population_elements(load_profiles())
    ch = chart(_date(1999, 11, 5), _dt(1999, 11, 5, 14, 0))
    mine = data_element(p["na_sd"], p["na_ar1"], p["pa_mean"], p["neg_diff"], pe["norms"])
    mi = mirror(ch, mine)
    t += ["The zodiac lens speaks in elements (fire, earth, air, water) and modalities (cardinal, fixed, mutable), "
          "starting from the moon sign, the emotional one. Because people who know their sign describe themselves "
          "more like it (self-attribution), the sign is always shown next to the person's **data element**, read "
          "from how their own feelings move, and they are asked which feels more like them.", "",
          f"Data elements across {pe['people']} real people: " +
          ", ".join(f"{k} {v:.0%}" for k, v in pe["element"].items()) + "; modalities: " +
          ", ".join(f"{k} {v:.0%}" for k, v in pe["modality"].items()) + ". The mirror tells people apart.", "",
          f"Example (the person of the week above, a chart for 5 November 1999 at 14:00): {mi['text']} "
          f"*{mi['question']}* ({' / '.join(mi['options'])})", ""]
    from .understanding_sim import lens_pull_check
    lp = lens_pull_check(seeds=seeds)
    t += ["## When a lens pulls the answers", "",
          "People who know their sign describe themselves more like it. If a share of answers is pulled to the state "
          "the symbol suggests, does weighing answers by how far they can be trusted (per lens) protect the reading? "
          f"{lp['people']} real profiles, conservative effects, one question a day.", "",
          "| Answers pulled by the lens | " + " | ".join(f"{p:.0%}" for p in lp["pulls"]) + " |",
          "| --- | " + " | ".join("---" for _ in lp["pulls"]) + " |"]
    for arm, res in lp["arms"].items():
        t.append(f"| Reading right, {arm} | " + " | ".join(f"{x['reading_right']:.3f}" for x in res) + " |")
    for arm, res in lp["arms"].items():
        t.append(f"| Answers right, {arm} | " + " | ".join(f"{x['answers_right']:.2f}" for x in res) + " |")
    t.append("")
    sc = settings_check(seeds=seeds)
    t += [f"## How much you share, and what you want ({sc['people']} real profiles, {sc['round'].lower()})", "",
          "| Goal | Sharing | Questions a week | Reading right, weeks 7-8 (hard / others) | Answers right (hard) | Tense/low confusion at week 8 (hard / others) |",
          "| --- | --- | --- | --- | --- | --- |"]
    for g, res in sc["goals"].items():
        for sname, v in res.items():
            h, o = v["hard"], v["others"]
            ans = f"{h['answers_right']:.2f}" if h["questions_per_week"] > 0 else "-"
            t.append(f"| {g} | {sname} | {h['questions_per_week']:.1f} | {h['reading_right']:.2f} / {o['reading_right']:.2f} | "
                     f"{ans} | {h['confusion_end']:.2f} / {o['confusion_end']:.2f} |")
    t.append("")
    (out / "LENSES.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    (out / "lenses.json").write_text(_json.dumps({"weeks": weeks, "settings": sc, "elements": pe,
                                                  "spread": week_spread(entries), "mirror": mi,
                                                  "lens_pull": lp},
                                                 indent=1, default=str), encoding="utf-8")
    print(f"written {out / 'LENSES.md'}")


def body_demo(out: Path, people: int) -> None:
    """What the body can say (docs/35): states from the readings, the body load against cortisol, the mirror."""
    import json as _json

    from . import body_states_sim as S
    out.mkdir(parents=True, exist_ok=True)
    main_t = S.summarise(S.simulate(people, 0))
    hints = S.hints_check(max(people // 2, 40))
    answers = S.answers_check(max(people // 3, 40))
    sens = S.sensitivity(max(people // 4, 30))
    (out / "body.json").write_text(_json.dumps({"summary": main_t, "hints": hints, "answers_per_day": answers,
                                                "sensitivity": sens}, indent=1), encoding="utf-8")
    t = ["# What the body can say (docs/35)", "", "Generated by `python -m soulcal body`. Synthetic people built from "
         "published findings; not evidence about real people.", "",
         "## Reading the four states from the body (held-out moments)", "",
         "| Map | Days of answers | Four states | Activation (high or low) | Pleasant or not | Tension (AUC) |",
         "| --- | --- | --- | --- | --- | --- |"]
    for k in ("population", "personal", "both"):
        for d in S.CHECKPOINTS:
            r = main_t[f"{k}|{d}|all"]
            t.append(f"| {k} | {d} | {r['acc']:.2f} | {r['act']:.2f} | {r['val']:.2f} | {r['auc']:.2f} |")
    t += ["", "## Body load and cortisol (correlation with true log cortisol)", ""]
    t += [f"* {k}: {v:.2f}" for k, v in main_t["cortisol"].items()]
    t += ["", "## People who find it hard to say how they feel", ""]
    t += [f"* {k}: answers right {v['answers_right']:.2f}, map after 28 days {v['map_acc_28d']:.2f}" for k, v in hints.items()]
    t += ["", "## Answers a day (both maps, four states)", ""]
    t += [f"* {k} a day: " + ", ".join(f"day {d} {v:.2f}" for d, v in row.items()) for k, row in answers.items()]
    (out / "BODY.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    print(f"wrote {out / 'BODY.md'} and {out / 'body.json'}")


def asking_demo(out: Path, people: int) -> None:
    """One tap, many answers (docs/36): four weeks of questions asked three ways."""
    import json as _json

    from . import ingestion_sim as S
    out.mkdir(parents=True, exist_ok=True)
    res = S.simulate(people, 0)
    info = S.information_per_second(res)
    sens = S.sensitivity(max(people // 5, 200))
    (out / "asking.json").write_text(_json.dumps({"summary": res, "information": info, "sensitivity": sens},
                                                 indent=1), encoding="utf-8")
    keys = ("seconds_week", "taps_week", "labels_week", "labels_right", "step_unseen_right", "contact_right",
            "sleep_right", "check_items", "check_right", "check_right_near_cutoff")
    t = ["# One tap, many answers (docs/36)", "", "Generated by `python -m soulcal asking`. Synthetic people; "
         "not evidence about real people.", "", "| | " + " | ".join(keys) + " |", "|---" * (len(keys) + 1) + "|"]
    for how, r in res.items():
        t.append(f"| {how} | " + " | ".join(f"{r[k]:.2f}" for k in keys) + " |")
    t += ["", "| | known a week | per second | per tap |", "| --- | --- | --- | --- |"]
    t += [f"| {h} | {v['known_week']:.1f} | {v['per_second']:.2f} | {v['per_tap']:.2f} |" for h, v in info.items()]
    (out / "ASKING.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    print(f"wrote {out / 'ASKING.md'} and {out / 'asking.json'}")


def day_demo(out: Path, days: int) -> None:
    """One loop from inputs to outputs (docs/38): a synthetic person through the Companion, one day traced."""
    import json as _json
    from collections import Counter

    from .companion import Companion
    from .schema import Profile as _P
    from .synthetic import generate as _gen
    out.mkdir(parents=True, exist_ok=True)
    rs, truth, _ = _gen(days=days, seed=5)
    c = Companion(_P("demo"))
    c.choose_paths(["sleep", "worry"])
    step = c.ladder.offer(1)
    c.accept_step(*step, 1)
    acts, touches, fixed, rows = Counter(), Counter(), 0, []
    last = rs[-1].timestamp.date()
    for r, t in zip(rs, truth):
        m = c.observe(r, resting_hr=65)
        acts[m.action] += 1
        touches[m.touch.action] += 1
        fixed += bool(m.fixed)
        if m.action == "ask":
            c.answer(m.index, t)
        if r.timestamp.date() == last:
            came = [k for k in ("text", "voice", "face") if getattr(r, k)] + (["body"] if r.heart_rate else [])
            rows.append({"time": r.timestamp.strftime("%H:%M"), "in": ", ".join(came) or "-", "action": m.action,
                         "text": m.text or "", "body": m.body or "", "touch": f"{m.touch.action}: {m.touch.reason}",
                         "offers": m.offers})
    ev = c.end_of_day(last.isoformat())
    (out / "day.json").write_text(_json.dumps({"actions": acts, "touch": touches, "fixed_inputs": fixed,
                                               "last_day": rows, "evening": ev.__dict__}, indent=1, default=str),
                                  encoding="utf-8")
    t = ["# One loop from inputs to outputs (docs/38)", "", "Generated by `python -m soulcal day`. A synthetic person "
         f"over {days} days who chose Sleep more deeply and Quiet a busy mind; not evidence about real people.", "",
         f"Readings: {sum(acts.values())}; " + ", ".join(f"{k} {v}" for k, v in acts.most_common()) +
         ". Wrist: " + ", ".join(f"{k} {v}" for k, v in touches.most_common()) + f". Inputs fixed at the door: {fixed}.",
         "", f"## The last day, {last.isoformat()}", "", "| Time | In | Out | Said | Body | Wrist | Offers |",
         "| --- | --- | --- | --- | --- | --- | --- |"]
    for x in rows:
        t.append(f"| {x['time']} | {x['in']} | {x['action']} | {x['text']} | {x['body']} | {x['touch']} | "
                 f"{'; '.join(x['offers'])} |")
    t += ["", "## The evening", "", f"* card: {'; '.join(ev.card) or 'nothing to ask: the bracelet saw it'}",
          f"* paths the readings point to (offered, never assigned): {', '.join(ev.suggestions) or '-'}",
          f"* signpost: {' '.join(ev.signpost) or '-'}", f"* the step being tried: {c.ladder.steps[0].text}"]
    (out / "DAY.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    print(f"wrote {out / 'DAY.md'} and {out / 'day.json'}")


def open_demo(out: Path, people: int) -> None:
    """Clinically inspired, open to everyone (docs/37): open paths vs a gated check, and three example plans."""
    import json as _json

    from . import paths, paths_sim as S
    out.mkdir(parents=True, exist_ok=True)
    t_ = S.summarise(S.simulate(people, 0))
    ex = {"chosen: stress": paths.open_plan(["stress"]),
          "chosen: sleep, mood, worry; PHQ-9 14": paths.open_plan(["sleep", "low_mood", "worry"], {"PHQ-9": 14}),
          "chosen: waves; risk": paths.open_plan(["panic"], risk=True)}
    (out / "open.json").write_text(_json.dumps({"summary": t_, "examples": {k: v.__dict__ for k, v in ex.items()}},
                                               indent=1), encoding="utf-8")
    t = ["# Clinically inspired, open to everyone (docs/37)", "", "Generated by `python -m soulcal open`. Synthetic "
         "people; not evidence about real people.", "",
         "| Way in | People with a problem reached | Gain on what weighs most, all with a problem (90 d / 1 y) | "
         "Gain if reached (1 y) | People on a path | Chose without the problem | Their gain (1 y) |",
         "| --- | --- | --- | --- | --- | --- | --- |"]
    for w, v in t_.items():
        t.append(f"| {w} | {v['reached_share']:.0%} | {v['gain_problem_all_90 days']:.2f} / "
                 f"{v['gain_problem_all_1 year']:.2f} | {v['gain_problem_reached_1 year']:.2f} | "
                 f"{v['people_on_a_path']} | {v['curious_people']} | {v.get('gain_curious_1 year', 0):.2f} |")
    t += ["", "## Example plans", ""]
    for k, v in ex.items():
        t += [f"**{k}**", "", f"* paths: {', '.join(paths.TOPICS[c]['title'] for c in v.paths) or '-'}",
              f"* first steps to choose from: {'; '.join(v.first_steps) or '-'}",
              f"* signpost: {' '.join(v.signpost) or '-'}", ""]
    t += ["## Professional only (never run by the app)", ""] + [f"* {k}" for k in paths.PROFESSIONAL_ONLY]
    (out / "OPEN.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    print(f"wrote {out / 'OPEN.md'} and {out / 'open.json'}")


def feedback_demo(out: Path, people: int) -> None:
    """Selective feedback (docs/41, E72): the real coverage of four threshold rules, in nine settings."""
    from . import feedback_sim as S
    out.mkdir(parents=True, exist_ok=True)
    cells = S.simulate(people)
    summary = S.summarise(cells)
    (out / "feedback.json").write_text(json.dumps({"people": people, "cells": cells, "summary": summary}, indent=1),
                                       encoding="utf-8")
    t = ["# Selective feedback: is the promised coverage kept? (docs/41, E72)", "",
         f"Generated by `python -m soulcal feedback`. {people} synthetic people per setting, {S.DAYS} days, three readings "
         f"a day; measured over the last {S.WINDOW} days. Not evidence about real people.", "",
         "Each cell: coverage (target 0.900) · share of readings spoken · right when speaking.", "", S.table(cells), "",
         "## Each rule over all nine settings", "",
         "| Rule | Coverage, lowest to highest | Worst shortfall | Worst excess | Speaks (thresholds right) | "
         "Right when speaking (thresholds right) |", "| --- | --- | --- | --- | --- | --- |"]
    for rule, m in summary.items():
        t.append(f"| {rule} | {m['coverage_min']:.3f} to {m['coverage_max']:.3f} | {m['worst_under']:.3f} | "
                 f"{m['worst_over']:.3f} | {m['speaks_when_calibrated']:.0%} | {m['right_when_speaking_when_calibrated']:.3f} |")
    (out / "FEEDBACK.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    print(f"wrote {out / 'FEEDBACK.md'} and {out / 'feedback.json'}")


def ladder_demo(out: Path, seeds: int) -> None:
    """Small steps first (docs/34): first steps by mix of problems, one person's year, and the year simulated."""
    import json as _json

    import numpy as np

    from . import care_ladder as L, care_ladder_sim as S
    out.mkdir(parents=True, exist_ok=True)
    main_t = S.summarise(S.simulate(2500, seeds))
    firsts = S.first_steps()
    sens = S.sensitivity()
    examples = {}
    for name, sev in (("one problem: low mood", {"low_mood": 1.0}),
                      ("three problems: sleep, low mood, worry", {"sleep": 1.2, "low_mood": 1.0, "worry": 0.8})):
        lad, log, rng = L.Ladder(sev, allow_gate=True), [], np.random.default_rng(3)
        for w in range(1, 53):
            o = lad.offer(w)
            if o:
                lad.accept(*o, w)
                log.append(f"week {w}: {L.TRACKS[o[0]]['rungs'][o[1]][0]}")
            p = 0.7 * (1 - 0.5 * min(1, lad.current_load() / 150))
            lad.record_week({s.track: int(rng.binomial(7, p)) for s in lad.steps})
        examples[name] = {"first_choices": L.Ladder(sev).first_choices(), "steps": log,
                          "habits": [s.text for s in lad.habits]}
    (out / "ladder.json").write_text(_json.dumps({"summary": main_t, "first_steps": firsts, "sensitivity": sens,
                                                  "examples": examples}, indent=1), encoding="utf-8")
    t = ["# Small steps first (docs/34)", "",
         "Generated by `python -m soulcal ladder`. A model built from published effects and stated assumptions about "
         "engagement, not evidence that the app works.", "",
         "## Gain on the worst problem (SD), and share still engaged", "",
         "| Strategy | Problems | 60 days | 90 days | 120 days | 1 year |", "| --- | --- | --- | --- | --- | --- |"]
    for s, v in main_t.items():
        for g in ("1", "2", "3+"):
            r = v[g]
            t.append(f"| {s} | {g} | " + " | ".join(f"{r[k]['gain_worst']:.2f} ({r[k]['engaged']:.0%})"
                                                     for k in S.CHECKPOINTS) + " |")
    t += ["", "## First step proposed, by number of problems", ""]
    for g, v in firsts.items():
        t.append(f"* {g}: " + ", ".join(f"{k} {x:.0%}" for k, x in v.items()))
    t += ["", "## Two people, one year", ""]
    for name, ex in examples.items():
        t.append(f"**{name}.** First choices: {'; '.join(ex['first_choices'])}.")
        t += [f"* {x}" for x in ex["steps"]] + [f"* kept as habits: {len(ex['habits'])}", ""]
    (out / "LADDER.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    print(f"wrote {out / 'LADDER.md'} and {out / 'ladder.json'}")


def care_demo(out: Path, seeds: int) -> None:
    """Two layers of care (docs/33): the care graph, one plan explained, and the simulation against simpler designs."""
    import json as _json

    from . import care, care_sim

    out.mkdir(parents=True, exist_ok=True)
    g = care.graph()
    (out / "care_graph.json").write_text(_json.dumps(g, indent=1), encoding="utf-8")
    example = care.Intake(["sleep", "low_mood", "social_anxiety"], {"ISI": 18, "PHQ-9": 13, "Mini-SPIN": 8},
                          suggested=["worry"])
    pl = care.plan(example)
    cal = care_sim.calibration_check()
    main_t = care_sim.summarise(care_sim.simulate(3000, seeds))
    abl = care_sim.ablation(3000, seeds)
    seq = care_sim.sequence_check()
    sens = care_sim.sensitivity()
    names = {"control": "Nothing", "layer1": "Layer 1 only (light offers)", "generic": "One generic programme",
             "all_at_once": "Every flagged programme at once", "planner": "Graph planner (max 2 at once)",
             "planner_reading": "Graph planner + problems the reading suggests"}
    t = ["# Two layers of care (docs/33)", "",
         "Generated by `python -m soulcal care`. A model built from published effect sizes, not evidence that the "
         "design works: see docs/33 for what each number rests on.", "",
         "## The care graph", "",
         f"{sum(1 for n in g['nodes'] if n['type'] == 'concern')} concerns, "
         f"{sum(1 for n in g['nodes'] if n['type'] == 'process')} processes, "
         f"{sum(1 for n in g['nodes'] if n['type'] == 'technique')} techniques, "
         f"{sum(1 for n in g['nodes'] if n['type'] == 'programme')} programmes, "
         f"{sum(1 for n in g['nodes'] if n['type'] == 'measure')} checks; {len(g['links'])} links "
         "(`care_graph.json`).", "",
         "| Concern | Check | Programme | Shares most with |", "| --- | --- | --- | --- |"]
    for c, v in care.CONCERNS.items():
        best = max((o for o in care.CONCERNS if o != c), key=lambda o: care.overlap(c, o))
        t.append(f"| {v['flag']} | {v['measure']} | {care.PROGRAMMES[v['programme']]['name']} | "
                 f"{best} ({care.overlap(c, best):.2f}) |")
    t += ["", "## One plan, explained", "",
          "Flags: poor sleep (ISI 18), low mood (PHQ-9 13), social anxiety (Mini-SPIN 8); the reading also "
          "suggests worry.", "",
          f"* active now: {', '.join(pl.active)}; then: {', '.join(pl.queue) or '-'}",
          f"* tracks: {pl.clusters}; core for everyone: {', '.join(pl.core)}",
          f"* to ask the person about: {', '.join(pl.to_offer) or '-'}"]
    t += [f"* {w}" for w in pl.why]
    t += ["", "## Calibration (must match the literature before anything else is read)", "",
          "| Target | Literature | Model |", "| --- | --- | --- |",
          f"| Digital CBT-I on insomnia (insomnia + depressive symptoms) | 0.76 | {cal['sleep_on_sleep']:.2f} |",
          f"| ... on depressive symptoms | 0.48 | {cal['sleep_on_low_mood']:.2f} |",
          f"| App for depression, people with symptoms | 0.52 | {cal['app_with_symptoms']:.2f} |",
          f"| ... unselected people | 0.21 | {cal['app_unselected']:.2f} |", "",
          "## Twelve weeks, six designs (conservative assumptions)", "",
          f"People who flag something and have at least one problem: {main_t['planner']['people_layer2']} "
          f"({seeds} seeds of 3000). Gains are in standard deviations of each problem, against doing nothing.", "",
          "| Design | Gain, worst problem | Gain, all problems | Reliable change, worst | All below cut-off | "
          "Minutes a week | Drop out | Person review |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for s, v in main_t.items():
        t.append(f"| {names[s]} | {v['gain_worst']:.2f} | {v['gain_problems']:.2f} | {v['reliable_worst']:.0%} | "
                 f"{v['all_below_cut']:.0%} | {v['minutes_week']:.0f} | {v['dropout']:.0%} | {v['person_review']:.0%} |")
    t += ["", f"People with no problem at all gain {main_t['planner']['gain_no_problem']:.2f}: programmes are not for them.",
          f"People with a problem who flag nothing gain {main_t['layer1']['gain_layer1_people']:.2f} from Layer 1, "
          f"{main_t['planner_reading']['gain_layer1_people']:.2f} when the reading suggests what it sees and they accept.", "",
          "### By number of problems", "", "| Design | 1 problem | 2 | 3 or more | minutes (3+) | drop out (3+) |",
          "| --- | --- | --- | --- | --- | --- |"]
    for s in ("generic", "all_at_once", "planner", "planner_reading"):
        b = main_t[s]["by_problems"]
        t.append(f"| {names[s]} | {b['1']['gain_worst']:.2f} | {b['2']['gain_worst']:.2f} | {b['3+']['gain_worst']:.2f} | "
                 f"{b['3+']['minutes_week']:.0f} | {b['3+']['dropout']:.0%} |")
    t += ["", "## What part of the planner matters", "",
          "| Variant | Gain, worst | Gain, all | Minutes | Drop out | 3+: gain all | 3+: minutes | 3+: drop out |",
          "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for s, v in abl.items():
        tp = v["three_plus"]
        t.append(f"| {s} | {v['gain_worst']:.2f} | {v['gain_problems']:.2f} | {v['minutes_week']:.0f} | {v['dropout']:.0%} | "
                 f"{tp['gain_problems']:.2f} | {tp['minutes_week']:.0f} | {tp['dropout']:.0%} |")
    t += ["", "## Poor sleep and low mood: what first? (one programme at a time, 12 weeks)", "",
          f"{seq['people']} people with both.", "", "| Order | Sleep | Low mood | Worry |", "| --- | --- | --- | --- |"]
    for k in ("sleep first", "mood first"):
        t.append(f"| {k} | {seq[k]['sleep']:.2f} | {seq[k]['low_mood']:.2f} | {seq[k]['worry']:.2f} |")
    t += ["", "## Sensitivity: burden, how well people flag, engagement (gain on the worst problem)", "",
          "| Burden | Flag sensitivity | App vs trial | Generic | All at once | Planner | Planner + reading | "
          "Drop out all / planner |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in sens:
        t.append(f"| {r['burden']} | {r['flag_sensitivity']} | {r['app_vs_trial']} | {r['generic_worst']:.2f} | "
                 f"{r['all_at_once_worst']:.2f} | {r['planner_worst']:.2f} | {r['planner_reading_worst']:.2f} | "
                 f"{r['all_at_once_dropout']:.0%} / {r['planner_dropout']:.0%} |")
    (out / "CARE.md").write_text("\n".join(t) + "\n", encoding="utf-8")
    (out / "care.json").write_text(_json.dumps({"calibration": cal, "summary": main_t, "ablation": abl,
                                                "sequence": seq, "sensitivity": sens,
                                                "plan": {"active": pl.active, "queue": pl.queue,
                                                         "clusters": pl.clusters, "why": pl.why}},
                                               indent=1, default=str), encoding="utf-8")
    print(f"written {out / 'CARE.md'}")


def main() -> None:
    ap = argparse.ArgumentParser(prog="soulcal")
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("demo")
    d.add_argument("--out", default="demo_out")
    d.add_argument("--people", type=int, default=20)
    d.add_argument("--weeks", type=int, default=6)
    r = sub.add_parser("run")
    r.add_argument("--readings", required=True)
    r.add_argument("--out", default="soulcal_out")
    r.add_argument("--birth-date", default=None)
    b = sub.add_parser("bench")
    b.add_argument("--readings", required=True)
    b.add_argument("--out", default="soulcal_bench")
    c = sub.add_parser("archetypes")
    c.add_argument("--out", default="demo_out")
    c.add_argument("--seeds", type=int, default=10)
    su = sub.add_parser("support")
    su.add_argument("--out", default="demo_out")
    su.add_argument("--seeds", type=int, default=5)
    ch = sub.add_parser("channels")
    ch.add_argument("--out", default="demo_out")
    ch.add_argument("--seeds", type=int, default=5)
    hp = sub.add_parser("haptics")
    hp.add_argument("--out", default="demo_out")
    hp.add_argument("--seeds", type=int, default=5)
    an = sub.add_parser("anchors")
    an.add_argument("--out", default="demo_out")
    an.add_argument("--seeds", type=int, default=5)
    un = sub.add_parser("understanding")
    un.add_argument("--out", default="demo_out")
    un.add_argument("--seeds", type=int, default=3)
    le = sub.add_parser("lenses")
    le.add_argument("--out", default="demo_out")
    le.add_argument("--seeds", type=int, default=3)
    ca = sub.add_parser("care")
    ca.add_argument("--out", default="demo_out")
    ca.add_argument("--seeds", type=int, default=3)
    ld = sub.add_parser("ladder")
    ld.add_argument("--out", default="demo_out")
    ld.add_argument("--seeds", type=int, default=2)
    bd = sub.add_parser("body")
    bd.add_argument("--out", default="demo_out")
    bd.add_argument("--people", type=int, default=160)
    ak = sub.add_parser("asking")
    ak.add_argument("--out", default="demo_out")
    ak.add_argument("--people", type=int, default=2000)
    fb = sub.add_parser("feedback")
    fb.add_argument("--out", default="demo_out")
    fb.add_argument("--people", type=int, default=30)
    op = sub.add_parser("open")
    op.add_argument("--out", default="demo_out")
    op.add_argument("--people", type=int, default=2500)
    dy = sub.add_parser("day")
    dy.add_argument("--out", default="demo_out")
    dy.add_argument("--days", type=int, default=21)
    a = ap.parse_args()
    if a.cmd == "body":
        body_demo(Path(a.out), a.people)
    elif a.cmd == "feedback":
        feedback_demo(Path(a.out), a.people)
    elif a.cmd == "day":
        day_demo(Path(a.out), a.days)
    elif a.cmd == "open":
        open_demo(Path(a.out), a.people)
    elif a.cmd == "asking":
        asking_demo(Path(a.out), a.people)
    elif a.cmd == "ladder":
        ladder_demo(Path(a.out), a.seeds)
    elif a.cmd == "care":
        care_demo(Path(a.out), a.seeds)
    elif a.cmd == "demo":
        demo(Path(a.out), a.people, a.weeks)
    elif a.cmd == "lenses":
        lenses_demo(Path(a.out), a.seeds)
    elif a.cmd == "understanding":
        understanding_demo(Path(a.out), a.seeds)
    elif a.cmd == "anchors":
        anchors_demo(Path(a.out), a.seeds)
    elif a.cmd == "channels":
        channels_demo(Path(a.out), a.seeds)
    elif a.cmd == "haptics":
        haptics_demo(Path(a.out), a.seeds)
    elif a.cmd == "support":
        support_demo(Path(a.out), a.seeds)
    elif a.cmd == "archetypes":
        archetypes_demo(Path(a.out), a.seeds)
    elif a.cmd == "bench":
        bench(Path(a.readings), Path(a.out))
    else:
        run(Path(a.readings), Path(a.out), date.fromisoformat(a.birth_date) if a.birth_date else None)


if __name__ == "__main__":
    main()
