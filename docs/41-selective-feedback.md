# 41. Selective feedback: is the promised coverage kept?

Author: Emanuele De Bernardis · Module: Decision · Extends: [[20-recurring-situations]], [[22-engine]] · Code:
`engine/soulcal/feedback_sim.py`, `engine/soulcal/engine.py` · Experiment: E72

The engine promises that the person's state is among the plausible ones about 90% of the time, and it keeps that
promise per person by moving its thresholds: a miss widens the sets, a hit narrows them (adaptive conformal
inference, Gibbs & Candès 2021). That rule assumes every reading is checked afterwards. In this product it is not.

## 1. What the engine actually sees

| Reading | Is it checked? | What the rule sees |
| --- | --- | --- |
| A question (two or three plausible states) | yes, whatever the truth was | almost always a hit: the options are the set |
| A spoken reading that was wrong | only if the person taps "not quite" | a miss |
| A spoken reading that was right | never: nothing is tapped | nothing |
| Quiet | never | nothing |

Among spoken readings only misses are seen. So the rule counts more misses than there are, and how many more depends
on how often the person corrects. Published methods for partial feedback exist (semi-bandit feedback: Ge, Bastani &
Bastani 2024; bandit feedback: Wang & Qiao 2024), but they assume a feedback rule that is known. Here it is the
person's habit, and it is not known.

## 2. What was measured

`python -m soulcal feedback`: 30 synthetic people per setting, 84 days, three readings a day. The people differ in
how their face and voice are biased, how often they mask, their resting heart and how clearly each channel shows
their state. Real coverage is known because the people are synthetic. Measured over the last 28 days.

- **Population thresholds:** right for these people (0.80), too narrow (0.60), too wide (0.93).
- **The person corrects** 10%, 30% or 60% of wrong spoken readings.
- **Four rules:** the current one (fixed step); no shift at all; a step that shrinks as 1/√answers
  (`aci_decay`); the shrinking step plus counting an uncorrected spoken reading as 0.3 of a hit
  (`aci_silent_weight`).

## 3. Results

Each rule over all nine settings (full table: `engine/examples/demo_out/FEEDBACK.md`):

| Rule | Coverage, lowest to highest (target 0.900) | Worst shortfall | Worst excess | Speaks, thresholds right | Right when speaking, thresholds right |
| --- | --- | --- | --- | --- | --- |
| Current: fixed step | 0.888 to 0.946 | 0.012 | 0.046 | 58% | 0.911 |
| No shift | 0.750 to 0.968 | 0.150 | 0.068 | 66% | 0.898 |
| Decaying step | 0.829 to 0.953 | 0.071 | 0.053 | 61% | 0.911 |
| Silent as a weak hit + decaying step | 0.756 to 0.941 | 0.144 | 0.041 | 65% | 0.902 |

What this says:

1. **The bias is real and it is on the safe side.** With the current rule, coverage ends above the target in eight
   of nine settings, and the more a person corrects the quieter the engine becomes: with the right thresholds it
   speaks in 64% of readings for someone who corrects 10% of mistakes and in 51% for someone who corrects 60%. A
   person who helps more is spoken to less.
2. **The current rule is still the one to keep.** It is the only rule that recovers when the population thresholds
   are too narrow for a person (0.888 to 0.945; without a shift coverage stays at 0.750 to 0.804). Falling short is
   the costly side: the engine speaks and is wrong.
3. **When the thresholds are right, moving them does not help.** No shift gives 0.902 to 0.915 and speaks in 66% of
   readings. The shift earns its place only when the population calibration does not fit the person.
4. **The two alternatives speak more but protect less.** Counting silence as a weak hit removes most of the excess
   when the person corrects often, and fails when the person rarely corrects and the thresholds are too narrow
   (0.756). The weight that would be right equals the person's correction rate, which is not known.
5. **Also tried and dropped:** replaying past answers through the fusion head after each new one. Accuracy in the
   last month fell from 0.815 to 0.796.

## 4. What changes in the engine

- Nothing by default. `aci_silent_weight` and `aci_decay` are in `EngineConfig`, off, so the comparison can be
  repeated and extended.
- `Decision.plausible` now carries the set of plausible states, so any integration can measure coverage against
  self-reports instead of inferring it.
- A state file written while a question is open can be answered after a restart (`STATE_VERSION = 2`).

## 5. Limits

- Synthetic people with a fixed routine; no life change during the 84 days.
- One correction habit per run. Real people correct more some weeks than others.
- 30 people per setting: differences of about 0.01 in coverage are within noise.
- The slip rate on answers is fixed at 5%.

## 6. Next

- **E72 on a cohort:** ask a random 5% of spoken readings "was this right?" for four weeks. That gives the person's
  correction rate, and with it an unbiased shift (each checked reading weighted by one over its chance of being
  checked).
- The same random checks measure coverage directly, per person, which E22 needs.
