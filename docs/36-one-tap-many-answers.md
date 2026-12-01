# 36. One tap, many answers: how the app asks

> **Direction (docs/37).** The techniques here stay; the clinical framing does not. Read "programme" as a path anyone can choose, "check" and "cut-off" as an optional reflection that never gates, and "referral" as signposting. → [docs/37](37-clinically-inspired-open-to-all.md)

Everything built so far needs something from the person:

* a label for the state map (docs/05, docs/35);
* whether a small step happened (docs/34);
* whether they reached someone (docs/30), how they slept;
* a check score every two weeks (docs/33).

Asked one by one, that is a questionnaire a day, and that is what makes people leave (docs/34: median app
retention 3.3% at 30 days). This document reviews the whole app from one angle: **the fewest and smallest actions
that settle the most open questions**. A single tap should answer three, four or five things at once.

The code is `engine/soulcal/ingestion.py` (doubts, asks, the chooser, the mood field, the adaptive check) and
`engine/soulcal/ingestion_sim.py`. `python -m soulcal asking --out demo_out` writes `ASKING.md` and `asking.json`.

## 1. The idea: doubts and asks

At any moment the app holds a set of **doubts**: open questions with a probability over their answers. Examples:
the state now, whether today's step happened, contact, sleep, whether the check score is above its cut-off, and
whether a suggestion from the reading holds (docs/33). Each has a weight: how much it matters to the person's care.

An **ask** is a way of asking with a cost in seconds. It informs one or more doubts, each with how reliably its
answer reflects the truth. The chooser works in two steps:

1. The bracelet settles what it can for free: the wake-up time, walks and breathing sessions (docs/34), sleep, and
   activation and load (docs/35).
2. The chooser then picks the ask with the most expected reduction in uncertainty (bits, weighted by importance)
   per second. It repeats while the day's allowance lasts (12 seconds by default; the person sets the speed,
   docs/23) and while an ask still settles something.

This is the same rule as docs/05 and docs/23 (ask when the model is torn), extended from one doubt to all of them.

## 2. Four asks that answer several things

| Ask | Action | Seconds | What one answer settles |
| --- | --- | --- | --- |
| **The mood field** | one tap on a 3 × 3 field of figures (unpleasant to pleasant, low to high energy; distance from the centre = how strong) | 2.5 | pleasure, activation, intensity → the state; a label for the state map; a finer word to offer next (docs/25); one day of the mood record that feeds the check |
| **"Like this?"** | the map's guess shown as a figure; swipe yes or no | 1 | the state and a label, when the map is sure; a "no" opens the mood field |
| **The evening card** | one card, already filled in from the bracelet and the day; fix only what is wrong | 1.5 + 2 per fix | the day's mood, the seen steps (confirmed), the unseen step, contact, sleep, a Calm now that helped or not |
| **The adaptive check** | PHQ-9 / GAD-7 items one at a time, starting from what the daily figures said | 4 per item | the cut-off decision that drives care, with 3 items when it is clear and all 9 when it is close |

Why each one is sound:

* **The mood field** is the pictorial version of the Affect Grid, a single-item scale of pleasure and arousal
  (Russell et al. 1989). It is moderately valid and unspecific (Killgore 1998), which is why a finer word is offered
  afterwards and only when useful. The pictures follow docs/35 and can be drawn in any lens (figures, weather,
  cards) with the same coordinates behind them.
* **"Like this?"** costs one second and yields a label for the map. Agreeing is easier than disagreeing, so the
  simulation assumes people say yes to a wrong guess 20% of the time (varied 10–40%). Answers after the mirror's
  hint are not used to teach the map (docs/35).
* **The evening card** turns several questions into one glance, because most lines are already right. The risk is
  the default: a wrong pre-filled line that nobody fixes. The simulation varies how often people fix one (60–95%).
  For steps nothing can see, the line can be left blank instead of pre-filled.
* **The adaptive check** keeps the validated instruments that decide care (docs/33), but asks fewer items:
  * a daily two-item mood measure correlates r = 0.80 with the PHQ-9 (547 people, JMIR 2018), so two weeks of
    daily figures are a strong prior on the score;
  * computerised adaptive tests reach r = 0.95 with a 389-item bank using 12 items on average (Gibbons et al. 2012);
  * the check here stops when P(above the cut-off) is above 0.9 or below 0.1. The full form is used at the start
    and whenever the decision is close.

## 3. Simulation

People: 2,000 synthetic people over 28 days. Each has:

* a true PHQ-9 that shapes how many days are unpleasant and low;
* three moments a day;
* two small steps (one the bracelet sees);
* daily contact, and a night the bracelet reads right 75% of the time;
* a state map that is sure, and right 85% of the time, at 40% of moments.

The same things are learnt three ways:

* **Separate questions:** one word question at an ambiguous moment a day, four evening questions, and the full PHQ-9
  on days 14 and 28.
* **Pictures for the moment:** the same, with the mood field instead of the word question.
* **One tap, many answers:** the asks above.

