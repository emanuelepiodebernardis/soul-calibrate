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
| Cards | "Your card: Nine of Wands (fire): guard up, holding the line after a long effort. What are you protecting right now? Drawn from your signals, not by chance: …" | light or shadow in the card, figure moving or still, energy flowing or blocked |
| Zodiac | "For a Scorpio, your feelings today are air: stirred up. A mirror, not a forecast. What it rests on: …" | clear or cloudy sky, element burning or resting, fuel or smoke |

Every question has the same three steps from docs/30: pleasant, then energy, then direction. "Not sure" is always
allowed. `canonical()` maps any answer, in any lens, back to the same choice, so the engine learns the same thing
whichever lens the person picked. They can change lens at any time without losing anything.

## 2b. Cards and stars, as people already read them

The two symbolic lenses do not invent a language. They use the ones their audience already knows, so a person who
reads tarot or follows their chart finds what they expect (`engine/soulcal/traditions.py`). Tarot is a large
audience in its own right: \#tarot on TikTok counts tens of billions of views, and daily card pulls are now often
framed as prompts for awareness rather than predictions.

**Tarot (the Waite-Smith deck, 1909).**

- **Which deck, and the rights.** It is the most used deck in the world. Its original artwork is in the public
  domain in the US and, since 1 January 2022, in the UK and EU. Later editions are claimed by their publisher, so
  Nightlet would use the 1909 originals or redraw them.
- **How the deck works.** Four suits tied to four elements: Wands are fire (energy, drive), Cups are water
  (feelings, relationships), Swords are air (thoughts, worries) and Pentacles are earth (the body, the material).
- **Which card.** The card is chosen by the reading and by the finer word the person confirmed, not by chance. The
  card's common modern reading is the one closest to that state:

  | Confirmed | Card | Confirmed | Card |
  | --- | --- | --- | --- |
  | worried | Nine of Swords | content | Nine of Cups |
  | frustrated | Five of Wands | relaxed | Temperance |
  | overwhelmed | Ten of Wands | settled | Ten of Cups |
  | restless | Knight of Swords | excited | Page of Wands |
  | sad | Five of Cups | motivated | The Chariot |
  | tired | Four of Swords | playful | Three of Cups |
  | lonely | Five of Pentacles | flat | Four of Cups |

  With no finer word, the state's card is used: tense is the Nine of Wands, low the Five of Cups, calm Temperance,
  energized The Sun.
- **A question on every card.** Each card carries a reflective question, the way some therapists now use a daily
  card as a prompt. For example, the Five of Cups asks "what is still standing behind you?".
- **Direction and reversals.** The direction follows how readers use reversals, but only where the traditional
  reading fits. Tension that pushes becomes the Seven of Wands, courage under pressure. Pleasant energy that is
  held back is shown reversed ("a spark with nowhere to go"). Low cards are never reversed, because a reversed
  low card often reads as recovery, which the data has not shown.
- **Spreads.** The day is a one-card pull. The week is a three-card spread drawn from the data: your week, what
  weighed, and what helped you back. The advice comes from the person's own history, never from a forecast.

**Astrology (elements, modalities, the big three).**

- **Elements.** Fire is drive, quick to flare and let go. Earth is steady and slow to change. Air talks feelings
  through. Water feels deeply, in tides.
- **Modalities.** Cardinal starts things, fixed holds on, mutable adapts.
- **The big three.** Sun is identity, moon is the emotional nature, rising is how one meets the world. The moon
  sign is the natural entry for feelings, so it is used when the person gives a time of birth (the moon changes
  sign about every two and a half days).
- **How a feeling is said.** In elements: worried is air with racing thoughts, sad is water running low, tired is
  earth heavy and slow, excited is fire catching.

**The mirror: your sky beside your data.**

- **Why a sign cannot define the person.** Birth charts do not predict personality: astrologers cannot match charts
  to personality tests (Carlson 1985). Yet people who know their sign describe themselves more like it, an effect
  called self-attribution (Pawlik & Buse 1979; van Rooij 1994, 1999).
- **What the person sees instead.** The sign's element is shown next to their **data element**, read from how their
  own feelings move:
  - fire: much high-energy pleasant time;
  - water: feelings that move a lot;
  - earth: feelings that change little;
  - air: feelings named finely.

  The data modality comes from inertia: fixed when moods last, mutable when they pass quickly.
- **The question, and who has the last word.** The person is asked "which feels more like you lately?": the sky, my
  data, both or neither. Their data has the last word.
- **On real people.** Across the 462 real profiles the data elements spread evenly (water 33%, air 24%, earth 22%,
  fire 21%; modalities about a third each), so the mirror tells people apart.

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
- how many challenges came up, and how many were met with energy that pushed;
- **emodiversity**: how evenly the week's feelings were mixed, from 0 (one feeling all week) to 1 (an even mix).
  A mix of feelings, unpleasant ones included, independently predicts better mental and physical health (Quoidbach
  et al. 2014, over 37,000 people). That is why a week with sadness in it can score high: the score describes
  richness, not happiness.

It also keeps what the week held, in the person's own situations ("day 1: tense at the exam, pushing"). A sad day
or an obstacle is part of the record, next to how the person came back.

