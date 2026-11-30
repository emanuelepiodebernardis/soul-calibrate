# 35. What the body can say, and what only the person can

The question came from Nightlet: can the device's readings be crossed to estimate how much cortisol or oxytocin is in
the body? Could they then tell, directly, whether a moment is stressful, happy or something else? The aim is to help
people without showing them many numbers, including people who find it hard to know how they feel. The answer has
three parts. Some of it can be done now, some of it can be built towards, and some of it should not be promised.
This document lays out the evidence, the design that follows from it, a simulation and a path for development.
Answers can also be pictures rather than words: the person taps the figure that looks like them now.

The code is `engine/soulcal/body_states.py` (the three body axes, the state map, the cortisol anchor and the
pictures) and `engine/soulcal/body_states_sim.py` (the simulation). `python -m soulcal body --out demo_out` writes
`BODY.md` and `body.json`; `sim/plot_body_and_asking.py` draws figure 16.

## 1. What the research says

| Question | What the evidence shows | Source |
| --- | --- | --- |
| Can a wrist read cortisol? | Not directly. Heart rate, HRV, skin conductance and temperature follow the fast sympathetic response; cortisol is the slow HPA axis. It rises mainly when a stressor is uncontrollable or socially evaluative, and those stressors also take longest to recover | Dickerson & Kemeny 2004, 208 studies |
| Does felt stress follow cortisol? | Only sometimes: in studies of the standard social stress test, cortisol and the stress people reported correlated in about a quarter of studies | Campbell & Ehlert 2012, 49 studies |
| Does adding saliva cortisol help? | Yes, in the lab: wearable signals plus saliva cortisol separated psychological stress from rest and from physical stress better than wearables alone | arXiv 2604.12671 (2026, preprint) |
| Sweat sensors? | Moving fast. Wrist devices that read cortisol in sweat exist, and research prototypes have tracked its daily rhythm, but sweat and saliva agree only moderately so far (r of about 0.4 in one recent comparison) | Wang et al. 2022, Science Advances; EnLiSense CORTI; recent comparisons |
| Chronic load? | Hair cortisol shows months of output: groups under chronic stress have about 22% more, but it does not track how stressed people say they feel | Stalder et al. 2017, 66 studies |
| Oxytocin? | Cannot be read. Single blood or saliva values are not reliable markers of the oxytocin system, and saliva is a weak stand-in for blood. Assays disagree (unextracted plasma can read 100 times higher). Giving oxytocin changes HRV, but HRV does not tell oxytocin back | Martins et al. 2020, eLife; Szeto et al. 2011; Gan et al. 2023 |
| Do emotions have body fingerprints? | No. Across 202 studies the autonomic patterns of emotion categories vary within each category and overlap across them | Siegel et al. 2018, Psychological Bulletin |
| Positive emotions? | They give no or weak and variable autonomic changes | Behnke et al. 2022, 120 articles |
| Daily life vs the lab? | Accuracy in daily life is far below the lab. Models fitted to each person beat models for everyone | personalised stress detection reviews 2022–2026 |
| Does body and feeling agree? | On average yes, but with large differences between people. More agreement goes with more well-being | Brown et al. 2020; ambulatory studies |
| Can awareness of the body be trained? | Heartbeat-perception training with feedback reduced anxiety (d = 0.30 at three months; 31% vs 16% met the recovery criterion) | Quadt et al. 2021, ADIE trial |

**What follows.** The body reliably says *how activated* someone is, and partly *how recovered* they are. With
time and the right sampling it also shows *how much load* they carry: sustained activation without recovery, and
nights that do not restore. It does not say whether the moment is pleasant or unpleasant: excited and tense look
alike, and so do calm and flat. That part comes from the person, from the context or from patterns learnt for that
person. Hormones can be anchored in research, never shown as values. Oxytocin is out of reach.

## 2. The design: three axes, four states, one personal map

