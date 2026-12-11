# SOUL-Calibrate

**Personal calibration, active questions and user-grounded evaluation for emotion-reading systems.**
A proposal for the SOUL layer of Nightlet, by **Emanuele De Bernardis** (November 2026).

> Emotion signals in voice, face and body are weak and highly personal in everyday life. A generic model
> cannot know when it is right for one person. SOUL-Calibrate gives every user a personal baseline and a model
> that learns from them, asks only when it is unsure, and measures everything against the user's own answers.

**In Nightlet's terms:** people want to feel understood, not optimized. SOUL-Calibrate sits on top of any SOUL
model, in-house or from a partner, and makes its reading right for this person. It decides when SOUL speaks,
asks "does this feel right?" or stays quiet, and so when the bracelet should pulse to calm. It learns on the
phone without breaking "never used for training", and measures every model against the user's own answers.

**Almost all numbers in this repository come from synthetic people.** They show how the method behaves, not how real
users are. The exception is the understanding layer and the lenses (docs/30, docs/31), simulated on the profiles of 462 real people from five open
experience-sampling studies; the first checks on real data are E31 (real voice) and E32 (the pulse) in [docs/16](docs/16-experiments.md).

## Contents

1. [How it works](#how-it-works)
2. [The problem](#1-the-problem)
3. [The solution: a closed personal loop](#2-the-solution-a-closed-personal-loop)
4. [What the simulations show](#3-what-the-simulations-show)
5. [Voice, body and the bracelet](#4-voice-body-and-the-bracelet)
6. [Code Nightlet can run: `engine/soulcal`](#5-code-nightlet-can-run-enginesoulcal)
7. [How it is evaluated and tested](#6-how-it-is-evaluated-and-tested)
8. [What is not done yet](#7-what-is-not-done-yet)
9. [How the ideas connect: knowledge graph](#8-how-the-ideas-connect-knowledge-graph)
10. [Repository map, documents and quick start](#repository-map)

## How it works

```mermaid
flowchart LR
    A[Readings: words, voice, face,<br/>heart rate, HRV, movement] --> B[Against the person's<br/>own baseline]
    B --> C[Personal model<br/>+ situation memory]
    C --> D{Plausible states<br/>conformal set}
    D -- one state --> S[Speak:<br/>'you seem tense']
    D -- 2 or 3 states --> Q[Ask: 'tense or tired?'<br/>within a daily budget]
    D -- too many --> N[Stay quiet]
    S -- sure of tension --> P[Bracelet pulse:<br/>tied to heart and breath, 1-3 min]
    Q -- maybe tense --> O[Offer: 'want a calm minute?']
    Q -- answer --> L[Label]
    S -.-> L
    L --> C
    P -- recovery of HR and HRV --> R[Learn which rhythm calms<br/>this person]
    B -- body aroused, no voice --> V[Invite a 5-second<br/>voice note]
    V --> C
```

Every answer, and every one-tap "not quite" (dotted line), improves the next reading of the same person and the
same kind of moment. The language model only writes the words of a reading; it never decides what the reading is.

The same loop, with everything around it: how inputs enter, which layer handles them, and what comes back.

```mermaid
flowchart TB
    subgraph IN[Inputs]
      I1[Bracelet: heart rate, HRV,<br/>movement, sleep, skin]
      I2[Expression: voice note,<br/>words, face]
      I3[Taps: mood field,<br/>'like this?', evening card]
      I4[Context: goal, lens, sharing,<br/>hours, chosen paths]
    end
    I1 --> G[Checked at the door:<br/>clean_reading]
    I2 --> G
    G --> R{Sign of risk?}
    R -- yes --> PE[A person and a service,<br/>nothing else]
    R -- no --> N[Personal norms and baseline]
    N --> BA[Body: activation, recovery, load]
    N --> EX[Expression: which way]
    BA --> F[Fusion, situation memory,<br/>state map: four states]
    EX --> F
    I3 --> F
    F --> D{Decision: speak, ask, quiet}
    D --> U[Understanding: lenses, mirror,<br/>words, the week]
    D --> P[Pulse and Calm now]
    I4 --> C
    F --> C[Care: light offers, open paths<br/>anyone can choose, small steps]
    C --> A[Asking: open questions as doubts,<br/>the fewest taps that settle the most]
    A --> I3
    C --> M[Measuring: moment, week,<br/>optional reflections, held-out pulses]
    M -.-> C
```

## 1. The problem

- In the largest in-the-wild smartphone study (560 people), prosody predicted momentary valence at ρ = 0.02.
- 32.5–69.3% of the variance of voice features depends on who is speaking, not on how they feel.
- Audio-language models follow the words when the voice says otherwise.
- The body says "how much", not "which way": heart rate rises with excitement as with anxiety.
- Group-level findings often do not hold for the individual.

→ [docs/00-problem.md](docs/00-problem.md)

## 2. The solution: a closed personal loop

1. **Enrollment** (3–7 days): fixed sentences, resting physiology, two sliders and one word; later, the same
   sentence read in a clear state becomes the person's voice-and-body signature.
2. **Session anchor** (5 seconds): one neutral sentence + resting heart rate, so only the voice changes.
3. **Rolling personal baseline:** every signal is read against the person's own norm, with a drift trigger.
4. **Decision with a guarantee:** a conformal set of plausible states → **speak** (one state), **ask** (2–3
   states, offered as the options), or **stay quiet**.
5. **Personal head and situation memory:** each answer updates a small per-user model on the device, and every
   later reading of the same kind of moment.
6. **Support:** the bracelet pulses only when the reading is sure the person is tense, tuned to their heart and
   breathing; when the person is not talking, the body can invite a 5-second voice note.

→ [docs/01-architecture.md](docs/01-architecture.md)

## 3. What the simulations show

### First simulation: personalization and a private cohort

| Setting | Accuracy (4 states, chance 25%) |
| --- | --- |
| Today: generic model trained on public data | 0.550 |
| + answers from a private cohort of 50 users (for users never asked) | 0.590 |
| Full loop: the user also answers 20 questions | 0.652 |

A rolling baseline recovers after a step change in the signals (0.581 vs 0.541 for a fixed one), and with a
generic model Nightlet would have to ask at 76% of moments, so personalization comes before speaking and
questions need a budget. The generic model scores 0.578 in the personalization ladder and 0.550 here: this
setting adds a difference between public training data and real users. → [docs/18-simulation.md](docs/18-simulation.md)

![Cohort transfer](sim/results/fig4_cohort_transfer.png)

### Recurring situations: one answer, every later reading of the same situation

6 recurring situations per person, a 7-day calibration week with at most one question a day, then 5 test days
without questions:

| Policy | Questions | Accuracy in the test days |
| --- | --- | --- |
| No questions (today) | 0 | 0.504 |
| Random moment, closed question | 7.0 | 0.751 |
| Ambiguous moment, closed question | 6.0 | **0.863** |

After one answer the same situation is read correctly 89% of the time, and the set of plausible states narrows
from 2.4 to 1.4 in a week. After the week Nightlet speaks in 72% of readings and is right 94% of the time when
it does (today: 7.5% and 82%). With a shared model trained only on public data, as Nightlet's privacy promise
requires, the gain grows as public data differ more from users. → [docs/20](docs/20-recurring-situations.md)

![Recurring situations](sim/results/fig5_recurring_situations.png)

### How many questions? The user picks the speed

Every budget reaches about the same accuracy; more questions only get there sooner. Reaching 0.90 takes about
10–12 answers: about 3 weeks at one question every other day ("light"), 11 days at 1 a day ("standard"), 8 days
at 2 a day ("fast"). Beyond about 9 answers a week, questions stop helping, because the system only asks when it
is torn. Users choose the speed and the hours, and can leave free notes. → [docs/23](docs/23-question-budget.md)

![Personalization speed](sim/results/fig6_personalization_speed.png)

### What "precise" means, and eight states

Every accuracy here means: the reading names the state the person would choose themselves, at that moment
(Nightlet's own definition: the user is the best source). It does not yet cover intensity, mixed states or
causes. With eight states (an intermediate state between each pair on the valence × arousal circle), the
question rule must also ask when more than three states are plausible; then eight states reach the same level
with about 50% more answers. → [docs/24](docs/24-what-precise-means.md)

### Coarse to fine: say what you know, at the level you know it

Ask about the fine states from day one, but show each reading at the level the model is sure of ("calm" before
"content"). With eight states, readings are right 0.75 of the time on day 3 and 0.85 after a week, against 0.55
and 0.75 when eight states are shown from the start, and the model learns just as fast. Switching to fine
questions only later slows learning. → [docs/25](docs/25-coarse-to-fine-and-archetypes.md)

![Coarse to fine](sim/results/fig7_coarse_to_fine.png)

### Learning from the cohort, and archetypes (future phase)

The goal is the path glucose monitors took, from finger-stick calibration to factory calibration: learn from
consenting users so new people need fewer questions. In a first synthetic check, a model pooled over the cohort
raises a new person's first-week accuracy by 3 to 5 points; archetypes (masks with words, flat voice, serious
face) add nothing on top of it yet, so the pooled cohort comes first. → [docs/25](docs/25-coarse-to-fine-and-archetypes.md)

### When words and face or voice disagree

The disagreement becomes a reason to ask, read against the person's own baseline: in the engine demo, questions
triggered by disagreement hit real masking 48% of the time (base rate 9%). → [docs/21](docs/21-text-face-incongruence.md)

## 4. Voice, body and the bracelet

**The body triggers, the voice decides, the vibration acts.**

### When the bracelet pulses

The pulse is where the reading becomes help, so it follows the same rule as the reading.

| The engine | The bracelet | Why |
| --- | --- | --- |
| Sure the person is tense, against their own baseline | **Pulse:** 1–3 minutes of a slow heartbeat at 80% of their heart rate right now, or a breathing pacer at their own resonance rate (learned, from 6 a minute); a line on screen; a calm voice only if the user turned it on | This is the moment it is for |
| Unsure, tense is possible | **Offer:** one soft tap, "Want a calm minute?"; the answer is also a label | An imposed pulse on a wrong reading costs trust |
| Calm, excited, low, or moving | Nothing | Excitement looks like stress to the body; exercise raises heart rate |

Gates: bracelet worn, not moving, at most 3 a day, 90 minutes apart, in the hours the user chose. 20% of eligible
moments are held out at random, so the effect is measured on the person's own recovery, and the rhythm that calms
them is learned.

![When the bracelet pulses](sim/results/fig8_when_to_pulse.png)

In this synthetic check, **the effect of a pulse is an assumption**; what is measured is when the pulse fires.
Pulses triggered by the body alone land on excitement half the time and reach 3% of tense moments; the calibrated
decision reaches 56% with 88% of pulses at tense moments. The better the reading, the more often the pulse can
help without false alarms. → [docs/26-when-to-pulse.md](docs/26-when-to-pulse.md)

### Voice and body: which matters?

They answer different questions. The bracelet is always on and says how much and when; voice and words come in
short moments and say which way. Alone, the body reads 0.52 and never dares to speak, voice and words 0.69; together
0.81, and the engine speaks almost twice as often. Voice moments also teach the body-only moments: when half the
moments have voice, the body-only ones are read at 0.67, against 0.52 for a bracelet that never hears the person.
The less the person talks, the fewer tense moments the pulse can reach (76% → 13%), so at a body-only moment with
an aroused body and possible tension the app invites a 5-second voice note, at most once a day: about two
invitations a week raise the tense moments reached from 28% to 46%. Voice stays episodic and chosen, never
always-on listening (Amazon's always-listening band was criticised and discontinued).

![Voice and body](sim/results/fig9_voice_and_body.png)

### Listening well from day one: open speech models

Voice is an input: the person talks to the app, the bracelet does not speak. One voice note gives two signals:
the words (speech recognition: Whisper, Parakeet, as in the open-source Handy app, or SenseVoice) and the way they
are said (speech emotion: emotion2vec+, SenseVoice), both on the phone and both swappable. In a synthetic check,
stronger front ends raise the generic reading from 0.62 to 0.82 and beyond, and personal calibration still adds
on top (+0.16 today, +0.08 with much stronger models), because masking and personal habits belong to the person,
not to the model. The first check on real voice is ready to run: `realvoice/e31_real_voice.py` (RAVDESS,
emotion2vec+, leave one speaker out). → [docs/28-speech-front-end.md](docs/28-speech-front-end.md)

### Your voice, your body, your signature

One fixed sentence, three uses: read in a normal tone in the first week (the person's usual voice and body), once
each evening (today's microphone and room), and, when the person feels a clear state, read again while they say
how they feel. Same words, so only the voice and the body differ: the difference becomes **their own signature**
of that state, in pitch, energy, speech rate, pauses, heart rate, HRV and skin temperature. In a synthetic check,
accuracy on free voice notes climbs from 0.44 (generic) to 0.68 with the baseline, 0.74 with the daily anchor and
0.82 with two tagged readings per state; voice and body together beat either alone (0.69 and 0.65). The app can
show the signature back ("when you're tense, your voice gets faster and your heart rate rises by 12"): the person
learns themselves too. All of it is voluntary: in the light mode (about 1 minute a week: the 5-second evening
anchor, one sentence a week, a question every other day) the signature reads 0.74 after six weeks; standard
(1.5 minutes) 0.82; fast (2.5 minutes, a sentence a day) 0.82 in week 3 and 0.86 by week 6. The evening anchor is
the cheapest, most valuable feedback. Voice and body end up in **one reading** of the person's state: the signature is
the engine's voice channel. In the full loop (two voice notes a day, one question a day) the reading goes from
0.41 with today's public approach (generic speech model, population body norms) and 0.57 for the engine without the
signature to 0.81, and from 52% and 61% to 88% right when it speaks. → [docs/29-voice-signatures.md](docs/29-voice-signatures.md)

![Voice signatures](sim/results/fig10_voice_signatures.png)

### Understanding yourself: the understanding layer

After the conversation with Nightlet's founder: the reflective part of SOUL (astrology included) is a way in, not a
signal, a language that leads a young person to look at their own feelings. The understanding layer helps the
person put the reading into words, notice it in the body (the signature, the heartbeat pulse), see their own
patterns, and talk to someone when it lasts. A symbolic lens can frame a prompt; the content is always the person's
own data. In open experience-sampling data from five studies (462 real people), **people with more negative affect
tell their negative emotions apart less well** (rho = -0.27). Simulating those people for 8 weeks with effects taken
from published studies, prompts at hard moments cut the confusion between tense and low from 0.30 to 0.17 (0.24 in a
conservative round) and negative affect by 10% (4%) for people who need it, while people doing well get about one
prompt a week and no change. The layer doses itself; a person-level gate does worse; the step towards a person
reaches 12-16% of people who need it and almost none of the others.

![Understanding layer](sim/results/fig11_understanding_layer.png)

For people who do not really know what they feel, the system does not ask for the name of the feeling: it asks
whether it is pleasant and how much energy there is ("not sure" allowed), shows their own body signals first, and
weighs each answer by how much that person's answers can be trusted. In the same simulation the right answers of the
quarter of people who find it hardest rise from 0.75 to 0.89 (0.82 conservative), close to everyone else. → [docs/30-understanding-layer.md](docs/30-understanding-layer.md)

![Answers from people who do not know what they feel](sim/results/fig12_answers.png)

### One reading, many ways to see it: lenses, goals and sharing

The reading stays the same. What the person chooses around it changes:

- **Lens, how it is said:** science (signals and numbers), feeling (words, body, weather), cards or zodiac.
  Every answer, in any lens, maps back to the same choice, so the engine learns the same thing.
- **Cards and stars as people already read them:** the Waite-Smith tarot, with its suits, elements, reversals and
  spreads. The card is chosen by the reading and the feeling the person confirmed (worried is the Nine of Swords,
  sad the Five of Cups), and each card asks a reflective question. Astrology speaks in elements, modalities and the
  moon sign, always beside the person's **data element**: people who know their sign describe themselves more
  like it, so their data has the last word.
- **One loop:** every reading says what it rests on ("your voice and your heart rate"), "not me" is one tap away,
  and answers given in a symbolic lens are weighed by how far they can be trusted in that lens. Even with 30% of
  answers pulled toward the symbol, the reading loses under 3 points.
- **Goal, what they want:** understand themselves, live with less stress, keep an eye on how they are, or make the
  most of challenges. The goal decides what is switched on: the understanding layer, the question "is it pushing
  you or holding you back?" (elite athletes read the same arousal as helpful), and, before a challenge,
  high-energy tension offered as fuel instead of calm (Brooks 2014; Yeager et al., Nature 2022).
- **Sharing, how much they give:** from readings only to two questions a day. This alone sets how many questions
  are asked.

The weekly overview is a score and a memory, not a judgement: how much was pleasant, how much energy, how many
feelings were named and how evenly mixed (emodiversity, which predicts health even when the mix includes sadness),
how the person came back, and what the week held in their own situations. The person sets the direction; the
system never decides what a good feeling is. On the 462 real
profiles, a question every other day already lifts the reading from 0.58 to 0.68. With the goal "understand
myself", tense/low confusion falls from 0.37 to 0.27 as the person shares more. → [docs/31-lenses-goals-and-sharing.md](docs/31-lenses-goals-and-sharing.md)

![Sharing and goal](sim/results/fig13_sharing.png)

### The app, and Calm now

Nine screens: today's reading in the chosen lens with what it rests on and "not me", a question in the lens, the
week as three cards, setup (goal, own words for the direction, lens, sharing, hours, the person to call), when the
app reaches you, before a challenge, and when hard days last. A **Calm now** button sits on every screen: one tap
starts a breathing pacer at the person's learned rhythm, or a slow heartbeat on the wrist below their heart rate,
with no reading, no cap and no hold-out. Pressing it often suggests calling someone. → [docs/32-the-app.md](docs/32-the-app.md)

### Two layers of care: keeping an eye, and going deeper

Apps for depression help people with symptoms far more than anyone (g = 0.52 vs 0.21 across 176 trials). So the
app has two layers on one knowledge graph of concerns, processes, techniques, programmes and checks.
**Layer 1** gives everyone the light form of each technique (name it, Calm now, a tip when awake at night, one
small action, Drafts, the week). **Layer 2** is for people who know they have a problem or want to look at one:
they flag sleep, low mood, worry, social anxiety, panic or stress; a short validated check confirms each flag;
problems that share causes are treated together (sleep first when sleep and low mood go together), problems that
do not are separate tracks (social anxiety apart from sleep); at most two programmes at once, a review every two
weeks, a person when there is no progress by week 6, and any sign of risk goes to people. In a 12-week
simulation built from published effects (it reproduces its four calibration targets), flags beat one generic
programme (0.53 vs 0.45 on the worst problem, 0.73 vs 0.59 with three or more), the planner loses fewer people
than every programme at once (19% vs 25% with three or more), and adding the problems the reading suggests gives
the most (0.56; 0.77 with three or more). The graph's order alone adds little: its value is in coverage, the
sleep-first rule and structure. → [docs/33-two-layers-of-care.md](docs/33-two-layers-of-care.md)

![Two layers of care](sim/results/fig14_care.png)

### Small steps first

A person who flags three problems does not get three programmes. Like training for a marathon, Layer 2 starts with
one small step that already helps (a fixed wake-up time, one small thing that used to feel good, a 10-minute walk),
written as an if-then sentence, and offers the next only when the current steps happen on 3 days in 7 for two
weeks. Each step starts at a third of its effort; the week's total grows by at most 30%; at most three steps; a step
that has become a habit leaves the list; a step that lapses is paused without blame; and the app stops offering when
what is left would add little. Steps the bracelet can see (the wake-up time, a walk, a breathing session) are
confirmed without asking, so the weekly question covers only the rest. The engine is the same for one problem or many: what changes is the first step (a
keystone, the fixed wake-up time, for 71% of people with three or more problems). In a one-year simulation, with one
problem small steps first gives more at every horizon from 90 days (0.72 vs 0.47 SD at one year); with three or
more it keeps far more people (87% vs 47% at 90 days), gives less in the first three months and the most at one year
(1.04 vs 0.96). How much rests on how much small steps carry is shown, and is the first thing to measure.
→ [docs/34-small-steps-first.md](docs/34-small-steps-first.md)

![Small steps first](sim/results/fig15_ladder.png)

### What the body can say, and one tap that answers many questions

Can the bracelet read cortisol or oxytocin, and so tell directly whether a moment is stressful or happy? The
research says no to oxytocin (not even blood or saliva values are reliable markers) and no to cortisol as a value
(the wrist sees the fast sympathetic response; cortisol is the slow axis, with a 20–30 minute lag and a strong
daily rhythm). Emotions have no body fingerprint either. What the body does say, against the person's own norms, is
**how activated**, **how recovered**, and **how much load** they carry over hours and nights. A state map turns that
into the four states: it starts from what most bodies do and learns each person's own map from their answers. In
simulation, activation is read right 81% of the time and pleasantness 72%, as the meta-analyses predict; four states
62% after four weeks. The load tracks cortisol beyond the daily rhythm only in part (r of about 0.3), so hormones stay
a research sub-study with saliva anchors and are never shown as values. Answers can be pictures: tap the figure that
looks like you now, in any lens. For people who find it hard to say, the app can mirror: "your body looks like the
moments you picked *tense*. Is it like that?"
→ [docs/35-what-the-body-can-say.md](docs/35-what-the-body-can-say.md)

Every open question (the state now, a step done, contact, sleep, whether a check score is above its cut-off) is
treated as a doubt, and every way of asking as something that can settle several doubts at once. The bracelet
answers first; then the app picks what settles most per second:

* one tap on a 3 × 3 mood field gives pleasure, activation, intensity and a label;
* a one-second "like this?" when the map is sure;
* one evening card already filled in, where the person only fixes what is wrong;
* an adaptive check that starts from the daily taps and stops when the decision is clear.

In simulation this takes a third of the time (59 vs 191 seconds a week), labels twice as many moments and asks 3.3
check items instead of 9, with the same or better decisions.
→ [docs/36-one-tap-many-answers.md](docs/36-one-tap-many-answers.md)

### Clinically inspired, open to everyone

The techniques come from clinical research; the clinic stays out. Anyone can choose a path (Sleep more deeply,
Find your spark again, Quiet a busy mind, Feel easier with people, Ride the waves, Carry less stress), each built on
a tested technique in its everyday form. Validated questionnaires become optional reflections that order paths and
show progress, never gates. When a reflection is high, or a path does not help in six weeks, the app says that
talking to a professional could help; signs of risk go to a person first. Two full clinical techniques stay with
professionals. In simulation the open way in reaches 88% of people with a problem instead of 80%, with the same
gain for those reached and a small, cheap gain for the curious. No diagnosis, no treatment claim.
→ [docs/37-clinically-inspired-open-to-all.md](docs/37-clinically-inspired-open-to-all.md)

### One loop from inputs to outputs

The parts above meet in one place, `Companion`, in the order a day runs. Every input (words, voice, face, body,
answers, Calm now, chosen paths, a sign of risk) is checked once at the door: probabilities renormalised, body values
outside plausible ranges treated as missing, never clipped, and each fix reported. Then the body is read against the
engine's own baseline, the reading is said in the person's lens, the wrist gets a pulse, an offer or nothing with its
reason, and light offers fit the moment. In the evening, one card asks only what the bracelet could not see, and the
readings point to paths, offered, never assigned. A sign of risk stops everything until a person clears it.
→ [docs/38-one-loop-from-inputs-to-outputs.md](docs/38-one-loop-from-inputs-to-outputs.md)

### The voice channel in PyTorch, on real voice

A head on a frozen open speech model (emotion2vec+, WavLM, wav2vec 2.0) gives the engine exactly the two fields it
reads from a voice note: calibrated probabilities over the four states and the point the voice signature reads. It
learns the person with a few numbers on the phone (an adapter kept only if it helps on answers it did not see), and
never changes the shared model. Its linear form reproduces E31's head exactly; the network is used only when it
reads held-out speakers better. Measured on **real recordings** (RAVDESS, 24 actors, leave one actor out):

* **On weak features the personal layer clearly helps.** With MFCCs, balanced accuracy goes 0.52 → 0.59 with the
  personal baseline and 0.65 with 16 answers.
* **The engine is right more often when it speaks.** On the clean control (the original emotion2vec, which never
  saw RAVDESS) it goes from 0.73 to 0.89, and log-loss falls from 0.91 to 0.55. With emotion2vec+ it goes from
  0.95 to 0.97 (0.98 with the person's answers); with MFCCs from 0.62 to 0.80.
* **The baseline holds the reading up in noise.** At 5 dB SNR, 0.75 against 0.66.
* **Fine-tuning the speech transformer's top blocks** (E70: 14 million parameters on a CPU, cached frozen prefix),
  on the clean control, is the best route *together with* the personal baseline: 0.768 against 0.743. Without the
  baseline it is worse (0.638 against 0.674), because 18 actors teach their voices as much as their feelings.

A production training loop is included: datasets read from disk, mixed precision, exact resume, multi-GPU with
`torchrun`, a record of every run, and ONNX export for the phone.
→ [docs/39-voice-channel-in-pytorch.md](docs/39-voice-channel-in-pytorch.md), [docs/40-training-infrastructure.md](docs/40-training-infrastructure.md)

![What the body can say, and one tap, many answers](sim/results/fig16_body_and_asking.png)

### Tuning the pulse to each person

Products that calm with vibration are triggered on demand (doppel, TouchPoints, Apollo) or automatically against a
personal threshold (NightWare, FDA-authorised for PTSD nightmares; Lief). SOUL-Calibrate keeps both, with the
reading as the automatic trigger. The heartbeat is tied to the heart rate right now (80%, never above 90%), because
a heartbeat faster than one's own raises anxiety and a fixed 60 a minute is sometimes faster; the breathing pacer
learns the person's resonance rate (between 4.5 and 7 a minute). In a synthetic check with effects taken from the
literature, the live-heart-rate heartbeat beats a fixed one (0.72 vs 0.53) and learned breathing reaches 0.81 after
a few weeks (0.71 at a fixed 6 a minute). → [docs/27-voice-and-vibration.md](docs/27-voice-and-vibration.md)

## 5. Code Nightlet can run: `engine/soulcal`

A small Python package (numpy only). It takes what the device and app already produce (facial, speech and text
model outputs; heart rate, HRV, skin temperature, movement) and returns speak / ask / quiet for every reading.
It learns from answers and one-tap corrections, flags when words and expression disagree, and keeps its state
in a JSON file on the phone.

| Module | What it does | Docs |
| --- | --- | --- |
| `engine.SoulEngine` | baseline, fusion, situation memory, conformal decision, question budget, answers, corrections, notes | [22](docs/22-engine.md) |
| `bench.soul_bench` | SOUL-Bench ladder B0–B6 on any readings with self-reports: in-house and partner models compared the same way | [08](docs/08-evaluation-soul-bench.md) |
| `patterns` | personal pattern graph (context, body, expression, astrology) with false-discovery correction and replication | [22](docs/22-engine.md) |
| `detail.level_of_detail` | shows a main state until the fine one is sure, on top of any model with finer labels | [25](docs/25-coarse-to-fine-and-archetypes.md) |
| `archetypes` | prototype: archetypes from a consenting cohort, new people matched after 4 days | [25](docs/25-coarse-to-fine-and-archetypes.md) |
| `support.SupportPolicy` | when and how the bracelet pulses; held-out moments; rhythm, live-heart-rate heartbeat and resonance breathing learned per person | [26](docs/26-when-to-pulse.md), [27](docs/27-voice-and-vibration.md) |
| `channels_sim`, `haptics_sim` | synthetic checks: voice, words, face and body; voice check-ins; tuning the pulse | [27](docs/27-voice-and-vibration.md) |
| `traditions` | the tarot (Waite-Smith: suits, elements, reversals, spreads, a card for each confirmed feeling) and astrology (elements, modalities, sun and moon) as their audience reads them; the sign beside the person's data element | [31](docs/31-lenses-goals-and-sharing.md) |
| `lens_session` | the loop joined: engine reading, lens, why it rests on, answers weighed per lens, "not me" | [31](docs/31-lenses-goals-and-sharing.md) |
| `care` | the care graph (concerns, processes, techniques, programmes, checks); Layer-1 light offers; the Layer-2 planner (flags, checks, clusters, leverage, at most two at once, review every two weeks, risk to people) | [33](docs/33-two-layers-of-care.md) |
| `care_sim` | 12 weeks, six designs of care, calibrated on published effects; ablations, sleep first vs mood first, sensitivity | [33](docs/33-two-layers-of-care.md) |
| `care_ladder` | small steps first: eight tracks in three rungs, first step by help per effort, readiness, load ceiling, habits, pauses, "enough" | [34](docs/34-small-steps-first.md) |
| `care_ladder_sim` | one year, ladder vs programmes for one problem or many, at 60/90/120 days and one year; ablations and sensitivity | [34](docs/34-small-steps-first.md) |
| `body_states` | activation, recovery and body load against the person's norms; the four-state map (population, then personal); picture answers; the mirror; the cortisol anchor (research); what is not estimated | [35](docs/35-what-the-body-can-say.md) |
| `body_states_sim` | 28 days: states from the body, activation vs pleasantness, load vs cortisol, the mirror, answers a day, sensitivity | [35](docs/35-what-the-body-can-say.md) |
| `ingestion` | doubts and asks, the chooser (most settled per second), the mood field and its lenses, the adaptive check | [36](docs/36-one-tap-many-answers.md) |
| `ingestion_sim` | four weeks asked three ways: seconds, labels, facts known, check items and decisions; sensitivity | [36](docs/36-one-tap-many-answers.md) |
| `paths` | open paths anyone can choose, everyday forms of each technique, professional-only steps, optional reflections, signposting | [37](docs/37-clinically-inspired-open-to-all.md) |
| `companion` | the one loop: inputs checked at the door, body against the engine's baseline, reading, wrist, light offers, paths and small steps, the evening card, risk first | [38](docs/38-one-loop-from-inputs-to-outputs.md) |
| `paths_sim` | open vs gated way in: people reached, gain at 90 days and one year, cost for the curious | [37](docs/37-clinically-inspired-open-to-all.md) |
| `presentation` | one reading in four lenses (science, feeling, cards, zodiac), goals and sharing that calibrate the engine, the direction question and reappraisal before a challenge, the weekly overview as score and memory | [31](docs/31-lenses-goals-and-sharing.md) |
| `understanding` | understanding layer: need gate, granularity index, reflective prompts with an optional lens; for people who do not know what they feel, questions on what it is like, body first and answer reliability; checked on 462 people from open ESM data | [30](docs/30-understanding-layer.md) |
| `anchors.SignatureModel` | voice-and-body signatures from one fixed sentence: enrollment, daily anchor, tagged readings; what changes in the person | [29](docs/29-voice-signatures.md) |
| `schema`, `baseline`, `model`, `astro` | readings and profiles (CSV in and out; `clean_reading` and `read_csv_checked` check every input), the rolling personal baseline, the per-user head, the optional astrology layer | [22](docs/22-engine.md) |
| `synthetic`, `run`, `support_sim`, `anchors_sim`, `understanding_sim` | synthetic people and the demos behind DEMO, SUPPORT, ANCHORS and the understanding layer | [22](docs/22-engine.md), [26](docs/26-when-to-pulse.md), [29](docs/29-voice-signatures.md), [30](docs/30-understanding-layer.md) |

| Engine demo, 20 synthetic people | Accuracy, week 6 | Accuracy when speaking |
| --- | --- | --- |
| Today: generic reading | 0.57 | 0.68 |
| Personal baseline only | 0.63 | 0.87 |
| Engine (baseline + questions + corrections + memory) | **0.77** | **0.94** |

```python
from soulcal import SoulEngine, Profile, Reading
eng = SoulEngine(Profile("user-42"))
d = eng.observe(Reading("user-42", ts, face=face_probs, voice=voice_probs, text=text_probs,
                        heart_rate=71, hrv_rmssd=38))
if d.action == "ask":
    show_question(d.options)                 # e.g. ["tense", "tired"]
eng.answer(d.reading_index, "tense")
eng.save("user-42.json")                     # stays on the device
```

Full outputs: [DEMO](engine/examples/demo_out/DEMO.md) · [PATTERNS](engine/examples/demo_out/PATTERNS.md) ·
[ARCHETYPES](engine/examples/demo_out/ARCHETYPES.md) · [SUPPORT](engine/examples/demo_out/SUPPORT.md) ·
[CHANNELS](engine/examples/demo_out/CHANNELS.md) · [HAPTICS](engine/examples/demo_out/HAPTICS.md) ·
[ANCHORS](engine/examples/demo_out/ANCHORS.md) · [CARE](engine/examples/demo_out/CARE.md) ·
[LADDER](engine/examples/demo_out/LADDER.md) · [BODY](engine/examples/demo_out/BODY.md) ·
[ASKING](engine/examples/demo_out/ASKING.md) · [OPEN](engine/examples/demo_out/OPEN.md) · [DAY](engine/examples/demo_out/DAY.md) · [LENSES](engine/examples/demo_out/LENSES.md) ·
[UNDERSTANDING](engine/examples/demo_out/UNDERSTANDING.md).
→ [docs/22-engine.md](docs/22-engine.md)

## 6. How it is evaluated and tested

- **SOUL-Bench:** one harness for in-house and partner models, with the user's answers as ground truth, people
  kept apart between training and test, and a ladder of baselines. → [docs/08](docs/08-evaluation-soul-bench.md)
- **Private cohort pilot:** a consented group's answers improve readings for users who are never asked. → [docs/19](docs/19-private-cohort-pilot.md)
- **Clinical methods** for timing and testing: just-in-time adaptive interventions, micro-randomised trials,
  outcome monitoring, HRV biofeedback, alarm fatigue. → [docs/12](docs/12-clinical-practices.md)
- **Reading audit:** the language model writes the reading but never decides it. → [docs/14](docs/14-reading-audit.md)
- **Privacy and regulation:** personal learning on the device, shared training only with separate consent;
  emotion recognition is high-risk under the EU AI Act. → [docs/09](docs/09-privacy-and-regulation.md)
- **Experiment plan:** E1–E72, each with what would prove it wrong. → [docs/16](docs/16-experiments.md)

## 7. What is not done yet

- **Real data.** Everything is synthetic, except the profiles behind the understanding layer (462 real people, open data). The first experiment on real audio (E31) is written and tested on
  generated audio, signatures included (RAVDESS actors read the same sentences in every emotion); it needs a machine
with internet to download emotion2vec+ and RAVDESS: `realvoice/`.
- **The pulse's effect.** It is assumed in the checks; it has to be measured on a consenting cohort (E32), with
  voice check-ins (E33) and the tuning of the rhythm (E34); signatures and whether seeing them helps (E35, E36); the understanding layer (E37–E40), people who do not know what they feel (E41–E43), and lenses, goals, reappraisal, the mirror and explanations (E44–E48), the two layers of care: flags, burden, sleep first, suggestions, prevention and benchmarks (E49–E54), small steps: what small rungs carry, ladder vs programmes, the keystone and offered steps (E55–E58), what the body can say: load vs saliva and hair cortisol, activation vs pleasantness, the mirror (E59–E62), and asking: the mood field, the evening card's default bias, the adaptive check and doubts settled per second (E63–E66), the open way in and signposting (E67–E68), the voice channel in PyTorch (E69–E70) and its robustness (E71), and coverage when only some readings are checked (E72: simulated, the current rule errs on the safe side and goes quieter for people who correct more; docs/41).
- **Still on paper:** the enrollment screens in the app (the logic is in `anchors.py`), the reading audit batteries, the cohort pilot, the
  micro-randomised trials, support for "low", and an engine with more than four states (`detail.py` works on top).

## 8. How the ideas connect: knowledge graph

The project was mapped with [Graphify](https://pypi.org/project/graphifyy/) after every step: 2,689 concepts and
7,412 links across documents and code, grouped into areas. Read left to right: where an idea comes from
(evidence), how it becomes part of the loop, the two layers of care built on it, how it is evaluated, and where it
is built in code. Each circle is an
area, each line the links between two areas (thicker = more); every area's two strongest links are drawn, so none is
left without a line, and arcs on the left of a column join areas of the same group.

![How the project's ideas connect](graph/overview.png)

Each round of the graph pointed at the next fix: active questions turned out to be the bridge of the whole system
(so answer rate is the first metric); the situation memory and the personal head were joined; the coarse-to-fine
question and the glucose-monitor idea got code and a test; the pulse and then voice and vibration became among the most
connected documents, because they are where the reading, the budget and the evaluation meet; the voice-and-body signature moved from beside the engine to one of its bridges (docs/29: 100 links into 20 areas);
the understanding layer joined 19 areas (docs/30), with its own area for people who do not know what they feel; the lenses, goals and sharing (docs/31) added two areas; in the last round the symbolic lenses merged with the reflection layer and its guardrails that were there from the start, and sharing with the question budget, so the lenses were joined to the engine instead of built beside it. The latest round added the two layers of care as their own column: the care graph (concerns, processes, programmes, checks) is linked to affect labelling, HRV biofeedback and Calm now, the weekly overview, the bridge to people, outcome monitoring and micro-randomised trials that were already in the project; the graph showed that nothing joined the reading to the care planner, so `care.suggest_from_readings` now turns the engine's own readings, nights and Calm now presses into problems to *ask* about. Round 17 found docs/37 as six islands and the engine's code as four separate pieces; `companion.py` now joins them in the order of a day, with every input checked at the door (docs/38). Round 18 placed the PyTorch voice channel where the graph shows voice enters the engine, two fields of a reading, and passed the signature's population to the engine (docs/39); round 19 added real voice and the training loop (docs/40). **Open the interactive map
[`graph/map.html`](graph/map.html)** (works offline) to follow any concept to its sources and its code.
→ [graph/README.md](graph/README.md), [graph/GRAPH_REPORT.md](graph/GRAPH_REPORT.md)

## Repository map

| Path | What it holds |
| --- | --- |
| `docs/00`–`docs/29` | one module per component, each ending with a **Check** |
| `docs/references.md` | every source, grouped by module |
| `sim/` | simulation code, tests, results and figures |
| `engine/` | the `soulcal` package: engine, command line, demo outputs and tests |
| `realvoice/` | E31, the first check on real voice; `voicehead/`, the voice channel in PyTorch with its training loop (E69–E71); `real_results/`, the reports on RAVDESS |
| `graph/` | knowledge graph: overview image, interactive map, report and data |
| `AUTHORS.md` | authorship and original contributions |

### Documents

| | | |
| --- | --- | --- |
| [00 Problem](docs/00-problem.md) | [09 Privacy and regulation](docs/09-privacy-and-regulation.md) | [18 Simulation](docs/18-simulation.md) |
| [01 Architecture](docs/01-architecture.md) | [10 Risks](docs/10-risks.md) | [19 Private cohort pilot](docs/19-private-cohort-pilot.md) |
| [02 Enrollment](docs/02-enrollment.md) | [11 Analogous systems](docs/11-analogous-systems.md) | [20 Recurring situations](docs/20-recurring-situations.md) |
| [03 Session anchor](docs/03-session-anchor.md) | [12 Clinical practice](docs/12-clinical-practices.md) | [21 Words vs face](docs/21-text-face-incongruence.md) |
| [04 Rolling baseline](docs/04-rolling-baseline.md) | [13 Ideas from prior work](docs/13-ideas-from-prior-work.md) | [22 Engine](docs/22-engine.md) |
| [05 Active questions](docs/05-active-questions.md) | [14 Reading audit](docs/14-reading-audit.md) | [23 Question budget](docs/23-question-budget.md) |
| [06 Personal model](docs/06-personal-model.md) | [15 Labels and consent](docs/15-labels-and-consent.md) | [24 What precise means](docs/24-what-precise-means.md) |
| [07 Fusion](docs/07-fusion.md) | [16 Experiment plan](docs/16-experiments.md) | [25 Coarse to fine and archetypes](docs/25-coarse-to-fine-and-archetypes.md) |
| [08 SOUL-Bench](docs/08-evaluation-soul-bench.md) | [17 Roadmap and governance](docs/17-roadmap-and-governance.md) | [26 When to pulse](docs/26-when-to-pulse.md) |
| | | [27 Voice and vibration](docs/27-voice-and-vibration.md) |
| | | [28 Speech front end](docs/28-speech-front-end.md) |
| | | [29 Voice signatures](docs/29-voice-signatures.md) |
| | | [30 Understanding layer](docs/30-understanding-layer.md) |
| | | [31 Lenses, goals and sharing](docs/31-lenses-goals-and-sharing.md) |
| | | [32 The app](docs/32-the-app.md) |
| | | [33 Two layers of care](docs/33-two-layers-of-care.md) |
| | | [34 Small steps first](docs/34-small-steps-first.md) |
| | | [35 What the body can say](docs/35-what-the-body-can-say.md) |
| | | [36 One tap, many answers](docs/36-one-tap-many-answers.md) |
| | | [37 Clinically inspired, open to everyone](docs/37-clinically-inspired-open-to-all.md) |
| | | [38 One loop from inputs to outputs](docs/38-one-loop-from-inputs-to-outputs.md) |
| | | [39 The voice channel in PyTorch](docs/39-voice-channel-in-pytorch.md) |
| | | [40 Training at scale and fine-tuning a speech transformer](docs/40-training-infrastructure.md) |
| | | [41 Selective feedback: is the promised coverage kept?](docs/41-selective-feedback.md) |

Start with `docs/00-problem.md`, then follow the links, or start from the map.

## Quick start

```bash
cd sim
pip install -r requirements.txt
python -m pytest -q tests                           # 17 tests
python run_simulation.py --seeds 5 --out results    # first simulation
python run_situations.py --seeds 5 --out results    # recurring situations
python run_budget.py --seeds 5 --out results        # question budget, timing, spreading
python run_speed.py --seeds 5 --out results         # personalization speed
python run_user_control.py --seeds 5 --out results  # chosen hours, free notes, consensus memory
python run_states.py --seeds 5 --out results        # four vs eight states
python run_progressive.py --seeds 5 --out results   # coarse to fine
cd ../engine
python -m pytest -q tests                           # 101 tests
python -m soulcal demo --out examples/demo_out      # today vs the engine
python -m soulcal archetypes --out examples/demo_out
python -m soulcal support --out examples/demo_out   # when the bracelet pulses
python -m soulcal channels --out examples/demo_out  # voice, words, face and body
python -m soulcal haptics --out examples/demo_out   # tuning the pulse
python -m soulcal anchors --out examples/demo_out   # voice-and-body signatures, alone and in the engine
python -m soulcal understanding --out examples/demo_out   # the understanding layer and the answers, 462 people from open data
python -m soulcal lenses --out examples/demo_out   # one reading in four lenses, goals, sharing, the weekly overview
python -m soulcal care --out examples/demo_out     # two layers of care: the care graph, a plan, the 12-week simulation
python -m soulcal open --out examples/demo_out     # open paths vs a gated check (docs/37)
python -m soulcal day --out examples/demo_out      # one loop: a day traced from inputs to outputs (docs/38)
python -m soulcal feedback --out examples/demo_out # selective feedback: is the promised coverage kept? (docs/41, E72)
python -m soulcal bench --readings my.csv           # SOUL-Bench on your own readings
cd ../sim && python plot_support.py && python plot_channels.py && python plot_anchors.py && python plot_understanding.py ../engine/soulcal/data/esm_profiles.json ../engine/examples/demo_out/understanding.json results/fig11_understanding_layer.png
python plot_answers.py ../engine/examples/demo_out/understanding.json results/fig12_answers.png
python plot_sharing.py ../engine/examples/demo_out/lenses.json results/fig13_sharing.png
python plot_care.py ../engine/examples/demo_out/care.json results/fig14_care.png   # figures 8-14
cd .. && python -m pytest -q realvoice/tests            # E31 protocol, no download
python realvoice/e31_real_voice.py --data path/to/RAVDESS --encoder emotion2vec   # E31 on real voice
python realvoice/e69_voicehead.py --data path/to/RAVDESS --encoder emotion2vec   # E69: the PyTorch voice channel
python realvoice/e69_voicehead.py --synthetic                                     # E69 without downloads
python realvoice/e70_finetune_emotion2vec.py --data path/to/RAVDESS --model path/to/emotion2vec_plus_base   # E70
python realvoice/e71_robustness.py --data path/to/RAVDESS --model path/to/emotion2vec_plus_base           # E71
python graph/build_overview.py                      # graph overview image
python scripts/check.py --fast                      # every test suite and the linter in one go (drop --fast to include realvoice)
```

## Author and license

© 2026 Emanuele De Bernardis. Released under the MIT License: free to use, modify and build on, keeping the
copyright notice. See [AUTHORS.md](AUTHORS.md) for the original contributions and [CITATION.cff](CITATION.cff) to cite this work.
