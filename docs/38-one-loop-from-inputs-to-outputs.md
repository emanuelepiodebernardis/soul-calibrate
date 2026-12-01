# 38. One loop from inputs to outputs

By docs/37 the engine had every part it needs: the reading (docs/22, 29, 31), the body (docs/35), the touch
(docs/26, 27), light offers and open paths (docs/33, 37), small steps (docs/34) and asking (docs/36). Round 17 of
the knowledge graph and a review of the code from the first input to the last output showed what was missing: **the
parts never met outside the simulations.** The reading half (`schema`, `baseline`, `model`, `engine`,
`lens_session`, `support`) and the care half (`care`, `care_ladder`, `paths`, `ingestion`, `body_states`) did not
import each other; the body axes had their own idea of "usual"; nothing checked what came in.

Counting which engine modules import which (simulations and commands left out), the code was four separate pieces:
the reading with everything around it; `care`, `care_ladder` and `paths`; `ingestion` alone; and `detail` alone
(the coarse-to-fine helper, docs/25). The body module touched the reading only through the list of state names.
After this document, everything except `detail` is one piece, joined by `companion`.

This document fixes the order of a day in one place, `engine/soulcal/companion.py`, and checks every input once,
at the door (`schema.clean_reading`). `python -m soulcal day --out demo_out` writes `DAY.md`: a synthetic person
over three weeks, with the last day traced from inputs to outputs.

## 1. What comes in

| Input | What it is | Goes to |
| --- | --- | --- |
| words | text probabilities over the four states, from any text model | the reading |
| voice | speech probabilities; optionally prosody features of the voice note | the reading, the signature |
| face | facial-expression probabilities (the weakest evidence, docs/00) | the reading |
| body | heart rate, HRV, skin temperature, motion; asleep or awake | the reading, the body axes, the touch |
| answers | a state, a tapped figure, or "not me" with the right state | the reading, the body map |
| Calm now | the person presses it | the touch, the evening's suggestions |
| paths | what the person chose to work on; optional reflections | open paths, small steps |
| risk | a sign of risk, from the words model or from the person | people first, nothing else |

All are optional except who and when.

## 2. Checked once, at the door

`clean_reading` returns a copy the engine can trust and a list of what was fixed. Nothing is invented: a fix only
removes or rescales.

* Probabilities that do not sum to one are renormalised; negative or non-numeric values become 0; unknown state
  names are ignored; a channel with nothing usable is dropped.
* Body values that are not finite or are outside plausible ranges (heart rate 25–230, HRV 1–300 ms, wrist
  temperature 20–42 °C, motion ≥ 0) become **missing**, never clipped into range: a sensor fault is not a calm
  person.
* An unknown self-report is dropped. A reading without a user or a time is refused.
* `read_csv_checked` reads a whole file without stopping at a bad row: each problem comes back with its line
  number; rows with no user or no valid time are skipped. Mixing local times and time zones is flagged.

An empty reading (no channel, no body value) is not passed to the engine at all: it would spend a reading index
and move the baseline with nothing.

## 3. The order of a moment

```
input ─► clean_reading ─► risk? ── yes ─► a person and a service; nothing else
                               │
                               no
                               ▼
        body axes against the engine's own baseline (none until a normal exists)
                               ▼
        the reading: speak / ask / quiet, in the person's lens, with what it rests on
                               ▼
        the wrist: pulse, offer, invite a voice note, or nothing, always with a reason
                               ▼
        light offers that fit the moment (none when the app is quiet)
                               ▼
        "looks like the moments you picked X", only once earned
```

* **One normal for the whole app.** The body axes now use the engine's personal baseline (`PersonalBaseline`)
  as their norms, instead of a second notion of "usual". Until a normal exists, the app says nothing about the
  body: there is nothing honest to say.
* **Answers teach both maps.** An answer teaches the reading and the body's state map; the map never learns from
  an answer given right after its own hint ("looks like when you picked tense"), which would teach it its own guess.
* **Silence means silence.** A quiet moment offers nothing, unless the person is awake at night.
* **Risk is sticky.** Once a sign of risk is seen, every moment, path and evening routes to people until a person
  clears it (`clear_risk`), never by itself.

## 4. The order of an evening

1. The ladder's steps the bracelet cannot see become doubts; the chooser decides whether the one evening card is
   worth the person's seconds today.
2. The last two weeks of spoken readings, nights awake and Calm now presses point to paths, **offered** by their
   names ("Ride the waves"), never added, and never one the person already chose.
3. Signposting from docs/37, if a reflection is high.

## 5. What the code review changed

| Where | Before | Now | Why |
| --- | --- | --- | --- |
| `schema` | inputs trusted as given; one bad CSV row stopped the file | `clean_reading`, `check_reading`, `read_csv_checked` | every input checked once, faults reported with line numbers |
| `ingestion.choose` | stopped when the best ask did not fit the seconds left | skips it and tries shorter asks; `MIN_GAIN_BITS` named | a long ask could block a short one that fits |
| `paths` | severity computed twice; `assert` for input | `severity_of` once, clamped; `ValueError` with the allowed values | `assert` disappears with `python -O`; out-of-range scores no longer leak |
| `care.Intake`, `presentation.Settings` | `assert` | `ValueError` naming what is allowed | same |
| `body_states` + `engine` | two separate notions of "usual" | the body uses the engine's baseline | one normal for the whole app |
| the parts | joined only in simulations | `Companion` | one place where the order of a day is written and tested |

Results of earlier documents do not change: the asking simulation (docs/36) gives the same numbers with the new
chooser, and the 71 existing tests pass unchanged; 16 new tests cover the checks and the loop.

## 6. Still open

* Risk detection itself is an input: the words model (or the person) must raise it. The loop guarantees what
  happens next, not the detection.
* The body axes are described and mirrored, but not yet fused into the reading as a separate channel: the engine
  already reads heart rate and HRV, and adding the axes would count the same evidence twice. Fusing them properly
  needs the cohort data of E59–E62.
* `Companion` keeps state in memory; saving and restoring it (as `SoulEngine.save` does for the engine) is the next
  step before an app can use it across days.
