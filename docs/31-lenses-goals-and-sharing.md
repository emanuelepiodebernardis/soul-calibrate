# 31 · One reading, many ways to see it: lenses, goals and sharing

The reading underneath stays the same: the same engine, signals, personal model and questions. What changes is
what the person chooses around it:

- **why** they use SOUL (their goal);
- **how** readings and questions are said to them (the lens);
- **how much** they share.

The system then calibrates itself to those choices. This follows docs/30: the aim is to help people understand
themselves and keep an eye on how they are, including people who cannot yet read themselves.

Code: `engine/soulcal/presentation.py`. Demo and simulation: `python -m soulcal lenses --out examples/demo_out`.
Output: `examples/demo_out/LENSES.md`.

## 1. Why lenses

People already use symbolic readings to look at themselves:

- **How many.** A 2024 Pew survey found 30% of US adults consult astrology, tarot or a fortune teller at least
  once a year, mostly for fun.
- **Why.** In a 2024 Harris Poll, about a third say astrology helps them understand themselves (31%) or reflect
  (30%).
- **Young people.** Their interest is about the self (the birth chart), not a belief in prediction. Co-Star went
  from 7.5 to 30 million users between 2020 and 2023.

Two other readings are better grounded:

- **The Mood Meter.** Its pleasantness-by-energy grid is the core of RULER, used in over 5,000 schools, and of the
  Yale How We Feel app.
- **The Big Five.** It predicts life outcomes about twice as well as MBTI-style types.

What the science of emotion adds:

- **The body is not the emotion.** The brain builds an emotion from body signals, context and the concepts a
  person has (Barrett's theory of constructed emotion). The same racing heart can become fear or excitement.
- **So the way a reading is said is part of the help.** It gives the person the concepts to build a finer emotion.

The limit:

- **Generic texts feel personal to almost everyone** (the Barnum effect). A lens alone teaches nothing.
- **Hence the rule from docs/30: the lens frames, the data speaks.** Every reading, question and weekly overview
  carries the person's own signals and situations. Nothing predicts, and nothing changes the reading.

## 2. Four lenses, one reading

| Lens | How the state is said | How the questions are said |
| --- | --- | --- |
| Science | "Tense: high activation, unpleasant (confidence 72%); your heart rate is higher than usual" | valence, activation, effect |
| Feeling | "Something pulling tight, like a storm building. In the body: …" | light or heavy, a lot of energy or little, pushing or holding back |
| Cards | "Today's card: The Drawn Bow, tension that can be released as a shot, or held until it hurts" | bright or dark card, figure moving or still, bow drawn to shoot or stuck |
| Zodiac | "For a Scorpio, fire held in today, as a mirror, not a forecast. What it rests on: …" | clear or cloudy sky, element rising or settling, fuel or smoke |

How the lenses are built:

- **Cards.** These are archetypal images Nightlet can draw (The Open Hand, The Rising Sun, The Drawn Bow, The Still
  Water), not tarot arcana. They work as a projective prompt: an ambiguous image the person reads themselves into.
  Tarot has been used this way for self-reflection in therapy (Hofer, 2009, a qualitative study of four users), so
  this is a design idea, not evidence of effect.
- **Same answers underneath.** Every question has the same three steps from docs/30: pleasant, then energy, then
  direction. "Not sure" is always allowed. `canonical()` maps any answer, in any lens, back to the same choice, so
  the engine learns the same thing whichever lens the person picked.
- **Switching lens costs nothing.** The person can change lens at any time without losing anything.

## 3. Anxiety or excitement: the direction of energy

Two people can feel the same racing heart. One reads it as threat, the other as getting ready:

- **Athletes.** Elite and non-elite swimmers report the same intensity of anxiety symptoms, but elite swimmers
  read them as more helpful to performance (Jones, Hanton and Swain). Skill level consistently separates the two
  readings.
- **The critique.** Polman and Borkoles argue anxiety cannot by definition be facilitative. The version used here
  meets that critique: the same arousal can become excitement. It does not say anxiety is good.
- **Reappraisal.** Saying "I am excited" before a stressful task made people feel more excited and perform better
  than saying "I am calm", with no drop in reported anxiety (Brooks, 2014). It works from high to high arousal:
  anxiety to excitement, not anxiety to calm.
- **Young people.** A 30-minute online module was tested in six double-blind randomised experiments with secondary
  and university students. It taught that the stress response can fuel performance, combined with a growth mindset.
  It reduced daily stress and protected against low self-worth on the hardest days (Yeager, Jamieson et al.,
  Nature 2022).
- **Size of the effect.** It is small: d = 0.23 on performance over 44 effects. Interventions that combine
  reappraisal with other content reach d = 0.45 (Bosshard & Gomez, 2024), and one esports replication found
  nothing.

What the system does:

- **A third question.** After high energy it asks "is it pushing you forward or holding you back?". The share of
  "pushing" over the weeks becomes a personal growth measure: how often the person meets challenges with energy
  that pushes.
- **Reappraisal only when it fits.** `reappraisal()` offers it only when three things are true: the state is tense
  with high energy, there is a challenge in the situation memory (an exam, a match, a talk), and the person's goal
  asks for it.
- **Never otherwise.** Not for low, sad or tired states, not without a challenge, and not in place of the bridge to
  people when hard days last.
- **The feeling is not denied.** Its direction is offered: "your body is getting ready; you can use it". The
  bracelet's rhythm can energise instead of calm.

## 4. The goal calibrates the system

The person says what they want. The goal decides what is switched on. It never decides how many questions are
asked: that is the person's choice alone, through sharing.

| Goal | Easy questions first | Understanding layer | "Pushing or holding back?" | Tension before a challenge as fuel | The week shows first |
| --- | --- | --- | --- | --- | --- |
| Understand myself better | yes | at hard moments | yes | no | how many feelings named, how they came back |
| Live with less stress | yes | at hard moments | no | yes | how they came back, how much was pleasant |
| Keep an eye on how I am | yes | weekly only | no | no | how much was pleasant, how much energy |
| Make the most of challenges | yes | weekly only | yes | yes | challenges met, share met with energy that pushed |

Sharing levels:

| Sharing | Questions a day | Notes read |
| --- | --- | --- |
| Readings only | 0 | no |
| Light | 0.5 | no |
| Daily | 1 | yes |
| Open | 2 | yes |

The bridge to people when hard days last is always on.

## 5. The weekly overview: a score and a memory, not a judgement

`week_overview()` gives shares from 0 to 100 and counts, with no good or bad:

- how much of the week was pleasant;
- how much had high energy;
- how many different feelings were named;
- how many readings it took to come back after a hard moment;
- how many challenges came up, and how many were met with energy that pushed.

It also keeps what the week held, in the person's own situations ("day 1: tense at the exam, pushing"). A sad day
or an obstacle is part of the record, next to how the person came back.

Each lens gives its own title for the same week:

- **Science:** "64% pleasant, 36% high energy, 8 feelings named"
- **Feeling:** "A mostly bright week, mostly still"
- **Cards:** the week's three cards
- **Zodiac:** the week's elements

## 6. How much sharing changes, by goal

Simulation on the 462 real profiles of docs/30, in round 2 (conservative), with 3 seeds. The numbers are for the
quarter of people who tell negative feelings apart least.

| Goal | Sharing | Questions a week | Reading right, weeks 7-8 | Tense/low confusion at week 8 |
| --- | --- | --- | --- | --- |
| Keep an eye on how I am | Readings only | 0 | 0.58 | 0.37 |
| Keep an eye on how I am | One a day | 6.3 | 0.68 | 0.37 |
| Keep an eye on how I am | Open (two a day) | 10.4 | 0.71 | 0.37 |
| Understand myself better | Readings only | 0 | 0.58 | 0.37 |
| Understand myself better | Every other day | 3.1 | 0.68 | 0.34 |
| Understand myself better | One a day | 6.2 | 0.69 | 0.31 |
| Understand myself better | Open (two a day) | 10.5 | 0.70 | 0.27 |

![Sharing and goal](../sim/results/fig13_sharing.png)

What it shows:

- **A few answers matter most.** Going from readings only to a question every other day raises the reading from
  0.58 to 0.68. More questions add little to the reading.
- **The goal changes what the person learns.** With "understand myself better", tense and low get confused less
  the more the person shares: from 0.37 to 0.27. With "keep an eye on how I am" it stays at 0.37. The reading is
  about the same either way.
- **Readings only is a valid choice.** The person is told plainly that the reading then stays closer to a generic
  one.

## 7. What it is not

- **Not a horoscope or a fortune.** No lens predicts. The content is always the person's own readings.
- **Not toxic positivity.** Reappraisal is offered only from high to high energy, before a real challenge, and only
  if the person asked for it. Sadness, tiredness and lasting distress are met with support and the bridge to
  people.
- **Not a grade of the person.** The weekly score describes the week. It does not rate it.

## 8. Experiments

- **E44 · Reappraisal before a challenge.** Micro-randomised: before a challenge in the situation memory, offer the
  "fuel" message or the calming message. Measure later self-report of how it went and the share of "pushing" over
  8 weeks. Proves it wrong: no difference from the calming message.
- **E45 · Lens and answers.** Randomise the starting lens (or let people choose against a fixed lens). Measure
  answer rate, the share of "not sure" and tense/low confusion. Proves it wrong: no difference in answers or
  confusion.
- **E46 · Goal and sharing.** Measure in the cohort whether the "understand" goal at the same sharing lowers
  confusion and raises emotion differentiation (as in section 6), and whether people who share little are still
  satisfied. Proves it wrong: no difference by goal, or people who share little stop using SOUL.
