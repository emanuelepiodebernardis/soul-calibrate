# 34. Small steps first: one engine for one problem or many

> **Direction (docs/37).** The techniques here stay; the clinical framing does not. Read "programme" as a path anyone can choose, "check" and "cut-off" as an optional reflection that never gates, and "referral" as signposting. → [docs/37](37-clinically-inspired-open-to-all.md)

Docs/33 answered *what* to offer in Layer 2: a validated check for each flag, programmes with trial evidence, and
problems that share causes treated together. This document answers *how much, and in what order, week by week*.
It starts from the person who flags three problems. Docs/33 already showed that three programmes at once lose
people. The question here is whether there is a better way than a queue of programmes. The design idea comes from
training for a marathon: start with something small that already helps, add the next piece only when the last one
is becoming a habit, and let the weekly effort grow slowly. The aim is the lowest drop-out that still gives a large
result at 60, 90 and 120 days and at one year.

The code is `engine/soulcal/care_ladder.py` (the steps and the rules) and `engine/soulcal/care_ladder_sim.py` (a
year in simulation). `python -m soulcal ladder --out demo_out` writes `LADDER.md` and `ladder.json`;
`sim/plot_ladder.py` draws figure 15.

**The short answer.** The app works the same way for one problem or for many: one engine, one set of steps, the
same pace rules. What changes is the first step, and how much the first months can deliver. With one problem the
first step is usually on that problem's own track. With several, a *keystone* step wins on its own: a fixed wake-up
time helps sleep, low mood and worry at once, and it is the proposed first step for 71% of people with three or
more problems. Nobody is asked for 3000 inputs: one small step at a time, in an if-then sentence, and one question
a week ("did it happen?") about each step the bracelet cannot confirm by itself.

## 1. What the science gives the design

| Finding | Source | What it changes |
| --- | --- | --- |
| Self-guided apps lose people fast: median retention 3.9% at 15 days, 3.3% at 30 days | Baumel et al. 2019, JMIR | Engagement is the main constraint, so the design is built around it |
| About 30% do not complete internet treatments; lower motivation and higher burden predict dropping out | Karyotaki et al. 2015 | Used to calibrate weekly drop-out for one 50-minute programme |
| Habits form slowly: automaticity plateaus after about 66 days on average (18–254), simple behaviours faster, and one missed day does not matter | Lally et al. 2010 | A step needs weeks; missing a day is not a failure; simple steps first |
| If-then plans ("if X, then I do Y") raise follow-through, d = 0.65 across 94 tests | Gollwitzer & Sheeran 2006 | Every step is written as an if-then sentence |
| Behavioural activation starts with simple activities and moves to harder ones (graded task assignment) | BA protocols; Linardon et al. 2024 | Three rungs per track: tiny, build, full programme |
| Walking or jogging lowers depression, g = 0.62 against active controls | Noetel et al. 2024, BMJ | A walking track (0.45 used, app-led) |
| Irregular sleep timing goes with more anxiety and depressive symptoms | World J Biol Psychiatry 2024; wearable cohort 2026 | A fixed wake-up time is rung 1 of the sleep track |
| Diet improvement lowered depression in a small trial (d = 1.16, dietitian-led) | Jacka et al. 2017 (SMILES) | A food track, with the weakest weight (0.20) because the evidence is small |
| Spikes in training load relative to the last four weeks raise injury risk (ratio above about 1.5) | Gabbett 2016 | Weekly effort may grow by at most 30% (or 20 minutes while still small) |
| Early improvement predicts staying and recovering | Lutz et al. 2017 | Early wins lower drop-out in the model; the first step must help quickly |
| One single session already helps (g = 0.32 overall) | Schleider & Weisz 2017 | Each rung 1 is designed to help on its own, not as a warm-up |

## 2. Tracks and rungs

Eight tracks, each in three rungs of growing effort (minutes a week). Rung 3 is the full programme of docs/33.

| Track | Rung 1 (tiny) | Rung 2 (build) | Rung 3 (full programme) | Works on |
| --- | --- | --- | --- | --- |
| sleep | same wake-up time every day (5) | + wind-down, get up if awake (20) | sleep window, CBT-I, clinical check (45) | sleep, arousal, rumination |
| move | 10-minute walk (25) | 20 minutes, five days (45) | 30 minutes, three times, faster (55) | reward, arousal, sleep |
| calm | 2 minutes slow breathing with the bracelet (14) | 5 minutes twice a day (35) | daily breathing biofeedback (70) | arousal |
| activate | one small thing that used to feel good (10) | plan three things, rate them (25) | full activity schedule (45) | reward, avoidance |
| worry | Drafts: tonight's worry in a note for tomorrow (10) | 15 minutes of worry time (25) | question the worry (50) | rumination |
| connect | one message to someone (7) | one short meeting or call (25) | exposure ladder for social fears (60) | avoidance, reward |
| body (panic only) | name the wave: it peaks and passes (7) | stay two minutes longer (25) | interoceptive exposure, clinical check (50) | arousal, avoidance |
| food | three meals at regular times (10) | one swap a day toward fruit, vegetables, fish (25) | dietitian-guided plan, partner (40) | reward, sleep |