1. **Three axes against the person's own norms.**
   * Activation (minutes): heart rate up, HRV down, skin conductance up if the device has it, with walking taken out.
   * Recovery (vagal): HRV up and heart rate down.
   * Body load (tens of minutes and the night): activation without recovery, integrated with a 40-minute time
     constant, half of it from the last night.
2. **Four states, as everywhere else in the engine** (calm, energized, tense, low). A *state map* turns the axes into
   them. It starts from what most bodies do. As the person answers, it moves towards their own map: each state's
   centre is shrunk towards the population until about 8 answers of that state, then becomes theirs.
3. **Plain words, no hormones.** "Your body looks activated, not recovering much, carrying a load from the night.
   How does it feel to you?" The body describes; the person says how it feels.
4. **Cortisol, for research only.** `CortisolAnchor` fits log cortisol as daily rhythm + slope × load + a personal
   offset, from a few saliva samples, shrunk towards the population until about 6 samples. It is for the sub-study
   that tests whether the load means what we think. Nothing is shown to users.
5. **Oxytocin, never.** `NOT_ESTIMATED` names it and gives the reason, so no screen, export or partner can claim it.

## 3. Answers as pictures

The person does not have to write or even choose a word. They tap the figure that looks like them now. The engine
uses eight figures and a neutral one, two per state. This follows the validated pictorial scales:

* Pick-A-Mood has eight moods in four groups: excited and cheerful, irritated and tense, relaxed and calm, bored and
  sad (Desmet et al. 2016).
* The Self-Assessment Manikin's pleasure and arousal ratings correlated about 0.96 with a verbal scale (Bradley &
  Lang 1994).

The figures are drawn for the app; Pick-A-Mood's own cartoons are not reused. The same figures can be drawn in any
lens: plain figures, weather, cards, a zodiac figure. The coordinates behind each figure (pleasure, activation,
state) stay the same, so answers mean the same thing whatever the picture. Docs/36 extends this into a 3 × 3
field where one tap gives pleasure, activation and intensity at once.

**For people who cannot name it.** Once the person's own map has at least 5 answers of a state and is at least 60%
sure, the app may say: "your body now looks like the moments you picked *tense*. Is it like that now?" It is a
mirror offered as a question. Answers given after such a hint are not used to teach the map, so it does not learn
its own guesses.

## 4. Simulation

People: 160 synthetic people for 28 days in half-hour windows. Each has hidden states and a body that shows them
in a personal way: the population map plus a personal offset, with energized and tense close in the body. Walks
raise the heart rate without any feeling. 40% of tense moments are socially evaluative and raise cortisol 25 minutes
later. Bad nights follow tense days. People give three picture answers a day; 15% find it hard to say how they feel
and are right 45% of the time (others 80%).

Reading the moment from the body alone, on held-out moments (both maps):

| Days of answers | Four states | High or low activation | Pleasant or not | Tension (AUC) |
| --- | --- | --- | --- | --- |
| 3 | 0.54 | 0.79 | 0.66 | 0.81 |
| 7 | 0.58 | 0.80 | 0.70 | 0.81 |
| 14 | 0.60 | 0.81 | 0.71 | 0.82 |
| 28 | 0.62 | 0.81 | 0.72 | 0.82 |

![What the body can say, and one tap, many answers](../sim/results/fig16_body_and_asking.png)

* **Activation is read well (0.81), pleasantness much less well (0.72)**, as the meta-analyses predict. Telling one
  of four states is right 62% of the time after four weeks. Guessing each person's most common state would be right
  46% of the time, and the population map alone reaches 0.56.
* **The population map is the right start; the personal map is the right end.** The person's own map alone is
  weak at first (0.46 at day 3) and passes the population map by day 28 (0.60). Combining them is best throughout.
* **Cortisol.** The daily rhythm alone correlates 0.69 with true log cortisol. Body load alone correlates 0.24. Beyond
  the rhythm, the load adds a correlation of about 0.31, roughly 10% of what the rhythm leaves unexplained. Saliva
  anchors lift the estimate from 0.65 to 0.72 with 16 samples. So the load says something real about the slow axis,
  but it is not a cortisol meter, and should not be presented as one.
