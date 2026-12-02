# Authors and contributions

**Emanuele De Bernardis** — author of this repository: concept, design, documentation, simulation code and
evaluation protocol. Contact: emanuelepio.debernardis@gmail.com · GitHub: [emanuelepiodebernardis](https://github.com/emanuelepiodebernardis)

First written on 21 November 2026, as a proposal for the SOUL layer of Nightlet. The git history of this
repository records the date of each part.

## Original contributions

1. **SOUL-Calibrate:** a personal calibration loop for emotion-reading systems: entry calibration, a 5-second
   session anchor, a rolling personal baseline, and questions to the user when the model is unsure, with the
   options taken from a conformal prediction set. → `docs/01`–`docs/06`
2. **SOUL-Bench:** an evaluation protocol whose ground truth is the user, with a ladder of baselines (B0–B6),
   within-person metrics and one harness for in-house and partner models. → `docs/08`
3. **Private cohort pilot:** using a consented group's answers to improve readings for users who are never asked. → `docs/19`
4. **Transfer of clinical methods** (JITAI, micro-randomised trials, idiographic baselines, early-warning signals
   as soft signals, outcome monitoring, HRV biofeedback, emotion naming, alarm fatigue) to a wellbeing product. → `docs/12`
5. **Reuse of the author's prior research** on drift, conformal martingales, integer on-device inference and
   evidence maps. → `docs/13`
6. **Reading audit** of the language layer. → `docs/14`
7. **Simulation** of the loop with synthetic users. → `sim/`
8. **Recurring situations:** questions at ambiguous moments calibrate the person's own recurring situations, so
   every later reading of the same situation becomes more precise. → `docs/20`, `sim/soul_calibrate/situations.py`
9. **Incongruence as a reason to ask:** disagreement between words and expression, read against the person's
   baseline, triggers a calibrated question instead of a prompt-level guess. → `docs/21`
10. **The `soulcal` engine:** a usable implementation of the whole loop on multimodal device readings, with a
   personal pattern graph whose reflection layer (astrology) is held to the same statistical guardrails as the
   measured signals. → `engine/`, `docs/22`
11. **Question budget and personalization speed:** the user chooses how fast the system learns them (light,
   standard, fast), at which hours, and can leave free notes; every budget reaches the same level. → `docs/23`
12. **What "precise" means, and eight states:** agreement with the person's own label; wide questions when more
   than three states are plausible. → `docs/24`
13. **Coarse to fine:** fine questions from day one, each reading shown at the level the model is sure of; and a
   path from personal calibration to learning from a consenting cohort, with an archetype prototype. → `docs/25`,
   `engine/soulcal/detail.py`, `engine/soulcal/archetypes.py`
14. **When the bracelet pulses:** the pulse follows the reading's decision (pulse when sure of tension, offer when
   unsure, nothing otherwise), with held-out moments to measure its effect and a rhythm learned per person.
   → `docs/26`, `engine/soulcal/support.py`
15. **The body triggers, the voice decides, the vibration acts:** voice moments teach the body-only moments; a
   voice check-in when the body suggests tension; a pulse tied to the live heart rate and to the person's
   resonance breathing rate. → `docs/27`, `engine/soulcal/channels_sim.py`, `engine/soulcal/haptics_sim.py`
16. **Strong open speech models as the front end, calibration on top:** words and voice from open models on the
   phone, the personal layer measured on real voice by a ready-to-run experiment. → `docs/28`, `realvoice/`
17. **Voice-and-body signatures:** one fixed sentence for enrollment, the daily anchor and tagged readings in a
   state, so each person's own way of showing a state is learned, and shown back to them; wired into the engine
   as its voice channel (softened, replacing the generic voice reading, the body not counted twice), and into the
   real-voice check. → `docs/29`, `engine/soulcal/anchors.py`, `engine/soulcal/engine.py`
