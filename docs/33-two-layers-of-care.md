# 33. Two layers of care: keeping an eye, and going deeper

> **Direction (docs/37).** The techniques here stay; the clinical framing does not. Read "programme" as a path anyone can choose, "check" and "cut-off" as an optional reflection that never gates, and "referral" as signposting. → [docs/37](37-clinically-inspired-open-to-all.md)

SOUL-Calibrate began as a reading: how is this person, right now? Docs 30 to 32 added how the reading is
understood and shown. This document adds what the app *offers* in return, and it organises everything around
one finding from the literature: **mental-health apps help people who have symptoms much more than people who
do not**. Across 176 randomised trials, apps for depression reach g = 0.52 in samples selected for symptoms and
g = 0.21 in unselected samples; for anxiety, 0.34 against 0.09 when anxiety is the main target (Linardon et al.
2024, World Psychiatry). So the app has two layers:

* **Layer 1, keeping an eye** — for everyone. The light form of every technique: name the feeling, a calm
  minute with the bracelet, a tip when awake at night, one small action after low days, a draft written
  instead of sent, the weekly view. No programme is pushed on people who do not need one.
* **Layer 2, going deeper** — for people who know they have a problem, or want to look at one. They flag what
  weighs on them; each flag has a short validated check, a programme with trial evidence and a review every
  two weeks. Several flags are read as a graph, so that problems that share causes are treated together and
  problems that do not are kept apart.

The code is `engine/soulcal/care.py` (the care graph, Layer-1 offers, the Layer-2 planner and the review) and
`engine/soulcal/care_sim.py` (a 12-week simulation). `python -m soulcal care --out demo_out` writes `CARE.md`,
`care.json` and `care_graph.json`; `sim/plot_care.py` draws figure 14.

![Two layers of care](../sim/results/fig14_care.png)

## 1. What the science gives the design