* **People who find it hard to say.** With the mirror, their answers are right more often (0.44 to 0.50), and their
  map is slightly better after 28 days (0.53 to 0.56). Learning from hinted answers did no harm in this model (0.55),
  but the rule stays: a model that trains on its own suggestions can drift unnoticed.
* **How often to ask.** Three answers a day instead of one gives 0.60 instead of 0.57 at day 28. Six a day gives
  0.61. Pictures make answers cheap, so the limit is attention, not effort (docs/36).
* **Sensitivity** (how different bodies are, signal noise, with and without skin conductance; 18 settings):
  * four states after 28 days 0.54 to 0.65; activation 0.71 to 0.83; pleasantness 0.69 to 0.78;
  * without skin conductance, 1 to 3 points lower;
  * the more people's bodies differ, the more the personal map adds (0.51 to 0.65 when they differ most).

## 5. How to develop it

| Stage | What | What it needs | What it gives |
| --- | --- | --- | --- |
| Now | Three axes, the four-state map, picture answers, plain words | The bracelet's heart rate, HRV, motion (skin conductance if present) | "Activated, recovering, carrying a load" for everyone; the personal map from week 1 |
| Next 3 months | The mirror for people who find it hard to say; the load in the weekly view | Enough answers per person | Help naming feelings; a slow-stress signal people can act on (sleep, breathing, small steps of docs/34) |
| Sub-study (E59–E61) | Saliva cortisol at home (4 times a day, 2 days, twice), with the bracelet; hair cortisol at start and month 3 | A lab partner, consent, about 100 people | Whether the load tracks the slow axis for real; a population slope for the anchor; the load's own validity |
| Later | Sweat cortisol, if the hardware joins; skin temperature rhythm | A device with a validated sweat sensor | Continuous slow-axis data, still checked against saliva |
| Not planned | Oxytocin; any hormone value shown to users | — | Out of reach today, and a promise that would mislead |

Two product rules follow. First, nothing in the app names a hormone level: the words are "activated", "recovering"
and "carrying a load", never "your cortisol is high". Second, the body never says how someone feels. It offers a
picture of what it saw, and the person decides.

## 6. What only people can tell us

| # | Question | Design | Supports the design if | Refutes it if |
| --- | --- | --- | --- | --- |
| E59 | Does the body load track the slow axis? | 100 people, saliva cortisol 4 times a day on 2 days, twice; bracelet throughout | load predicts cortisol beyond the daily rhythm (partial r ≥ 0.2) | partial r near 0 |
| E60 | Does the load track lasting stress? | hair cortisol at start and month 3 | load over 3 months correlates with hair cortisol change | no relation |
| E61 | Activation vs pleasantness | 4 weeks of picture answers with the bracelet | activation read ≥ 0.75, pleasantness clearly lower, personal map beats population by week 4 | pleasantness read as well as activation (then the body says more than we think) |
| E62 | The mirror | people with high alexithymia scores (TAS-20), randomised to mirror or not | answers more consistent, emotional granularity up at 8 weeks, no rise in worry about the body | more worry about the body, or answers just copy the hint |

## 7. Limits

* **A model, not evidence.** The simulated effects are set to match the direction and rough size of published
  findings.
* **The cortisol model is simple.** It has no meals, caffeine, exercise effects or shift work, all of which move
  cortisol.
* **Picture answers can be biased by the picture style.** The four lenses need to be checked against each other
  (same coordinates, same answers) before their data are pooled.
* **Body awareness can raise worry.** Training attention on the body can increase anxiety in some people (the ADIE
  trial recorded one adverse event of cardiac anxiety). The mirror is opt-in, offered as a question, and can be
  turned off.

## References

See [references](references.md), section "What the body can say (docs/35)".