18. **The understanding layer:** the reflective part of SOUL as a way in rather than a signal (from the conversation
   with Nightlet's founder); prompts at hard moments that help the person name, feel and see their own states,
   dosed by moment rather than by labelling people, with a bridge to people when distress lasts; checked on 462
   real people from five open experience-sampling studies. → `docs/30`, `engine/soulcal/understanding.py`
19. **Lenses, goals and sharing:** the same reading said in four lenses (science, feeling, cards, zodiac); the
   person's goal calibrates what is switched on and sharing alone sets the questions; the direction question and
   reappraisal of high-energy tension before a challenge; a weekly overview as score and memory, not judgement.
   → `docs/31`, `engine/soulcal/presentation.py`
20. **Cards and stars as people read them, joined to the engine:** the Waite-Smith tarot and astrology's elements
   and moon sign used as their audience knows them, with the card chosen by the reading and the sign always beside
   the person's data element; one loop where every reading says what it rests on, answers are weighed per lens,
   and the person, not the system, sets the direction. → `docs/31`, `traditions.py`, `lens_session.py`
21. **The app and Calm now:** nine screens joining reading, lens, questions, calm, challenges, the week and the bridge
   to people; a Calm now button on every screen that starts the learned rhythm at once, never held out, with its
   outcomes kept apart from automatic pulses. → `docs/32`, `support.calm_now`
22. **Two layers of care:** a care graph of concerns, processes, techniques, programmes and checks; light help for
   everyone (Layer 1) and flags, checks, clusters, a queue and reviews for people who go deeper (Layer 2), with a
   12-week simulation calibrated on published effects. → `docs/33`, `care.py`, `care_sim.py`
23. **Small steps first:** one engine for one problem or many; eight tracks in three rungs, a keystone first step,
   steps offered only when the last ones are becoming habits, a load ceiling borrowed from sports science, pauses
   without blame and a rule for "enough", with a one-year simulation and its sensitivity. → `docs/34`,
   `care_ladder.py`, `care_ladder_sim.py`
24. **What the body can say:** what the readings can and cannot tell (no hormone values, no emotion fingerprints),
   activation, recovery and body load against personal norms, a state map that moves from the population to the
   person, picture answers in any lens, the mirror for people who find it hard to say, and a saliva-anchored
   cortisol sub-study. → `docs/35`, `body_states.py`, `body_states_sim.py`
25. **One tap, many answers:** every open question as a doubt, every way of asking as something that settles several
   at once, the bracelet first, a chooser by uncertainty settled per second, the mood field, "like this?", the
   pre-filled evening card and the adaptive check. → `docs/36`, `ingestion.py`, `ingestion_sim.py`
26. **Clinically inspired, open to everyone:** the mechanisms of the clinic without the clinic; paths anyone can
   choose, everyday forms of each technique, professional-only steps, reflections that never gate, signposting
   instead of referral, and open vs gated access simulated. → `docs/37`, `paths.py`, `paths_sim.py`
27. **One loop from inputs to outputs:** every input checked once at the door, one notion of "usual" for the body
   and the reading, and the order of a moment and of an evening written and tested in one place. → `docs/38`,
   `companion.py`, `schema.clean_reading`
28. **The voice channel in PyTorch:** a head on a frozen speech model that gives the engine calibrated voice
   probabilities and the signature's space, a linear head identical to E31's and a network chosen only when it reads
   held-out speakers better, personal adapters kept only when they help, the signature's population passed to the
   engine, and fine-tuning of the speech model's top layers; benchmarked against E31 and inside the engine.
   → `docs/39`, `realvoice/voicehead/`, `realvoice/e69_voicehead.py`
29. **On real voice, and training at scale:** RAVDESS and emotion2vec+ run end to end (E31, E69, E70, E71), with a
   clean control model; a training loop with on-disk datasets, mixed precision, exact resume, DDP and run records;
   fine-tuning of a speech transformer's top blocks on a CPU by caching the frozen prefix; a baseline that follows
   the recording place; ONNX export. → `docs/40`, `realvoice/voicehead/trainer.py`, `realvoice/e70_*`, `e71_*`

## Credits

Ideas and findings of other researchers are cited in `docs/references.md`. Two open-source projects by RinDig
inspired parts of `docs/14` and `docs/17`; no code or text from them is included.

## License

MIT (see `LICENSE`). Anyone may use, modify and build on this work, including commercially, provided the
copyright notice with the author's name is kept.