Each track is scaled so that its three rungs, done in full, reach its programme's published effect on its own
problem. A rung gives a share of that (25%, 35%, 40% by default), over 2, 3 and 6 weeks of regular practice.

## 3. The rules

1. **First step.** For each rung: the help it gives this person (the sum over their confirmed problems, weighted by
   severity, of what it does to the processes each problem rests on) divided by the square root of its effort.
   Dividing by the effort itself chose steps too small to matter. The person picks from the top two.
2. **Next step, offered and never imposed.** When the current steps are done on at least 3 days in 7 for two weeks
   running, the app offers one more: the next rung of a track or a new track. The person can say no.
3. **The ceiling.** A new step starts at a third of its effort and grows over three weeks. The week's total may be at
   most 30% above the average of the last four weeks, or 20 minutes more while the total is still small.
4. **At most three active steps.** A step that has become a habit (about seven weeks of regular practice) leaves the
   list: the app stops prompting it and the place is free. Its higher rung can be offered later.
5. **Pause without blame.** A step done on fewer than 2 days in 7 for two weeks is paused (the last one added), and
   comes back later at the same rung.
6. **Enough.** The ladder is not a routine to complete. A step is offered only if it gives at least 40% of the help
   per effort of the person's first step. When nothing passes, the app stops offering and goes back to Layer 1.
7. **Unchanged from docs/33.** The checks every two weeks, a person at week 6 when there is no progress, clinical gates
   for sleep restriction and interoceptive exposure, and risk always goes to people.

Two people in the simulated year (from `LADDER.md`). Someone with low mood starts with "one small thing that used to
feel good", plans three things a week from week 3, and the full activity schedule from week 5. Then one message to
someone (week 7) and a fixed wake-up time (week 11). Someone with sleep, low mood and worry starts with a fixed
wake-up time, adds the wind-down in week 3, Drafts in week 5 and the sleep window in week 7, then worry time and
walking. Both end the year with several habits kept and a few minutes a week in the app.

## 4. A year in simulation

The same population, flags and checks as docs/33, followed for 52 weeks, with 2,478 people whose problems the checks
confirmed. Help works on processes, so steps and programmes are on the same scale. Drop-out is calibrated so that one
50-minute programme loses about 30% in 8 weeks. It rises with minutes a week and with spikes above the ceiling, and
falls by 40% once the worst problem has improved by 0.15 SD. After dropping out, gains fade by up to a quarter over
the year unless they rest on habits.

Gain on the worst problem (SD), with the share still engaged in brackets:

| Design | Problems | 60 days | 90 days | 120 days | 1 year |
| --- | --- | --- | --- | --- | --- |
| Programmes, two at a time (docs/33) | 1 | 0.37 (78%) | 0.44 (75%) | 0.46 (74%) | 0.47 (68%) |
| | 3+ | **0.53** (55%) | **0.67** (47%) | 0.74 (39%) | 0.77 (29%) |
| Every programme at once | 3+ | 0.36 (26%) | 0.43 (22%) | 0.45 (19%) | 0.44 (17%) |
| One programme at a time | 3+ | 0.47 (79%) | 0.61 (72%) | 0.72 (67%) | 0.96 (44%) |
| **Small steps first** | 1 | 0.37 (90%) | **0.51** (83%) | **0.60** (76%) | **0.72** (48%) |
| | 2 | 0.42 (90%) | 0.56 (82%) | 0.67 (74%) | 0.84 (43%) |
| | 3+ | 0.47 (94%) | 0.63 (87%) | **0.77** (76%) | **1.04** (41%) |

"Engaged at one year" counts people still in the app. A finished programme leaves people with nothing to do, which
is why programme designs keep more people at one year with a small gain; the ladder keeps offering while it still
helps.

What the simulation says:

* **One problem: small steps first, at every horizon from 90 days.** 0.51 against 0.44 at 90 days, 0.72 against
  0.47 at one year, with more people engaged up to 120 days.
* **Three or more problems: a trade-off in the first three months.** Two programmes at once give more by day 60
  and 90 (0.53 and 0.67 against 0.47 and 0.63), but lose half the people. The ladder keeps 87% at 90 days, catches
  up by 120 days and gives the most at one year (1.04 against 0.96 for one programme at a time, 0.77 for two).
* **Everything at once is the worst design** for many problems at every horizon (a quarter of people still there at
  60 days).
* **The pieces that matter**, removing one at a time: growing too fast (a step every week, no readiness, no ceiling)
  loses people (62% engaged at 90 days with three or more, 30% at one year) and ends lower (0.82). Without habits
  lowering the effort, one-year gain falls from 1.04 to 0.88 and engagement from 41% to 22%. Starting on the worst
  problem's own track instead of the keystone makes little difference (1.03), as in docs/33 where the order mattered
  less than coverage.