| Finding | Source | What it decides |
| --- | --- | --- |
| Apps help people with symptoms far more (g 0.52 vs 0.21 for depression) | [Linardon et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10785982) | Two layers: programmes only where there is room to improve |
| Psychological help for people *below* the threshold lowers the onset of major depression (IRR 0.57) | [Buntrock et al. 2024, Lancet Psychiatry](https://researchportalplus.anu.edu.au/en/publications/psychological-interventions-to-prevent-the-onset-of-major-depress/) | Layer 1 is not empty: light, early help for people on the way up |
| A modular treatment that picks and orders components by the person's problems beat standard manuals and usual care | [Weisz et al. 2012 (MATCH)](https://weiszlab.fas.harvard.edu/file_url/107) | Modules chosen and sequenced by a decision rule, not one fixed programme |
| Tailoring internet CBT to depression and its comorbid problems helped more than a standard programme in more severe depression | [Johansson et al. 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3352859/) | Flags for the comorbid problems, not only the main one |
| One transdiagnostic protocol (5 modules) was equivalent to single-disorder protocols for four anxiety disorders | [Barlow et al. 2017, JAMA Psychiatry](https://pmc.ncbi.nlm.nih.gov/articles/PMC5710228/) | A shared core of processes for everyone; disorder-specific parts only where they add |
| Transdiagnostic internet CBT: d = 0.58 on depression, 0.52 on anxiety | [Titov et al. 2011](https://researchers.mq.edu.au/en/publications/transdiagnostic-internet-treatment-for-anxiety-and-depression-a-r/) | The "generic programme" the planner is compared with |
| Change processes, idiographic networks: treat what keeps *this* person's problems going | [Hofmann & Hayes, process-based therapy](https://pmc.ncbi.nlm.nih.gov/articles/PMC8429332) | Concerns rest on processes; the graph links them |
| Sleep problems are bridge symptoms between insomnia, depression and anxiety in symptom networks | e.g. [Macau network study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9112609), [nurses](https://pmc.ncbi.nlm.nih.gov/articles/PMC9760836) | Sleep gets extra weight as a bridge |
| Digital CBT for insomnia in people with insomnia and depressive symptoms: insomnia g 0.76, depression g 0.48, 87% through better sleep | [Henry et al., J Sleep Res](https://www.oxfordhealth.nhs.uk/orka/title/insomnia-as-a-mediating-therapeutic-target-for-depressive-symptoms-a-sub-analysis-of-participant-data-from-two-large-randomized-controlled-trials-of-a-digital-sleep-intervention/) | Sleep first when sleep and low mood go together |
| Improving sleep improved other mental-health problems in 3755 students | [Freeman et al. 2017 (OASIS), Lancet Psychiatry](https://pubmed.ncbi.nlm.nih.gov/28888927/) | The same, outside depression |
| Digital programmes for anxiety: g 0.62 (generalised anxiety), 0.76 (social anxiety), 1.08 (panic) | [Pauley et al. 2021, Psychol Med](https://www.cambridge.org/core/product/B96DFF55DEB9B2DA8564F30872A854FF/core-reader) | Programme effects for worry, social anxiety and panic |
| Mini-SPIN, three items, cut-off 6: sensitivity 89%, specificity 90% | [Connor et al. 2001](https://scholars.duke.edu/publication/1224711) | Short checks are enough to confirm a flag |
| Stepped care for depression: d = 0.34 at 6 months; evidence for it as the dominant model is limited | [van Straten et al. 2015](https://ore.exeter.ac.uk/repository/handle/10871/16527?show=full) | Stepping is used for review and escalation, not as a promise |
| Feedback alone, automated, added nothing to treatment in 161 outpatients | [Bastiaansen et al. 2022 (ZELF-i)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9650062) | The weekly view always ends in an action, and can go to a person |

## 2. The care graph

Five kinds of nodes, one file (`care.graph()`, 36 nodes and 73 links):

* **concerns**, what a person can flag: sleep, low mood, worry, social anxiety, panic, stress;
* **processes**, what keeps problems going across diagnoses: sleep disruption, low reward, repetitive
  thinking, avoidance, hyperarousal, low emotional awareness;
* **techniques**, each working on processes, each with a light Layer-1 form when it has one (sleep
  restriction and interoceptive exposure have none, and need a clinical gate);
* **programmes**, sets of techniques with the effect they reached in trials and where that number comes from;
* **checks**: ISI, PHQ-9, GAD-7, Mini-SPIN, PDSS-SR, PSS-10, with cut-offs to confirm with the clinical partner.

Two concerns **share** when the cosine of their process profiles is at least 0.45. With the profiles in
`care.py`: sleep and worry share 0.75, sleep and low mood 0.47, low mood and worry 0.49, social anxiety and
panic 0.83; sleep and social anxiety only 0.29. A programme **reaches** a concern it does not target in
proportion to the processes they share: the sleep programme reaches low mood at 47%, behavioural activation
does not reach sleep at all (insomnia often persists after depression remits).

## 3. How the existing structure fits

| Existing part | Its place in the two layers |
| --- | --- |
| The reading (`engine.py`), tense and low states | Signals for worry and low mood; in Layer 2 more questions sharpen tense vs low from 0.26 to 0.14 (docs/31) |
| The understanding layer, scaffolded questions (`understanding.py`) | The process "low emotional awareness" and the core technique "name it" |
| Calm now, the pulse, resonance breathing (`support.py`) | Core technique for hyperarousal; Calm now pressed in bursts is a signal for panic; its bridge to people is the human route |
| The weekly view (`presentation.week_overview`) | Core technique "weekly feedback", now ending in one action |
| Goals (keep an eye, understand, live with less stress, challenges) | All Layer 1; "go deeper" is the new door to Layer 2 |
| Lenses: stars, cards, feeling, science | Frame Layer-1 days; in Layer 2 they frame good days only and never answer risk |
| Sharing and the question budget | Layer 2 asks more, only if the person agrees |
| Drafts (from Nightlet's own posts) | Light form of worry time |

## 4. Layer 2: from flags to a plan

`care.plan(Intake)` follows six rules:

1. **Risk first.** Any sign of self-harm (for instance PHQ-9 item 9) routes to a person and a service; no
   programme answers it.
2. **The check confirms the flag.** Above its cut-off the concern gets a programme; below it, Layer-1 offers
   aimed at it, checked every two weeks. Without an agreed cut-off (panic, stress), the flag decides.
3. **Clusters.** Concerns that share processes form one track; concerns that share little are separate
   tracks (poor sleep and low mood together; social anxiety on its own).
4. **Leverage.** In each track the lead is the concern with the highest severity times what it shares with the
   person's other concerns; a bridge like sleep comes first. The person can pin what matters most to them, and
   their choice wins.
5. **At most two programmes at once**, the shared core for everyone (name it, Calm now, the week), and a queue.
6. **Review every two weeks.** Below the cut-off with reliable change: back to Layer 1 for that concern, and
   the next in the queue starts. No reliable change by week 6: a person reviews it.

Example (from `CARE.md`): poor sleep (ISI 18), low mood (PHQ-9 13), social anxiety (Mini-SPIN 8), and the
reading suggests worry. Plan: sleep and social anxiety now, behavioural activation queued; worry is *asked
about*, never added.

## 5. Does it make sense? Twelve weeks in simulation

A model, not evidence. People have six problems that co-occur according to the shared processes (prevalences
assumed for a night-time wellbeing audience: sleep 30%, low mood 22%, worry 22%, stress 30%, social anxiety
10%, panic 5%). Programmes act with the published effects, sleep improvement spreads to other problems as a
bridge, and people without a problem have little room to improve. The model reproduces its four calibration
targets: insomnia 0.79 (0.76 in the trial), depressive symptoms 0.50 (0.48), apps for depression with symptoms
0.52 (0.52) and unselected 0.21 (0.21). Not from the literature, and varied below: who flags what (75% of real
problems, 8% false flags), how well the check confirms (85%), engagement in an app versus a trial (80%), burden
of programmes at once (each extra one lowers engagement by 35%), dropout growing with minutes, the effect of
Layer 1 (0.12), and how often the reading spots an unflagged problem.

People with at least one problem who flag something (4695 over 3 seeds):

| Design | Gain, worst problem | Reliable change | Minutes a week | Drop out |
| --- | --- | --- | --- | --- |
| Layer 1 only | 0.13 | 0% | 0 | 0% |
| One generic programme | 0.45 | 31% | 33 | 11% |
| Every flagged programme at once | 0.52 | 39% | 35 | 14% |
| Graph planner, max 2 | 0.53 | 40% | 32 | 12% |
| Planner + what the reading suggests | 0.56 | 44% | 35 | 13% |

What the model says:

* **Two layers are right.** Programmes give people with no problem 0.02: there is nothing to treat. Layer 1
  gives people with a problem 0.13, far below what a programme gives them.
* **Flags beat one generic programme** (0.53 vs 0.45), and the gap grows with the number of problems (three or
  more: 0.73 vs 0.59), as Johansson et al. found for tailoring in more severe depression.
* **Not everything at once.** With three or more problems, all programmes at once ask 53 minutes a week and
  lose 25% of people; the planner asks 47 and loses 19%, with a slightly larger gain. One programme at a time
  asks 34 minutes and loses 11%, for a gain only a little smaller (0.54 vs 0.57 across all problems): a real
  trade-off the person should choose.
* **The reading adds the most.** Suggesting problems people did not flag (and that they accept) raises the gain
  to 0.56 overall and 0.77 with three or more problems; people with a problem who flagged nothing go from 0.11
  to 0.26. The gain is largest when people flag poorly (0.50 to 0.55 at 60% flag sensitivity).
* **Sleep first** when sleep and low mood go together: one programme at a time over 12 weeks, sleep first gives
  sleep 0.80 and low mood 0.74; mood first gives 0.21 and 0.67.
* **What the graph order does not do.** Across everyone, ordering by graph leverage or by severity alone gives
  the same result (0.57 vs 0.57 with three or more problems). The graph earns its place through coverage (which
  programme reaches which concern, so nothing is done twice), the sleep-first rule and the content structure;
  the ordering itself is not where the gain is.

Robustness: over 18 combinations of burden (0, 0.35, 0.7), flag sensitivity (0.6, 0.75, 0.9) and engagement
(0.8, 1.0), the planner with the reading is the best design every time, and the generic programme is always last among the
Layer-2 designs. With any burden the planner matches or beats all at once; with no burden at all, all at once
is marginally ahead (by at most 0.006). The planner loses fewer people in every combination.

## 6. Read through the knowledge graph (round 14)

In the project graph the care work forms six areas, linked to 26 existing areas by 96 links. Most of the new
structure was already there under other names: "name it" is the affect labelling of docs/05, the low-awareness
process is the alexithymia and granularity of docs/30, resonance breathing is the HRV biofeedback of docs/12 and
the Calm now of docs/32, weekly feedback is `presentation.week_overview`, human support is the bridge to people,
the two-weekly review is routine outcome monitoring, and the comparisons are micro-randomised trials. One area
joins the app, the bridge to people and the understanding layer's need gate with the reading's suggestions: the
point where Layer 1 meets Layer 2.

The graph also showed a gap: the planner took "problems the reading suggests" as input, but nothing turned the
engine's readings into suggestions. `care.suggest_from_readings` now does: low on 40% of the last two weeks'
readings suggests low mood, tense on 40% suggests worry, 30 minutes awake on 4 of 14 nights suggests sleep, Calm now
three or more times on 2 days suggests panic. Each is asked about, never added; the thresholds are tuned in E52.

## 7. What only people can tell us

| Experiment | Question | Measure |
| --- | --- | --- |
| E49 | Do people flag their real problems? (sensitivity and false flags against the checks) | Agreement of flags with ISI, PHQ-9, GAD-7, Mini-SPIN |
| E50 | Burden: how does engagement fall with one, two, three programmes at once? | Weekly completion, minutes, dropout by number active |
| E51 | Sleep first vs mood first in people with both | Micro-randomised order; ISI and PHQ-9 at 6 and 12 weeks |
| E52 | Do the reading's suggestions find real problems, and do people accept them? | Suggestion precision against the checks; acceptance |
| E53 | Layer 1 in people below the threshold: does light help prevent the step up? | Share moving to Layer 2 in 6 months; onset on the checks |
| E54 | Benchmarks: does Layer 2 reach g ≈ 0.5 on its target problems? | Validated checks every two weeks, against a randomised waiting arm |

How much to offer and in what order, week by week, for one problem or many: [[34-small-steps-first]].

What the body can and cannot say about stress and feelings: [[35-what-the-body-can-say]]; how the app asks: [[36-one-tap-many-answers]].

## 8. Limits

* The effect sizes come from trials, often with guidance, screening and motivated volunteers; the model's 80%
  engagement factor is a guess until E50.
* Prevalences describe an assumed audience, not Nightlet's users.
* Cut-offs, contraindications (sleep restriction, interoceptive exposure), the risk protocol and every Layer-2
  text are set and reviewed by a clinical partner before anyone uses them.
* Layer 2 with treatment claims may make the app a medical device (MDR rule 11); docs/09 and the regulatory
  note in the Nightlet materials describe the two routes.
