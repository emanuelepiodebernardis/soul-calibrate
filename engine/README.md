# soulcal — the SOUL-Calibrate engine

Author: Emanuele De Bernardis · MIT License · numpy only

The decision and personalization layer that sits on top of any face, voice and text emotion model and the
bracelet's signals: personal baseline, fusion with missing channels, speak / ask / quiet with conformal sets
and a question budget, situation memory, one-tap corrections, words-vs-expression disagreement, and a
personal pattern graph with statistical guardrails (including the astrology reflection layer).

```bash
pip install -e .                       # or just run from this folder
python -m pytest tests -q              # 32 tests
python -m soulcal bench --readings my_readings.csv
python -m soulcal demo --out examples/demo_out
python -m soulcal run --readings my_readings.csv --out results [--birth-date 1990-05-17]
python -m soulcal archetypes --out examples/demo_out    # future phase: archetypes, synthetic cohort
python -m soulcal support --out examples/demo_out       # when and how the bracelet pulses
python -m soulcal channels --out examples/demo_out      # voice, words, face and body
python -m soulcal haptics --out examples/demo_out       # tuning the pulse to the person
python -m soulcal anchors --out examples/demo_out       # voice-and-body signatures, alone and inside the engine
python -m soulcal understanding --out examples/demo_out # the understanding layer, people from open ESM data
python -m soulcal lenses --out examples/demo_out        # one reading in four lenses, goals, sharing, weekly overview
python -m soulcal care --out examples/demo_out          # two layers of care: care graph, a plan, 12-week simulation
python -m soulcal ladder --out examples/demo_out        # small steps first: first steps, two people's year, one year simulated
python -m soulcal body --out examples/demo_out          # what the body can say: states, load vs cortisol, the mirror
python -m soulcal asking --out examples/demo_out        # one tap, many answers: four weeks asked three ways
python -m soulcal feedback --out examples/demo_out      # selective feedback: is the promised coverage kept? (E72)
```

Two layers of care (docs/33): `care.layer1_offers(state, ...)` for everyone; `care.plan(care.Intake(flags, scores))`
for people who go deeper, `care.suggest_from_readings(states, nights, calm_now)` for problems to ask about, and
`care.review(...)` every two weeks; `care.graph()` exports the care graph.

Small steps first (docs/34): `care_ladder.Ladder(severity)` proposes `first_choices()`; each week `offer(week)`,
`accept(track, rung, week)` and `record_week(days_done)`; steps that became habits are in `Ladder.habits`;
`days_seen(step, week_signals)` confirms what the bracelet sees and `questions_this_week(ladder)` asks the rest.

What the body can say (docs/35): `body_states.axes(window, norms)` gives activation and recovery, `BodyLoad` the slow
load, `StateMap` the four states (population first, then the person's own), `PICTURES` the picture answers;
`CortisolAnchor` is for research with saliva samples, and `NOT_ESTIMATED` lists what is never shown (oxytocin,
cortisol values). One tap, many answers (docs/36): `ingestion.choose(asks, doubts)` picks what settles most per
second; `field_cell(row, col)` reads a tap on the mood field; `AdaptiveCheck` asks check items until the decision
is clear.

Voice-and-body signatures (docs/29): `engine.enroll(x)`, `engine.anchor(x)`, `engine.tag("tense", x)`, then
`Reading(..., voice_features=x)`; the signature becomes the engine's voice channel.

- Input format: `soulcal/schema.py` (CSV columns or `Reading` objects).
- Python API and design: [docs/22-engine.md](../docs/22-engine.md).
- Demo outputs: `examples/demo_out/` (`DEMO.md`, `PATTERNS.md`, `patterns_map.html`, example readings,
  decisions and the engine's on-device state).