* **Two ideas that did not help.** Climbing the main problem's own track to its full programme before adding any
  other (deepen first) gave a little less and kept fewer people (1.00 at one year, 81% engaged at 90 days).
  Escalating at the week-6 review to the main problem's next rung added nothing on average (1.00 at one year).

![Small steps first](../sim/results/fig15_ladder.png)

## 5. How much rests on assumptions

The largest unknown is **how much of a track's effect its small rungs carry**. The default (25/35/40) says that the
first two rungs give 60% of a programme's effect at a fraction of its effort. The sensitivity run varies that
(25/35/40, 15/25/60, 10/20/70) together with drop-out (0.03, 0.044, 0.06 a week at 50 minutes) and what is lost after
stopping (25% or 60%): 18 settings.

| Who | 90 days | 120 days | 1 year |
| --- | --- | --- | --- |
| One problem | ladder best in 12 of 18 | ladder best in 18 of 18 | ladder best in 18 of 18 |
| Three or more | two programmes best in 16 of 18 | two programmes best in 12 of 18 | one at a time 12, ladder 6 of 18 |

So the claim that holds is narrower than the headline table. Small steps first is the better design for one problem
in every setting from 120 days. For many problems it keeps far more people. Whether it also gives more on the worst
problem depends on how much the small rungs carry, and that is the first thing to measure (E55). If small steps carry
little, people with many problems should be offered the full programme of their main problem sooner, while the
ladder goes on for the rest.

## 6. Read through the knowledge graph (round 15)

The project's knowledge graph was rebuilt with this document and its code: 2,060 concepts, 5,814 links and 90
areas. The ladder forms its own areas (the steps and rules, the code, the simulation, the experiments) and links to
seven existing ones, mostly the care graph and the care planner of docs/33. Read through the graph, three things
stand out.

* **The ladder sat apart from the engine's own signals.** Its only links to sensing went through the evidence on
  irregular sleep timing and through the breathing technique. Nothing connected it to what the bracelet already
  measures. Yet three tracks are things the bracelet sees: the wake-up time (sleep tracking), walks (activity) and
  breathing sessions (Calm now and practice). `care_ladder.days_seen` now confirms those steps from the week's
  signals, and `questions_this_week` asks only about the steps nothing can see. In the simulated year, the bracelet
  confirms 23% of step-weeks (22% with one problem, 24% with three or more). The person answers one or two
  questions a week, not one per step.
* **The connect track is the bridge to people of docs/30.** "One message to someone" and "one short meeting or call"
  are the same act as the bridge prompt. They should share one prompt and one measure (contact within 48 hours, E40),
  not run as two features.
* **The first step can come from the reading, not from a form.** Docs/33 already lets the reading *suggest* problems
  to ask about (`suggest_from_readings`). The same signals can rank the first step for someone who has not flagged
  anything yet. Someone whose bracelet shows late, irregular wake-ups and tense days could be offered the fixed
  wake-up time as a Layer-1 tip, before any check. This stays a suggestion: it is never added without the person's
  yes, as in docs/33.

## 7. What only people can tell us

| # | Question | Design | Supports the design if | Refutes it if |
| --- | --- | --- | --- | --- |
| E55 | How much do small steps carry? | cohort, randomised: rung 1–2 only vs full programme, 8 weeks | rungs 1–2 reach at least half the programme's gain on the check | well under a third |
| E56 | Ladder vs programmes | cohort with 2+ problems, randomised | engagement at 90 days ≥ 15 points higher, gain at 120 days not lower | lower gain at 120 days with no engagement benefit |
| E57 | The keystone | cohort with sleep plus mood or worry, randomised first step | a fixed wake-up time first improves PHQ-9 and GAD-7, not only ISI | it only helps sleep |
| E58 | Offered, not imposed | micro-randomised offers | offered steps are accepted and kept more than assigned ones, and pausing does not lead to leaving | no difference, or pauses predict leaving |

How the app asks for what the ladder needs, with the fewest actions: [[36-one-tap-many-answers]].

## 8. Limits

* A model, not evidence. It combines published effects with assumptions about engagement that are stated in
  `Engagement` and varied in section 5.
* Gains above about 1 SD at one year come from several tracks adding up; the model adds diminishing returns beyond
  1 SD, but real ceilings are unknown.
* The walking, food and breathing effects come from trials with clinicians, coaches or dietitians; an app-led version
  is assumed weaker (0.45, 0.20, 0.40) and is not tested here.
* Habit formation follows one average curve; people differ widely (18 to 254 days in Lally et al.).
* The model has no seasons, life events or relapses; a year is simplified to 52 identical weeks.

## References

See [references](references.md), section "Small steps first (docs/34)".