| | Separate questions | Pictures for the moment | One tap, many answers |
| --- | --- | --- | --- |
| Seconds a week | 191 | 174 | **59** |
| Taps a week | 39 | 39 | 31 |
| Moments labelled a week (state map) | 6.6 | 6.6 | **14.5** |
| Labels right | 0.80 | 0.80 | 0.88 |
| Unseen step known right | 0.95 | 0.95 | 0.94 |
| Contact / sleep known right | 0.95 / 0.95 | 0.95 / 0.95 | 0.94 / 0.96 |
| Check items asked | 9 | 9 | **3.3** |
| Check decision right (all / near the cut-off, scores 7–13) | 0.90 / 0.77 | 0.90 / 0.77 | 0.92 / 0.81 |
| Things known right per second | 0.17 | 0.18 | **0.68** |

* **A third of the time, twice the labels.** The same facts about the day are known as well. The check decision is
  as good or better, with a third of the items. Per second of the person's time, the app learns four times as much.
* **Pictures alone save little time** (191 to 174 seconds). The gain comes from combining questions, from letting the
  bracelet answer first, and from asking only what is still uncertain.
* **Sensitivity** (27 settings: how often people fix a wrong line 60–95%, how often the map is sure 20–60%, how often
  people agree with a wrong guess 10–40%):
  * one tap always takes 3.0 to 3.9 times less time;
  * the check decision is never worse (by at most 0.003);
  * labels right range from 0.84 to 0.90;
  * the one real cost: when people fix only 60% of wrong lines, the unseen step is known right 85% of the time
    instead of 95%. This is the default bias of a pre-filled form. Hence the rule: lines nothing can see start
    blank, or show the person's own usual answer marked as a guess.

![What the body can say, and one tap, many answers](../sim/results/fig16_body_and_asking.png)

## 4. The whole app, reviewed from this angle

| Part | Before | Now |
| --- | --- | --- |
| Labels for the state map (docs/05, 23) | a word question at ambiguous moments | the mood field at ambiguous moments, "like this?" when the map is sure |
| Steps of the ladder (docs/34) | a weekly "how many days?" per step | seen steps confirmed by the bracelet; the rest on the evening card |
| Bridge to people (docs/30) and the connect track | separate prompts and measures | one line on the evening card, one measure |
| Checks (docs/33) | full PHQ-9 / GAD-7 every two weeks | adaptive, starting from the daily figures; full form at start and when close |
| Suggestions from the reading (docs/33) | a separate yes/no | asked only when the chooser finds it the most useful thing to settle that day |
| The mirror (docs/35) | — | inside "like this?"; opt-in |
| Free notes and voice (docs/29) | outside the budget | still outside it: always possible, never asked |

The daily cost becomes one tap during the day, at most a second "like this?", and one evening glance. A check day
adds about three items.

## 5. Read through the knowledge graph (round 16)

The project's knowledge graph was rebuilt with docs/35, docs/36 and their code: 2,272 concepts, 6,303 links and 109
areas. The new work forms nine areas of its own: the evidence and design of each document, and the code for the
axes, the state map, the cortisol anchor, the chooser, the adaptive check and the two simulations. Those areas are
joined to ten existing ones by 54 links. Most of the links go to the states and their simulation, to the pulse code
and to the small steps. Three things stood out.

* **The ladder's questions were asked apart.** No link joined the asking layer to the ladder's code, so a step's
  "did it happen?" (docs/34) ran outside the chooser. `ingestion.ladder_doubts` now turns every active step the
  bracelet cannot see into a doubt, with a prior from how often it happened lately. `ingestion.evening_card` puts
  every yes/no doubt of the day on one card.
* **What the body cannot say, the other channels can.** The body reads activation well and pleasantness poorly
  (docs/35). The engine already fuses face, voice and words (docs/22, docs/29), and those channels carry exactly the
  pleasant-or-not part. The graph showed no link between the body axes and the signature and voice code. The
  next step is to feed activation, recovery and load into the same fusion as the other channels: the body for how
  much, voice and words for which way.
* **"Did it help?" belongs on the same card.** Calm now and the pulse (docs/26) need to know whether a pulse helped,
  and the graph had no link between them and the asking layer. That is one more yes/no line for the evening card,
  only on days a pulse was used.

## 6. What only people can tell us

| # | Question | Design | Supports the design if | Refutes it if |
| --- | --- | --- | --- | --- |
| E63 | Mood field vs words | randomised, 4 weeks | answers given more often, same agreement with PANAS-style items, no more drop-out | lower agreement, or people find it unclear |
| E64 | The evening card's default bias | micro-randomised: unseen lines blank vs pre-filled | pre-filled lines are not accepted more often when wrong (checked against the bracelet or a diary) | wrong lines accepted |
| E65 | The adaptive check | everyone answers the full PHQ-9 / GAD-7; the adaptive rule is replayed on the answers | same cut-off decision in ≥ 95%, with half the items or fewer | decisions differ near the cut-off |
| E66 | Doubts settled per second | log every ask and what it settled | the chooser beats a fixed schedule on things known per second, without lower retention | no difference |

## 7. Limits

* **Synthetic people.** Answer accuracy, time per action and default bias are assumptions, varied in section 3.
* **The adaptive check is not the validated form.** It must reproduce the full form's decisions (E65) before it
  replaces it anywhere. Until then it can only reduce how often the full form is needed.
* **Fewer questions also means fewer moments of reflection.** Some people value the pause a question gives. The
  person can raise the speed (docs/23) or write freely whenever they want.

## References

See [references](references.md), section "One tap, many answers (docs/36)".