Each lens gives its own title for the same week:

- **Science:** "64% pleasant, 36% high energy, 8 feelings named"
- **Feeling:** "A mostly bright week, mostly still"
- **Cards:** the week's three-card spread (your week, what weighed, what helped you back)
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

## 6b. One loop: how the lenses join the engine

Read through the knowledge graph (round 13), the lenses were not a new branch. They landed on areas the project
already had, seen from another side:

- **Symbolic lenses and the old guardrails.** The symbolic lenses fell into one area with the reflection layer that
  has been in the project since the start: `astro.py`, the guardrail that the reflection layer never feeds the
  reading, the separation-of-layers battery, the Barnum effect and answer reliability. Astrology was already there
  as a guarded mirror; now it is also a way to say the reading.
- **Sharing and the question budget.** Sharing fell into one area with the question-budget presets and the user
  controls: it is the same choice, seen as autonomy.
- **The cards and the understanding layer.** The tarot cards connect to the understanding results and to people who
  do not know what they feel: a card per confirmed feeling is the finer vocabulary of docs/30.
- **The lens code and the engine.** The lens code connects to the engine's signature and input code, and the
  traditions code connects to the astrology code.

So the lenses were joined to the engine rather than built beside it (`engine/soulcal/lens_session.py`):

- **Reading.** The engine reads voice, words, face and body against the person's baseline, as always. The lens only
  says it. The same reading can become a card, an element or a sentence.
- **Why.** Every reading says what it rests on, from the engine's own per-channel evidence: "this rests on your
  voice and your heart rate". Interpretability is a higher bar for people in distress (Pendse et al. 2025), so the
  explanation belongs in the reading itself.
- **Answers.** Answers are asked in the lens, mapped back, composed into a state and taught to the engine
  (`SoulEngine.answer(..., weight)`). They are weighted by how far this person's answers can be trusted **in this
  lens**. A symbolic lens can pull answers toward the symbol: that is self-attribution.
- **Not me.** It is always one tap away and becomes a correction. The person's word beats the reading.

### When a lens pulls the answers

On the 462 real profiles (conservative effects, one question a day), a share of answers was replaced by the state
the symbol suggests:

| Answers pulled by the lens | 0% | 10% | 20% | 30% |
| --- | --- | --- | --- | --- |
| Reading right, answers taken as they are | 0.673 | 0.666 | 0.658 | 0.645 |
| Reading right, answers weighed by reliability | 0.687 | 0.689 | 0.664 | 0.651 |

What it shows:

- **A lens costs the reading little.** Even with 30% of answers pulled, the reading loses under 3 points: the body
  and the voice keep it honest.
- **Weighing answers helps a little.** It adds 0.6 to 2.3 points.
- **It still has to be measured.** The size of the pull on real people is unknown (E47).

## 6c. Who decides what is right, and which way to go

The system does not decide what a good feeling is, or where the person should go. Recent science points the same
way on each step:

| Decision | Who makes it | Why |
| --- | --- | --- |
| What the person feels | the person, by answering; the reading yields to "not me" | the answers are the ground truth; contestability is a requirement for AI that affects people (EU AI Act) |
| Whether the reading makes sense | the person, seeing what it rests on | reflective interpretability in AI mental-health support (Pendse et al. 2025) |
| Which way to go | the person: goal, sharing, and their own words for the direction ("calmer evenings", "more courage at work") | autonomy is a basic need, and technology that supports it supports wellbeing (self-determination theory; Peters, Calvo & Ryan 2018) |
| Whether a feeling is good or bad | nobody: the week is described, not graded | accepting negative emotions predicts better psychological health months later (Ford et al. 2018); emodiversity (Quoidbach et al. 2014) |
| What to look at in one's own data | the system shows personal patterns; the person interprets them | weekly personalised feedback from experience sampling reduced depressive symptoms in a randomised trial (Kramer et al. 2014) |
| Which symbol fits | the person, comparing their sky with their data | self-attribution (van Rooij 1999) |

The only things the system decides alone are safety and honesty:

- the bridge to people when hard days last;
- never forecasting;
- never offering reappraisal for sadness or tiredness.

## 7. What it is not

- **Not a horoscope or a fortune.** No lens predicts. The content is always the person's own readings.
- **Not toxic positivity.** Reappraisal is offered only from high to high energy, before a real challenge, and only
  if the person asked for it. Sadness, tiredness and lasting distress are met with support and the bridge to
  people.
- **Not a grade of the person.** The weekly score describes the week. It does not rate it.
- **Not tarot fortune-telling or an astrology app.** The card is drawn from the person's signals and the sign
  always stands beside their data. A reading that does not fit is one tap from "not me".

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
- **E47 · The mirror.** Show the sign's element with or without the data element beside it, and measure whether
  self-descriptions drift toward the sign over 8 weeks (self-attribution) and how often answers disagree with
  confident readings in each lens. Proves it wrong: no drift with the sign alone, so the mirror is unnecessary; or
  drift even with the mirror, so the lens should be dropped.
- **E48 · Why and not me.** Show readings with or without "this rests on…". Measure "not me" rate, trust (does the
  reading make sense?) and whether people come back. Proves it wrong: no difference in trust or contest rate.
