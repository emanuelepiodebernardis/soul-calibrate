# 16 — Experiment plan: where it works and where it does not

Author: Emanuele De Bernardis · Module: Experiments · Verifies: [[08-evaluation-soul-bench]] · Covers the risks of: [[10-risks]]

Each experiment states the result that would prove the idea wrong. E11–E18 close the gaps found by the knowledge graph and the clinical review.

| # | Experiment | Data | Hypothesis | Result that refutes it |
| --- | --- | --- | --- | --- |
| E1 | Person normalisation vs none | CREMA-D (by actor), WESAD | centring on the person raises within-person metrics | no gain with person-wise splits |
| E2 | Answers → accuracy curve | WESAD, then team data | 10–20 answers beat the generic model | hundreds of answers needed |
| E3 | Simulated active questions | WESAD / team data with known labels | uncertainty + context save questions vs random | no saving vs random (as in our simulation, [[18-simulation]]) |
| E4 | Conformal set as options | MSP-Podcast / CREMA-D | 90% coverage with sets of 2–3 states | sets too large to be questions |
| E5 | Session anchor | team data | deviation from the anchor correlates with self-report better than raw features | no difference |
| E6 | Voice vs words per person | team data | for some users voice adds information | voice adds nothing for anyone |
| E7 | Reactivity | consented cohort, 4 weeks | a question budget limits the drop in positive affect | same drop with and without budget |
| E8 | Calming effect of the question | cohort, A/B | choosing between two labels lowers reported activation afterwards | no effect |
| E9 | Drift | longitudinal data | the rolling baseline keeps performance over time | same decline as a fixed baseline |
| E10 | Face | opt-in cohort | the face adds over voice and words | no gain → drop the face |
| E11 | Leading questions | cohort, A/B | option order and number do not change answers beyond chance | answers follow the first option |
| E12 | Selection bias | cohort | anomaly-only questions miss "ordinary" states; adding 5–10% random questions fixes it | no difference |
| E13 | Physiological confounders | team data with accelerometer and context | excluding movement removes false "stress" readings | no change in false readings |
| E14 | Person leakage | all labelled data | random splits overstate accuracy vs person-and-time splits | no gap |
| E15 | Micro-randomised question trial | cohort | asking (vs not) improves self-rated calm 10 minutes later | no proximal effect |
| E16 | Micro-randomised haptic pulse | cohort with bracelet | a paced pulse raises HRV during the pulse | no HRV change |
| E17 | Reading audit | generated readings | readings pass the batteries of [[14-reading-audit]] | any battery fails |
| E18 | Martingale drift trigger | longitudinal data with known changes | the trigger fires after real changes and rarely otherwise | missed changes or frequent false triggers |
| E19 | Cohort transfer | private cohort + new users | cohort answers improve readings for users who are never asked | no gain for new users ([[19-private-cohort-pilot]]) |
| E20 | Recurring situations | cohort, calibration week | after one answer, later readings of the same situation improve vs a micro-randomised no-question control | no gain on the same situation ([[20-recurring-situations]]) |
| E21 | Words vs expression | public multimodal sets + cohort | incongruent moments are where generic models fail and where one question gains most | no gap between congruent and incongruent moments ([[21-text-face-incongruence]]) |
| E22 | Coverage after personalization | cohort | per-user coverage stays near 90% with adaptive conformal thresholds | coverage below 85% for many users ([[20-recurring-situations]]) |
| E23 | Life change | cohort, follow-up | one-tap corrections recover changed situations faster without hurting the others | no faster recovery ([[20-recurring-situations]]) |
| E24 | Personalization speed | cohort, randomised presets | Light, Standard and Fast reach the same accuracy, Fast sooner | no difference in speed, or a lower ceiling for Light ([[23-question-budget]]) |
| E25 | Burden by preset | cohort | answer rate and drop-out stay acceptable for Standard and Fast | drop-out rises sharply with the budget ([[23-question-budget]]) |
| E26 | Free notes | cohort | notes replace questions at the same accuracy | notes add nothing ([[23-question-budget]]) |
| E27 | Four vs eight states | cohort | agreement with self-report stays useful with eight states, and wrong readings are mostly neighbours | no gain from the finer vocabulary ([[24-what-precise-means]]) |
| E28 | Answers needed by granularity | cohort | eight states need about 50% more answers with wide questions | eight states never reach the four-state level ([[24-what-precise-means]]) |
| E29 | Level of detail per reading | cohort | showing the main state until the fine one is sure keeps readings right from the first days without slowing learning | no gain in early shown precision ([[25-coarse-to-fine-and-archetypes]]) |
| E30 | Archetypes | cohort, new users | matching a new person to an archetype beats one head pooled over the cohort in the first week (synthetic: the pooled head already gives +3 to +5 points, archetypes add nothing) | no gain over the pooled head, or worse for people who fit no archetype ([[25-coarse-to-fine-and-archetypes]]) |
| E31 | First check on real voice | RAVDESS (24 speakers) or any labeled multi-speaker set; emotion2vec+ front end; `realvoice/e31_real_voice.py`, ready to run | the personal baseline and a few answers per speaker beat the generic head and the zero-shot scores, on held-out recordings of each speaker | no gain over the generic head on real audio ([[28-speech-front-end]]) |
| E32 | When to pulse | cohort, micro-randomised | pulses at moments the engine is sure are tense improve HRV and heart-rate recovery and "did it help?" over held-out moments, with fewer false pulses than pulses triggered by the body alone | no recovery gain, or people turn pulses off ([[26-when-to-pulse]]) |
| E33 | Voice check-in | cohort | at body-only moments with an aroused body, an invited 5-second voice note raises the tense moments the pulse can reach without feeling intrusive | low response, or invitations felt as intrusive ([[27-voice-and-vibration]]) |
| E34 | Tuning the pulse | cohort, micro-randomised | a heartbeat tied to the live heart rate beats a fixed rate, and learned resonance breathing beats 6 a minute, on HRV and heart-rate recovery | no difference in recovery ([[27-voice-and-vibration]]) |
| E35 | Voice-and-body signatures | cohort | baseline, daily anchor and 1–2 tagged readings per state each improve accuracy on free voice notes | no gain from tagged readings, or people do not make them ([[29-voice-signatures]]) |
| E36 | Seeing one's own signature | cohort, randomised | showing the person their own voice-and-body difference improves emotional awareness after four weeks | no difference in self-report or interoceptive measures ([[29-voice-signatures]]) |
| E37 | Lens vs neutral prompts | cohort, micro-randomised | a symbolic lens (weather, seasons, astrology) raises the answer rate and the finesse of the words chosen | no difference, or worse answers with the lens ([[30-understanding-layer]]) |
| E38 | Granularity grows | cohort, people starting low | the granularity index and emotion differentiation rise over 8 weeks | no change against self-monitoring only ([[30-understanding-layer]]) |
| E39 | Body mirror | cohort, sham-controlled | a heartbeat-synchronised pulse at hard moments lowers disturbance and speeds recovery | no difference from a delayed (sham) pulse ([[30-understanding-layer]]) |
| E40 | Towards people | cohort | after a bridge prompt, contact with someone within 48 hours rises while daily time in the app stays flat | time in the app rises, contact does not ([[30-understanding-layer]]) |
| E41 | What it is like vs its name | cohort, micro-randomised, low differentiation | asking pleasant/energy instead of the name raises agreement with the reading | no difference ([[30-understanding-layer]]) |
| E42 | Body first | cohort, sham-controlled | showing one's signal before the question raises answer agreement and heartbeat-counting accuracy | no difference from sham ([[30-understanding-layer]]) |
| E43 | Awareness over time | cohort, high alexithymia | TAS-20 falls and differentiation rises over 16 weeks | no change against self-monitoring only ([[30-understanding-layer]]) |
| E44 | Reappraisal before a challenge | cohort, micro-randomised | the "fuel" message before a challenge improves how it went and raises the share of "pushing" | no difference from the calming message ([[31-lenses-goals-and-sharing]]) |
| E45 | Lens and answers | cohort, randomised starting lens | a chosen lens raises answer rate and lowers "not sure" and tense/low confusion | no difference ([[31-lenses-goals-and-sharing]]) |
| E46 | Goal and sharing | cohort | the "understand" goal at equal sharing lowers confusion; people who share little stay | no difference by goal, or people who share little stop ([[31-lenses-goals-and-sharing]]) |
| E47 | The mirror | cohort, randomised | showing the data element beside the sign stops self-descriptions drifting toward the sign | no drift with the sign alone, or drift even with the mirror ([[31-lenses-goals-and-sharing]]) |
| E48 | Why and not me | cohort, randomised | "this rests on…" raises trust that the reading makes sense, with a lower "not me" rate over time | no difference in trust or contest rate ([[31-lenses-goals-and-sharing]]) |
| E49 | Do people flag their real problems? | cohort, Layer 2 | flags agree with ISI, PHQ-9, GAD-7 and Mini-SPIN (sensitivity ≥ 0.7, false flags ≤ 0.1) | flags miss most problems the checks find ([[33-two-layers-of-care]]) |
| E50 | Burden of programmes at once | cohort, randomised one vs two at a time | engagement falls less than 35% with a second programme, and gains on the worst problem do not drop | completion collapses with two, or one at a time loses nothing ([[33-two-layers-of-care]]) |
| E51 | Sleep first or mood first | cohort with poor sleep and low mood, randomised order | sleep first improves both ISI and PHQ-9 at 12 weeks more than mood first | mood first is equal or better on PHQ-9 ([[33-two-layers-of-care]]) |
| E52 | The reading's suggestions | cohort | suggested problems are confirmed by the checks in most cases and people accept them | low precision, or people feel watched ([[33-two-layers-of-care]]) |
| E53 | Layer 1 below the threshold | cohort, 6 months | light help lowers the share moving into Layer 2 and onsets on the checks | no difference from no Layer 1 ([[33-two-layers-of-care]]) |
| E54 | Layer 2 benchmark | cohort, randomised waiting arm | target problems improve by g ≈ 0.5 on the checks | g well below 0.3 ([[33-two-layers-of-care]]) |
| E55 | How much do small steps carry? | cohort, randomised: rungs 1–2 only vs full programme, 8 weeks | rungs 1–2 reach at least half the programme's gain on the check | well under a third ([[34-small-steps-first]]) |
| E56 | Ladder vs programmes | cohort with 2+ problems, randomised | engagement at 90 days at least 15 points higher, gain at 120 days not lower | lower gain at 120 days with no engagement benefit ([[34-small-steps-first]]) |
| E57 | The keystone | cohort with sleep plus mood or worry, randomised first step | a fixed wake-up time first improves PHQ-9 and GAD-7, not only ISI | it only helps sleep ([[34-small-steps-first]]) |
| E58 | Offered, not imposed | micro-randomised offers | offered steps are accepted and kept more than assigned ones; pauses do not lead to leaving | no difference, or pauses predict leaving ([[34-small-steps-first]]) |
| E59 | Does the body load track the slow axis? | 100 people, saliva cortisol 4 times a day on 2 days, twice; bracelet throughout | load predicts cortisol beyond the daily rhythm (partial r ≥ 0.2) | partial r near 0 ([[35-what-the-body-can-say]]) |
| E60 | Does the load track lasting stress? | hair cortisol at start and month 3 | load over 3 months correlates with hair cortisol change | no relation ([[35-what-the-body-can-say]]) |
| E61 | Activation vs pleasantness | 4 weeks of picture answers with the bracelet | activation read ≥ 0.75, pleasantness clearly lower, personal map beats population by week 4 | pleasantness read as well as activation ([[35-what-the-body-can-say]]) |
| E62 | The mirror | high alexithymia (TAS-20), randomised to mirror or not | answers more consistent, granularity up at 8 weeks, no rise in worry about the body | more worry, or answers copy the hint ([[35-what-the-body-can-say]]) |
| E63 | Mood field vs words | randomised, 4 weeks | answers more often, same agreement with PANAS-style items, no more drop-out | lower agreement, or unclear to people ([[36-one-tap-many-answers]]) |
| E64 | The evening card's default bias | micro-randomised: unseen lines blank vs pre-filled | wrong pre-filled lines not accepted more often | wrong lines accepted ([[36-one-tap-many-answers]]) |
| E65 | The adaptive check | full PHQ-9 / GAD-7 answered; adaptive rule replayed | same cut-off decision in ≥ 95% with half the items or fewer | decisions differ near the cut-off ([[36-one-tap-many-answers]]) |
| E66 | Doubts settled per second | log every ask and what it settled | chooser beats a fixed schedule on facts known per second, retention not lower | no difference ([[36-one-tap-many-answers]]) |
| E67 | Open vs gated way in | randomise the way in for new users | more people with a problem start and stay; gain not lower | the open way dilutes the help ([[37-clinically-inspired-open-to-all]]) |
| E68 | Signposting | log high reflections and what followed | more who need it contact a professional; retention not lower | signposting drives people away ([[37-clinically-inspired-open-to-all]]) |
| E69 | The voice channel in PyTorch vs E31's head, inside the engine | `realvoice/e69_voicehead.py` on RAVDESS, then everyday speech | higher right-when-speaking at the same or lower question rate; lower log-loss | E31's linear head is as good on real embeddings ([[39-voice-channel-in-pytorch]]) |
| E70 | Fine-tuning the top of the speech model vs the frozen encoder | `--backbone`, leave speakers out | higher balanced accuracy on unseen speakers, calibrated | the frozen encoder with the head is as good ([[39-voice-channel-in-pytorch]]) |
| E71 | Robustness of the voice channel | `realvoice/e71_robustness.py`: noise at 20/10/5 dB, ±10% speed, half clips, held-out actors | graceful degradation, calibration still honest | a modest change in recording conditions breaks it ([[40-training-infrastructure]]) |
| E72 | Is the promised coverage kept when only some readings are checked? | `python -m soulcal feedback`, then a cohort: a random 5% of spoken readings asked "was this right?" | per-person coverage within 0.88–0.92 whatever the person's correction habit; the engine does not go quieter for people who correct more | coverage depends on how often the person corrects ([[41-selective-feedback]]) |

## Before the interview (done)

A synthetic simulation of E1-like, E2-like, E3-like, E4-like, E9-like, E19-like and E20-like experiments. → [[18-simulation]]

## First 90 days

- Days 1–30: E1, E2, E4, E14 on public and team data; claims ledger in place.
- Days 31–60: E3, E5, E6, E13, E17; first partner model through the same harness.
- Days 61–90: private cohort pilot with E7, E8, E11, E12, E15, E16, E18, E19.
