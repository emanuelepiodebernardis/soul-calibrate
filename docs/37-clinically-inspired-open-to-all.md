# 37. Clinically inspired, open to everyone

Docs 33 to 36 borrowed a great deal from clinical practice: validated questionnaires, cut-offs, programmes named
after therapies. The borrowing was right. The framing went too far. Nightlet describes itself as a self-awareness
company: understanding oneself, not optimising or treating oneself. Its readings are estimates, the person is the
best source, and it is not a medical service. This document sets the direction for everything that follows:

> **Take the mechanisms from the clinic, not the clinic.** What the app offers is built on techniques that clinical
> research has tested, offered in their everyday form to anyone who wants them. People who live with a condition
> benefit too, because the techniques are the real ones. The app never diagnoses, never decides who deserves help,
> and never claims to treat.

The code is `engine/soulcal/paths.py` (open paths, everyday forms, signposting) and `engine/soulcal/paths_sim.py`.
`python -m soulcal open --out demo_out` writes `OPEN.md` and `open.json`.

## 1. What is taken from the clinic, and what is not

| Taken | Not taken |
| --- | --- |
| **Mechanisms**: why a steady wake-up time consolidates sleep, why small rewarding actions lift mood, why avoidance keeps fear alive, why slow breathing raises heart-rate variability | **Diagnosis**: no label, no "you have insomnia" |
| **Techniques in their everyday form**: stimulus control, activity scheduling, worry time, questioning a thought, gradual approach, paced breathing, naming a feeling | **Full clinical forms** that need supervision: sleep restriction and interoceptive exposure stay with professionals |
| **Measurement**: the same validated items (ISI, PHQ-9, GAD-7 and the others), as an optional reflection to see one's own progress | **Cut-offs as gates**: a score never decides who may start a path |
| **Order of help**: what research says helps most first (sleep often lifts mood, docs/33), what bridges several things | **Treatment claims**: no "programme", no "therapy", no promise of remission |
| **Safety practice**: a sign of risk goes to a person and a service first | **Referral as a verdict**: the app suggests talking to someone; it does not send anyone anywhere |

## 2. Anyone can choose a path

The way in is a choice, not a check. The app shows six paths, each with what it borrows from research:

| Path | For | Borrowed from |
| --- | --- | --- |
| Sleep more deeply | nights that restore you | CBT for insomnia: steady wake-up time, getting up when awake for long, a wind-down |
| Find your spark again | when things have lost a little taste | behavioural activation: small actions that used to feel good, planned and noticed |
| Quiet a busy mind | thoughts that keep going round | CBT for worry: worry time, Drafts for the night, questioning the thought |
| Feel easier with people | when others make you tense | exposure in small steps, at your own pace |
| Ride the waves | a wave of fear out of nowhere | learning that a wave peaks and passes |
| Carry less stress | when the load never quite lifts | paced breathing (HRV biofeedback), worry time, restoring actions |

The reading can *suggest* a path ("your nights have been short for two weeks; Sleep more deeply is here if you
want it"), never assign one. Inside each path the engine of docs/34 is unchanged: two small first steps to choose
from, a load ceiling, habits, pauses, "enough".

## 3. Reflections: optional, and they never gate

A reflection is a short validated questionnaire the person may take to see their own progress over weeks. It is
offered, never required. What it does:

* it orders the paths the person already chose (what weighs most comes first, after anything they pinned);
* it shows change over time, if the person wants to see it; the number itself only on request;
* when it is high, the app says gently that this is something professionals help with well, and how to find one.
  The path goes on.

What it does not do: it never removes a path, never blocks one, never labels the person.

## 4. Two techniques stay with professionals

Sleep restriction (in its full form) and interoceptive exposure work, and they can be hard or unsafe without
supervision. The app never runs them. It offers their gentle neighbours (stimulus control; learning that a wave
passes) and says that the stronger forms exist with a professional.

## 5. Signposting, not referral

| When | What the app says |
| --- | --- |
| a reflection is high | "What you describe is something professionals help with well. If you'd like, here is how to find one; your path stays here too." |
| six weeks on a path without change | "This hasn't moved much in six weeks. That happens. Want to try another way in, or talk it through with someone who does this for a living?" |
| a sign of risk | a person and a service, now; no path, no step, nothing else first |

## 6. Who it serves

Everyone. People without a problem who choose a path out of curiosity get a small, real gain and spend little
time: in the simulation below, 0.12 points at one year, about 28 minutes a week at three months and two by the
end of the year, once steps have become habits or ended with "enough". People
with a problem are reached *more*, because nobody has to pass a check first: 88% instead of 80%, and the gain on
what weighs most, counted over all people with a problem, is higher (0.72 against 0.66 at one year). For those
reached, the gain is the same (0.82), because the techniques are the same.

| Way in | Reached | Gain, all with a problem (90 d / 1 y) | Gain if reached (1 y) | Chose without the problem | Their gain (1 y) |
| --- | --- | --- | --- | --- | --- |
| gated by a check (docs/33) | 80% | 0.45 / 0.66 | 0.82 | 0 | – |
| open (this document) | 88% | 0.49 / 0.72 | 0.82 | 454 of 2,500 | 0.12 |

Synthetic people, the population of docs/33 and the small-steps engine of docs/34; not evidence about real people.
Assumptions: people with a problem choose its path as often as they would flag it (75%); people without choose a
topic now and then (8% per topic); the gated check has 85% sensitivity.

## 7. The boundary

Software whose intended purpose is to diagnose or treat is a medical device (EU MDR, Rule 11; MDCG 2019-11). The
claim here is understanding and everyday wellbeing: no diagnosis, no treatment, no score that decides care. A
partner who wants a certified clinical product can build one on the same engine; that would be a separate product
with its own claim. Emotion readings also carry the AI Act's transparency duty (Article 50) from August 2026.

## 8. Words

| Before (docs 33–36) | Now |
| --- | --- |
| Layer 2, programme, digital CBT for insomnia | a path: Sleep more deeply |
| flag a concern, confirm with a check | choose a path; the reading may suggest one |
| PHQ-9 above cut-off | a reflection, optional; high means "talking to someone could help" |
| step down / not on track / referral | "enough for now" / another way in / talking to someone |
| patients, symptoms, severity | people, what weighs most |

The engine names (`care.CONCERNS`, `care.plan`) stay as they are, so earlier results remain reproducible.

## 9. Experiments

| # | Question | How | Pass | Would prove it wrong |
| --- | --- | --- | --- | --- |
| E67 | Open vs gated way in | randomise the way in for new users | more people with a problem start and stay; no lower gain | the open way dilutes the help |
| E68 | Signposting | log high reflections and what followed | more people who need it contact a professional; path retention not lower | signposting drives people away |
