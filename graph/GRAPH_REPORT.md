# Graph Report - graph-src  (2026-11-28)

## Corpus Check
- 110 files · ~104,983 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .cff 1)

## Summary
- 1468 nodes · 4457 edges · 52 communities (47 shown, 5 thin omitted)
- Extraction: 83% EXTRACTED · 17% INFERRED · 0% AMBIGUOUS · INFERRED: 759 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Recurring situations and question budget
- Voice, vibration and the pulse
- Speech front end and real-voice check
- Risks, traps and cold start
- Voice-and-body signatures
- Signature checks (code)
- README: voice, vibration and the loop
- User control and situations
- Lenses code and commands
- Ideas from prior work
- Engine core code
- First simulation code
- Active questions and decision rule
- Understanding results
- Problem and evidence
- Enrollment details
- Lenses: evidence, anxiety or excitement
- Analogous systems
- Coarse-to-fine simulation
- Understanding layer concept
- Answer reliability
- Archetype and channel checks (code)
- Simulation scripts and question budget results
- Engine input and run
- Engine overview and commands
- Pulse rhythm code
- Question budget experiments
- Understanding layer code
- Clinical practice
- Archetype prototype
- Personal head and baseline
- Four lenses, one reading
- Engine fusion code
- Personal pattern graph and guardrails
- Situation memory and fusion code
- Analogous systems: sources
- Cohort pilot and archetype path
- Astrology reflection code
- Evaluation: SOUL-Bench
- Cohort pilot and transfer
- Conformal speak, ask, quiet
- People who don't know what they feel
- Coarse to fine results
- Fusion head and channel trust
- Consent, factory calibration, archetype signature
- Archetype checks
- Engine package and state
- Engine demo and tests
- Weekly accuracy
- Accuracy when speaking
- Share of speaking
- soulcal package

## God Nodes (most connected - your core abstractions)
1. `30 · The understanding layer` - 71 edges
2. `References` - 62 edges
3. `22 — The engine: code Nightlet can run on its own data` - 59 edges
4. `SoulEngine` - 58 edges
5. `README: SOUL-Calibrate` - 57 edges
6. `Reading` - 55 edges
7. `05 Active questions` - 52 edges
8. `27 — Voice and vibration: what each is for, and how to integrate them` - 52 edges
9. `29 — Your voice, your body, your signature: one fixed sentence, three uses` - 51 edges
10. `Experiment plan E1-E46 (falsifiable)` - 48 edges

## Surprising Connections (you probably didn't know these)
- `Ladder of results on free voice notes (synthetic, 5 seeds x 40 people, 4 states): generic 0.44 -> baseline 0.68 -> daily anchor 0.74 -> 1/2/4 tagged readings 0.80/0.82/0.83` --semantically_similar_to--> `test_personal_baseline_and_answers_help_when_the_speaker_dominates()`  [INFERRED] [semantically similar]
  docs/29-voice-signatures.md → realvoice/tests/test_protocol.py
- `SupportPolicy` --implements--> `soulcal support command (when to pulse, synthetic)`  [INFERRED]
  engine/soulcal/support.py → docs/22-engine.md
- `First synthetic archetype check: 24 consenting synthetic people of three types (serious face, flat voice, masks with words), 6 weeks, 10 seeds; generic vs pooled vs archetype start` --implemented_by--> `archetypes_demo()`  [INFERRED]
  docs/25-coarse-to-fine-and-archetypes.md → engine/soulcal/__main__.py
- `anchors_demo()` --implements--> `Engine check (4 seeds x 25 people, two voice notes and one question a day, days 22-42): public approach 0.41 (right when speaking 52%), engine without signature 0.57 (61%), + enrollment and anchor 0.67 (74%), + 3 tagged a week 0.75 (81%), default with answered notes 0.81 (88%); added instead of replacing 0.65 (70%); unsoftened 0.71 (75%, speaks 87%)`  [INFERRED]
  engine/soulcal/__main__.py → docs/29-voice-signatures.md
- `anchors_demo()` --implements--> `Ladder of results on free voice notes (synthetic, 5 seeds x 40 people, 4 states): generic 0.44 -> baseline 0.68 -> daily anchor 0.74 -> 1/2/4 tagged readings 0.80/0.82/0.83`  [INFERRED]
  engine/soulcal/__main__.py → docs/29-voice-signatures.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Three sub-problems and their modules** — docs_00_problem_cold_start, docs_00_problem_moving_reference, docs_00_problem_missing_labels, docs_02_enrollment_entry_calibration, docs_04_rolling_baseline_rolling_personal_baseline, docs_05_active_questions_active_questions [EXTRACTED 1.00]
- **SOUL-Calibrate closed personal loop** — docs_02_enrollment_entry_calibration, docs_03_session_anchor_session_anchor, docs_04_rolling_baseline_rolling_personal_baseline, docs_06_personal_model_personal_head, docs_01_architecture_conformal_decision, docs_05_active_questions_active_questions, docs_01_architecture_closed_loop_update [EXTRACTED 1.00]
- **What precise means and eight states across README, SOUL-Bench, E27-E28 and wide questions** — readme_what_precise_means_eight_states, docs_08_evaluation_soul_bench_what_precise_means, docs_16_experiments_e27, docs_16_experiments_e28, docs_22_engine_wide_questions, docs_24_what_precise_means_eight_states [INFERRED 0.85]
- **New problems of personalization: broken guarantee and life change, with experiments E22/E23 and simulation H** — docs_10_risks_broken_guarantee, docs_10_risks_life_change, docs_16_experiments_e22, docs_16_experiments_e23, docs_18_simulation_new_problems [INFERRED 0.85]
- **Reading audit test batteries** — docs_14_reading_audit_reading_audit, docs_14_reading_audit_persona_invariance, docs_14_reading_audit_uncertainty_honesty, docs_14_reading_audit_non_diagnostic_language, docs_14_reading_audit_sycophancy, docs_14_reading_audit_separation_of_layers, docs_14_reading_audit_safety_routing [EXTRACTED 1.00]
- **Private cohort: consent level 2 -> pilot -> E19 -> cohort transfer evidence** — docs_15_labels_and_consent_consent_level_2_research_cohort, docs_19_private_cohort_pilot_private_cohort_pilot, docs_16_experiments_e19, docs_18_simulation_cohort_transfer, sim_results_results_table_e_cohort_transfer, docs_19_private_cohort_pilot_held_out_users [INFERRED 0.85]
- **Life change repair: corrections as situation-level drift, targeted forgetting, same logic as martingale trigger** — docs_20_recurring_situations_life_change_problem, docs_20_recurring_situations_one_tap_corrections, docs_20_recurring_situations_situation_level_drift, docs_20_recurring_situations_targeted_forgetting, docs_04_rolling_baseline_conformal_test_martingale [EXTRACTED 1.00]
- **Population -> personal head -> situation memory stack** — docs_06_personal_model_shared_encoders, docs_06_personal_model_personal_head, docs_20_recurring_situations_personal_memory, docs_20_recurring_situations_two_personal_models, engine_soulcal_model_fusionhead, engine_soulcal_model_situationmemory [INFERRED 0.85]
- **Words vs face/voice incongruence related work** — docs_references_stacchio_empathic_prompting, docs_references_dragut_2026, docs_references_hoque_picard, docs_21_text_face_incongruence_incongruence_as_reason_to_ask [EXTRACTED 1.00]
- **User-controlled question settings: budget preset, chosen hours, free notes** — docs_23_question_budget_presets, docs_23_question_budget_user_chosen_hours, docs_23_question_budget_free_notes, engine_soulcal_engine_engineconfig, engine_soulcal_engine_soulengine_note [EXTRACTED 1.00]
- **Eight-state granularity: problem, fix and cost** — docs_24_what_precise_means_eight_states, docs_24_what_precise_means_failed_old_question_rule, docs_24_what_precise_means_wide_questions, docs_24_what_precise_means_fifty_percent_more_answers, docs_24_what_precise_means_within_one [EXTRACTED 1.00]
- **Coarse-to-fine design, its simulation, its code and its experiment** — docs_25_coarse_to_fine_and_archetypes_level_of_detail_per_reading, docs_25_coarse_to_fine_and_archetypes_coarse_to_fine_comparison, sim_results_progressive_one_per_day, sim_results_progressive_two_per_day, docs_16_experiments_e29, readme_coarse_to_fine_and_archetypes, engine_soulcal_detail_level_of_detail [INFERRED 0.85]
- **From personal calibration to needing less of it (CGM path, cohort transfer, pooled head, archetypes)** — docs_11_analogous_systems_cgm_factory_calibration, docs_11_analogous_systems_dexcom_g6, docs_25_coarse_to_fine_and_archetypes_archetypes, docs_25_coarse_to_fine_and_archetypes_reading_on_its_own, docs_16_experiments_e30, docs_25_coarse_to_fine_and_archetypes_pooled_cohort_head, docs_16_experiments_e19, engine_soulcal_archetypes [INFERRED 0.85]
- **When to pulse: calibrated decision, gates, held-out moments and per-person rhythm learning in SupportPolicy** — docs_26_when_to_pulse_pulse_follows_reading_rule, docs_26_when_to_pulse_gates, docs_26_when_to_pulse_held_out_moments, docs_26_when_to_pulse_thompson_sampling, engine_soulcal_support_supportpolicy [EXTRACTED 1.00]
- **The body triggers, the voice decides, the vibration acts: sources ablation, voice teaching body-only moments, voice check-in and per-person pulse tuning** — docs_27_voice_and_vibration_body_triggers_voice_decides_vibration_acts, docs_27_voice_and_vibration_sources_ablation, docs_27_voice_and_vibration_voice_teaches_body_only, docs_27_voice_and_vibration_voice_checkin, docs_27_voice_and_vibration_pulse_tuning_in_code [EXTRACTED 1.00]
- **Calming vibration products surveyed: on-demand vs automatic personal-threshold triggers** — docs_27_voice_and_vibration_doppel, docs_27_voice_and_vibration_emotioncheck, docs_27_voice_and_vibration_nightware, docs_27_voice_and_vibration_lief, docs_27_voice_and_vibration_apollo_neuro, docs_27_voice_and_vibration_touchpoints, docs_27_voice_and_vibration_garmin [EXTRACTED 1.00]
- **Pulse calibrated to the person: live heart rate, interoception and resonance breathing rate, implemented in SupportConfig/SupportPolicy and checked in haptics_sim** — docs_27_voice_and_vibration_calibration_to_live_heart_rate, docs_27_voice_and_vibration_interoception, docs_27_voice_and_vibration_resonance_breathing_rate, engine_soulcal_support_supportconfig, engine_soulcal_support_supportpolicy_breathing_rate, engine_soulcal_haptics_sim_haptics_check [INFERRED 0.85]
- **E31 real-voice check: leave-one-speaker-out protocol on RAVDESS with emotion2vec+ or MFCC encoders, run by realvoice/e31_real_voice.py** — docs_16_experiments_e31, docs_28_speech_front_end_e31_protocol, docs_28_speech_front_end_ravdess, docs_28_speech_front_end_emotion2vec_plus, docs_28_speech_front_end_mfcc_encoder, realvoice_e31_real_voice, realvoice_readme_results_output [EXTRACTED 1.00]
- **Open speech front end feeding the model-agnostic engine: speech to text and speech emotion models produce text and voice probabilities for SoulEngine** — docs_28_speech_front_end_plug_in_pipeline, docs_28_speech_front_end_whisper, docs_28_speech_front_end_parakeet, docs_28_speech_front_end_sensevoice, docs_28_speech_front_end_emotion2vec_plus, docs_22_engine_four_state_adapter, docs_28_speech_front_end_two_signals_one_voice_note [INFERRED 0.85]
- **One fixed sentence, three moments: enrollment, daily anchor, tagged reading -> personal signature** — docs_29_voice_signatures_one_fixed_sentence_three_moments, docs_29_voice_signatures_enrollment, docs_29_voice_signatures_daily_anchor, docs_29_voice_signatures_tagged_reading, docs_29_voice_signatures_personal_signature [EXTRACTED 1.00]
- **Signature wired as the engine's voice channel: replace generic voice, soften (temperature 4), body not counted twice, answered voice notes teach it** — docs_29_voice_signatures_feeds_voice_channel, docs_29_voice_signatures_replaces_generic_voice, docs_29_voice_signatures_softened_temperature4, docs_29_voice_signatures_avoid_double_counting_body, docs_29_voice_signatures_answers_teach_signature, engine_soulcal_engine_soulengine [EXTRACTED 1.00]
- **Masking detection: words-vs-expression questions and tense recall** — docs_22_engine_masking_questions, engine_examples_demo_words_vs_expression, docs_22_engine_tense_recall, engine_soulcal_engine_soulengine_incongruence, docs_22_engine_quality_gate [INFERRED 0.85]
- **Scaffolded answers for people who do not know what they feel: ask what it is like, not sure, body first, reliability weighting, simulated by answers_check** — docs_30_understanding_layer_ask_what_it_is_like, docs_30_understanding_layer_not_sure_option, docs_30_understanding_layer_compose, docs_30_understanding_layer_body_first, docs_30_understanding_layer_answer_reliability, docs_30_understanding_layer_answers_check [EXTRACTED 1.00]
- **Four evidence-based ingredients of the understanding layer** — docs_30_understanding_layer_affect_labeling, docs_30_understanding_layer_emotional_granularity, docs_30_understanding_layer_body_mirror, docs_30_understanding_layer_reflection_prompts [EXTRACTED 1.00]
- **One reading in four lenses mapped to the same canonical answers (the lens frames, the data speaks)** — docs_31_lenses_goals_and_sharing_lens_science, docs_31_lenses_goals_and_sharing_lens_feeling, docs_31_lenses_goals_and_sharing_lens_cards, docs_31_lenses_goals_and_sharing_lens_zodiac, docs_31_lenses_goals_and_sharing_same_answers_underneath, docs_31_lenses_goals_and_sharing_lens_frames_data_speaks, engine_soulcal_presentation_canonical [EXTRACTED 1.00]

## Communities (52 total, 5 thin omitted)

### Community 0 - "Recurring situations and question budget"
Cohesion: 0.06
Nodes (74): Recurring situations (original contribution 8), Label-free drift trigger (conformal test martingale), Behavioural situation-level drift trigger (repeated corrections), Prompt as clinical alarm (alarm fatigue), Ambiguous-moment timing helps when situations recur, Hard daily question budget, Forgetting: incremental updates without losing the past, Alarm fatigue (prompts) (+66 more)

### Community 1 - "Voice, vibration and the pulse"
Cohesion: 0.06
Nodes (65): The body triggers, the voice decides, the vibration acts (original contribution 15): voice moments teach body-only moments, voice check-in, pulse tied to live heart rate and resonance breathing, soulcal haptics command (tuning the pulse), Synthetic checks of sources (voice, words, face, body), app use, voice check-ins and pulse tuning in code (channels_sim, haptics_sim), Breathing pacer: vibration rising and fading at about 6 breaths a minute (HRV biofeedback pace), When to pulse: pulse on a sure 'tense', offer when 'tense' is among the options, nothing for calm, energized, low or quiet, 26 — When and how the bracelet should pulse, 20% of eligible moments held out at random: a micro-randomised trial inside the product, Pulse effect: heart-rate and HRV recovery with a pulse minus the person's recovery without one; optional one-tap 'did it help?' (+57 more)

### Community 2 - "Speech front end and real-voice check"
Cohesion: 0.06
Nodes (55): E31 First check on real voice: RAVDESS (24 speakers) or any labeled multi-speaker set, emotion2vec+ front end, ready-to-run realvoice/e31_real_voice.py; personal baseline and a few answers per speaker vs generic head and zero-shot scores on held-out recordings, Model-agnostic input: probabilities over four states (basic_emotions_to_states), Audio events (a laugh, a sigh, crying) as a natural next input, CosyVoice (FunAudioLLM): open text-to-speech, the open counterpart for generating speech; only matters for the optional calm voice, not for reading, 28 — Listening well from day one: open speech models as the front end, Check E31: on real voice with emotion2vec+ as front end, the personal baseline and a few answers per speaker beat the generic head and the zero-shot scores on held-out recordings of each speaker, E31 protocol: leave one speaker out; half of the held-out speaker's clips are the calibration pool, half the test; zero-shot, generic head, + personal baseline (unlabeled), + 2/4/8/16 answers, ElevenLabs Scribe (commercial): speech to text in 90+ languages with non-speech event tags; a cloud reference point (ElevenLabs is best known for generating speech, not reading people) (+47 more)

### Community 3 - "Risks, traps and cold start"
Cohesion: 0.07
Nodes (65): Checks: gain of voice over words (B4 vs B1), conflict accuracy, per-source ablation, What 'precise' means: agreement with the state the person would choose, per reading and per person (not intensity, mixed states or causes yet), Face signal risk, Person leakage in evaluation, User error in labels, Claims ledger (days 1-30), CREMA-D dataset, 16 — Experiment plan: where it works and where it does not (+57 more)

### Community 4 - "Voice-and-body signatures"
Cohesion: 0.07
Nodes (34): Voice-and-body signatures (original contribution 17): one fixed sentence for enrollment, daily anchor and tagged readings; wired into the engine as its voice channel (softened, replacing the generic voice reading, body not counted twice) and into the real-voice check, Koch et al. 2026 in-the-wild smartphone voice study, Voice enrollment: three fixed sentences a day; later the same sentence read in a clear state becomes the person's signature, In code: engine/soulcal/anchors.py (SignatureModel.set_anchor), with enrollment and tagged readings, Lexical leakage, The signature as the voice channel in code: softened, replacing the generic voice reading, body not counted twice; answered voice notes become tagged readings (SoulEngine.enroll/anchor/tag, Reading.voice_features, EngineConfig.signature*, signature_difference()), Voice-and-body signatures in code (anchors.SignatureModel, .difference()): enrollment, daily anchor, tagged readings; what changes in the person, The 5-second evening anchor is the cheapest, most valuable feedback (3 evenings a week costs 7-12 points) (+26 more)

### Community 5 - "Signature checks (code)"
Cohesion: 0.09
Nodes (25): Conformal set, speak / ask / quiet, daily question budget (SoulEngine.observe); adaptive per-person thresholds (SoulEngine._learn), User-chosen question hours (evenings only costs accuracy unless one more question is allowed), The signature inside the engine (4 seeds x 25 people): public approach 0.41/52%, engine without signature 0.57/61%, + enrollment and anchor 0.67/74%, + 3 tagged 0.75/81%, default 0.81/88%; added instead of replacing 0.65/70%; not softened 0.71/75%, offer_tagged_today(), engine_check(), _person(), _reading(), simulate() (+17 more)

### Community 6 - "README: voice, vibration and the loop"
Cohesion: 0.06
Nodes (51): Transfer of clinical methods (original contribution 4), Emanuele De Bernardis, Lenses, goals and sharing (original contribution 19): one reading in four lenses (science, feeling, cards, zodiac); goal calibrates what is switched on, sharing alone sets the questions; direction question and reappraisal of high-energy tension before a challenge; weekly overview as score and memory, MIT License, Nightlet SOUL layer proposal (first written 21 November 2026), Strong open speech models as the front end, calibration on top (original contribution 16), What 'precise' means, and eight states (original contribution 12), Reuse of author's prior research (drift, conformal martingales, integer on-device inference, evidence maps) (+43 more)

### Community 7 - "User control and situations"
Cohesion: 0.09
Nodes (27): main(), mean_runs(), aggregate(), fmt(), main(), main(), run(), answer() (+19 more)

### Community 8 - "Lenses code and commands"
Cohesion: 0.09
Nodes (31): Lenses, goals and sharing in code: one reading in four lenses; goals and sharing that calibrate the engine; direction question and reappraisal before a challenge; weekly overview as score and memory (presentation.configure, present, question, canonical, reappraisal, week_overview; understanding_sim.settings_check), When-to-pulse synthetic check: body alone helps 3% of tense moments (51% of pulses at excitement), generic reading 16%, calibrated decision 56-57% at 86-88% precision; learned rhythm 0.41 vs 0.36, When to pulse (synthetic people; the effect of a pulse is an assumption), Policy comparison: body alone 3% tense helped, generic 16%, calibrated fixed 56%, learned 57% (extra recovery 0.41); turned off 0% / 0% / 2% / 6%, Support demo setup: 20 synthetic people x 5 seeds, 6 weeks, assumed effect 1.0 for the suiting pattern vs 0.2, 5% turn-off per false pulse, same gates, 20% held out, seconds_per_week(), anchors_check(), bench_table() (+23 more)

### Community 9 - "Ideas from prior work"
Cohesion: 0.07
Nodes (32): Reading audit of the language layer, RinDig (open-source inspiration), RinDig open-source projects (inspiration for docs/14 and docs/17), Calibration vs representation diagnosis, Integer additive model on bracelet, Diagnostic drift of language, Assist_CLI-V2 repository, 13 — Ideas reused from the author's prior work (+24 more)

### Community 10 - "Engine core code"
Cohesion: 0.09
Nodes (19): PersonalBaseline, _only(), _running_average(), _score(), soul_bench(), _bh(), factors_for(), find_patterns() (+11 more)

### Community 11 - "First simulation code"
Cohesion: 0.16
Nodes (27): main(), style(), summarise(), make_population(), _neighbour(), SimConfig, state_from_affect(), User (+19 more)

### Community 12 - "Active questions and decision rule"
Cohesion: 0.09
Nodes (36): Cold start, Measurement reactivity, Physiological confounders (exercise, caffeine, alcohol, cycle, medication), Active questions, Affect labeling (Lieberman et al., 2007), Class-conditional (per-state) conformal calibration, Conformal prediction set as question options, Clinical skills training: naming emotions (DBT) (+28 more)

### Community 13 - "Understanding results"
Cohesion: 0.08
Nodes (35): Question budget is a personalization speed, not a ceiling (~10-12 answers to 0.90 at any budget; 23/11/8/7 days at 0.5/1/2/4 a day), Presets Light / Standard / Fast (0.90 in ~3 weeks / ~11 days / ~8 days), Answers results: hard quarter right answers 0.75 -> 0.89 (0.82 conservative) with what-it-is-like questions, 0.92 with body first; gap to others 10 points -> 1-3; reading +4-5 points, level with others, Lowest quarter of differentiation: answers right 75% vs 85% for the others, Understanding layer results: tense/low confusion 0.30 -> 0.17 (0.24 conservative), negative affect -10% (-4%) for people who need it; ~4 prompts a week vs ~1 for people doing well, Finding: people with more negative affect tell their negative emotions apart less well (Spearman rho = -0.27, p < 1e-8), 'Needs it': top quarter of negative affect or bottom quarter of differentiation (42% of people; overlap 8%, two different needs), Negative-emotion differentiation (1 minus the mean correlation between negative emotions) (+27 more)

### Community 14 - "Problem and evidence"
Cohesion: 0.10
Nodes (31): Incongruence as a reason to ask (original contribution 9), Barrett et al. 2019 (faces not reliable emotion read-outs), 00 The problem, Fisher, Medaglia & Jeronimus 2018 (group-to-individual generalisability), Audio-language models follow words not voice (LISTEN, VoxParadox), Missing labels, 07 Fusion of sources, HRV biofeedback (Goessl et al., 2017) (+23 more)

### Community 15 - "Enrollment details"
Cohesion: 0.13
Nodes (34): Moving reference (people change over weeks), Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin), 02 Enrollment (entry calibration), Ihori et al. 2025 in-context personalization (NTT), Islam & Washington self-supervised personal pre-training, Meta-PerSER (Interspeech 2025), Triantafyllopoulos et al. 2022 speaker enrolment, Trap: baseline absorbs anomalous days (normalising long stress) (+26 more)

### Community 16 - "Lenses: evidence, anxiety or excitement"
Cohesion: 0.09
Nodes (31): Situation memory in code (model.SituationMemory): time, day and what the channels say, Arousal reappraisal: saying 'I am excited' before a stressful task raises excitement and performance vs 'I am calm', with no drop in anxiety (Brooks 2014); high to high arousal, Astrology use surveys: Pew 2024, 30% of US adults consult astrology, tarot or a fortune teller yearly (mostly for fun); Harris Poll 2024, ~a third say astrology helps them understand themselves (31%) or reflect (30%), Big Five predicts life outcomes about twice as well as MBTI-style types, Theory of constructed emotion (Barrett): the brain builds an emotion from body signals, context and concepts; the same racing heart can become fear or excitement, Anxiety or excitement: the direction of energy; the same racing heart read as threat or as getting ready, Direction question: after high energy, 'is it pushing you forward or holding you back?', Critique (Polman & Borkoles): anxiety cannot by definition be facilitative; met here because the same arousal becomes excitement, not because anxiety is good (+23 more)

### Community 17 - "Analogous systems"
Cohesion: 0.11
Nodes (26): SOUL-Calibrate (original contribution 1): entry calibration, 5-second session anchor, rolling personal baseline, conformal questions, 01 Architecture of SOUL-Calibrate, 03 Session anchor (5 seconds), openSMILE eGeMAPS features (88) computed on phone, Signal quality check (HNR, voice detected), EU AI Act Article 5(1)(f), AI Act Annex III high-risk emotion recognition, 09 Privacy and regulation (+18 more)

### Community 18 - "Coarse-to-fine simulation"
Cohesion: 0.11
Nodes (14): Coarse-to-fine simulation setup (8 states, 5 seeds x 60 people, 6 situations, 4 readings/day, 28 days), Days to 0.80/0.85/0.90 per budget (0.90 in 23/11/8/7 days), SPEED.md — Personalization speed per question budget (results), main(), curves(), main(), main(), speed() (+6 more)

### Community 19 - "Understanding layer concept"
Cohesion: 0.15
Nodes (29): The understanding layer (original contribution 18): the reflective part of SOUL as a way in rather than a signal (from the conversation with Nightlet's founder); prompts at hard moments to name, feel and see one's states, dosed by moment, bridge to people; checked on 462 real people from five open ESM studies, Naming the feeling (affect labeling) lowers amygdala response and distress, Interoception, the body as a mirror: heartbeat-synchronised wrist vibration; signature shown back and the heartbeat pulse, 30 · The understanding layer, Reflection prompted by context: LLM prompts from phone sensing (MindScape), expressive writing; questions from situation memory and a weekly story, Understanding layer: helps the person understand the reading (put it into words, notice it in the body, see their own patterns, talk to someone when it lasts), APA (2025) AI and adolescent well-being; health advisory on generative AI chatbots and wellness apps, Bringmann et al. (2013) PLoS ONE (open ESM data) (+21 more)

### Community 20 - "Answer reliability"
Cohesion: 0.12
Nodes (15): A person who does not know what they feel in code: ask what it is like (pleasant? energy?), body first, weigh answers by reliability (understanding.compose, body_first, AnswerReliability; understanding_sim.answers_check), understanding.AnswerReliability: weighs each answer by how often this person agrees with confident readings (one-person Dawid & Skene), understanding.compose(): turns the two easy answers (valence, energy) into the state, AnswerReliability, body_first(), compose(), answers_check(), _ar() (+7 more)

### Community 21 - "Archetype and channel checks (code)"
Cohesion: 0.14
Nodes (16): soulcal channels command (voice, words, face, body), Sources alone and together: body 0.52 (never speaks), voice 0.60, words 0.66, voice+words 0.69, voice+words+body 0.81 (speaks 58%, right 0.93), all four 0.82, A. One set of sources at a time: body 0.52, voice 0.60, words 0.66, voice+words 0.69, voice+words+body 0.81, all four 0.82, _person(), synthetic_check(), app_use_check(), checkin_check(), frontend_check() (+8 more)

### Community 22 - "Simulation scripts and question budget results"
Cohesion: 0.11
Nodes (11): Figure 13: sharing and goal (sim/results/fig13_sharing.png), Figure 12: right answers by how the system asks, people who do not know what they feel (fig12_answers.png), Figure 13: sharing and goal (fig13_sharing.png), plot_answers.py: draws figure 12 from understanding.json, plot_sharing.py: draws figure 13 from lenses.json, main(), main(), main() (+3 more)

### Community 23 - "Engine input and run"
Cohesion: 0.13
Nodes (10): Input format: soulcal/schema.py (CSV columns or Reading objects), RunResult, write_decisions(), basic_emotions_to_states(), _num(), _probs(), read_csv(), write_csv() (+2 more)

### Community 24 - "Engine overview and commands"
Cohesion: 0.13
Nodes (23): Hypotheses from words and voice; body sets intensity, Concept-to-code map, One-tap "not quite" corrections (SoulEngine.correct), 22 — The engine: code Nightlet can run on its own data, Drift trigger: conformal test martingale (PersonalBaseline._martingale_step), Stronger speech front ends: how much calibration still adds (channels_sim.frontend_check), Words vs expression disagreement read against the person (SoulEngine._incongruence), SOUL-Bench ladder demo results: B4 generic 0.57 -> B5 0.64 -> B6 full loop 0.76 (+15 more)

### Community 25 - "Pulse rhythm code"
Cohesion: 0.17
Nodes (11): Rhythm chosen per person by Thompson sampling on the measured effect (SupportPolicy), Pulse tuning in support.py: slow heartbeat at 80% of the current heart rate, never above 90%; breathing pacer starts at 6/min and learns resonance rate by Thompson sampling over 4.5-7 on a separate random stream, Decision, _Arm, simulate(), Support, SupportConfig, SupportPolicy (+3 more)

### Community 26 - "Question budget experiments"
Cohesion: 0.12
Nodes (23): E24 Personalization speed, E25 Burden by preset, E26 Free notes, Personalization speed presets, chosen question hours, free notes (PRESETS, EngineConfig.question_hours, SoulEngine.note), Ambiguous moments beat random moments at every budget (0.92 vs ~0.80 plateau), 23 — How many questions: budget, timing and personalization speed, Harder engine demo check (week 6: 0.63 none, 0.77 1/day, 0.81 2-3/day), Experiments E24-E26 (presets on real users, answer rate/drop-out, notes vs questions) (+15 more)

### Community 27 - "Understanding layer code"
Cohesion: 0.15
Nodes (11): Understanding layer in code: a finer word, the body mirror, a reflective question, a weekly story, a bridge to people; dosed at hard moments; need gate for the bridge (understanding.NeedGate, granularity_index, prompt; understanding_sim.understanding_check on open ESM data), Bridge to people: when distress lasts (10 days in a row of mostly negative readings) the prompt points to a person, never to more time in the app, Emotional granularity grows with repeated momentary reporting; measured by granularity_index, understanding.NeedGate: watches share of negative readings and swaps of confidently separated negative states; decides only the bridge to a person, The step towards a person is precise: 12-16% of people who need it, about 0.1% of people doing well, Weekly overview: a score and a memory, not a judgement; shares 0-100 and counts (pleasant, high energy, feelings named, readings to come back, challenges met with energy that pushed) plus what the week held in the person's own situations; each lens gives its own title (week_overview()), granularity_index(), NeedGate (+3 more)

### Community 28 - "Clinical practice"
Cohesion: 0.22
Nodes (14): 12 — What clinical practice already knows, HeartSteps trial, Pulse as an intervention to calm, not a stress notification ('pulses when you need to come back to yourself'; no outcome guaranteed, so measure per person), Bos et al. (2022) early warning signals in bipolar disorder, Chromik et al. (2022) alarm fatigue in intensive care, Costache et al. (2025) DBT, alexithymia and emotion awareness, References, Goessl, Curtiss, Hofmann (2017) HRV biofeedback meta-analysis (+6 more)

### Community 29 - "Archetype prototype"
Cohesion: 0.17
Nodes (9): Coarse to fine, cohort learning and archetype prototype (original contribution 13), Archetypes from a consenting cohort, new people matched after a few days (archetypes.fit, ArchetypeModel.start_engine; future phase, prototype), soulcal archetypes command (future phase, synthetic cohort), Archetype, ArchetypeModel, fit(), _js(), _kmeans() (+1 more)

### Community 30 - "Personal head and baseline"
Cohesion: 0.19
Nodes (6): centered_matrix(), PersonalHead, rolling_transform(), RollingBaseline, test_fixed_baseline_does_not_move(), test_personal_head_falls_back_to_population_without_answers()

### Community 31 - "Four lenses, one reading"
Cohesion: 0.14
Nodes (14): Ask what it is like, not its name: pleasant or unpleasant first (valence), then a lot of energy or little, with 'not sure' always allowed, Barnum effect: generic descriptions feel personal to almost everyone, Symbolic lens on prompts (weather, seasons, astrology), chosen by the person, Archetypal cards Nightlet can draw (The Open Hand, The Rising Sun, The Drawn Bow, The Still Water), not tarot arcana, Four lenses, one reading: science, feeling, cards, zodiac, Cards lens: archetypal images to read oneself into; questions bright or dark card, figure moving or still, bow drawn to shoot or stuck, Feeling lens: words, body and weather images ('something pulling tight, like a storm building'); questions light or heavy, a lot of energy or little, pushing or holding back, Zodiac lens: the language of the chart as a mirror, not a forecast ('For a Scorpio, fire held in today'); questions clear or cloudy sky, element rising or settling, fuel or smoke (+6 more)

### Community 32 - "Engine fusion code"
Cohesion: 0.13
Nodes (5): Words vs expression: 29 questions, 48% at real masking (masking 9% of readings), EMA, calibrate_thresholds(), _js_bits(), _softmax()

### Community 33 - "Personal pattern graph and guardrails"
Cohesion: 0.20
Nodes (15): Four factor layers: context, body, expression, reflection, Guardrail: Fisher exact test + Benjamini-Hochberg FDR 10%, Moon links significant on all data but failed correction and replication (no planted effect), Personal pattern graph (factor -> state links per person), Pattern graph written in project-map format (graph/build_map.py), Reflection layer (moon phase, moon sign, sun sign; astro.py), Guardrail: discovery on first half, replication on second half (same direction), Supported vs exploratory links (exploratory never shown as finding) (+7 more)

### Community 34 - "Situation memory and fusion code"
Cohesion: 0.20
Nodes (4): context_vector(), feature_vector(), prior_weights(), SituationMemory

### Community 35 - "Analogous systems: sources"
Cohesion: 0.23
Nodes (15): BCI cross-subject/cross-session transfer learning, 11 — Analogous systems in other fields, Empatica Embrace wearable seizure detection, Fitbit Body Response (Google), Gboard federated learning with differential privacy, Speaker recognition enrollment, Tazarv et al. (2023) stress detector with ask-when agent, Abdel-Ghaffar et al. (2025) Fitbit Body Response (+7 more)

### Community 36 - "Cohort pilot and archetype path"
Cohesion: 0.18
Nodes (9): Level of detail per reading in code (detail.level_of_detail): main state until the fine one is sure, for any model with finer labels, calibrate_tau(), coarse_proba(), Detail, is_right(), level_of_detail(), _set(), test_level_of_detail_shows_main_state_until_fine_is_sure() (+1 more)

### Community 37 - "Astrology reflection code"
Cohesion: 0.30
Nodes (8): moon_age_days(), moon_longitude(), moon_phase(), moon_sign(), reflection_factors(), sun_sign(), _utc(), test_astro_reference_dates()

### Community 38 - "Evaluation: SOUL-Bench"
Cohesion: 0.27
Nodes (13): Check: questions/day, answer rate, 'none of these' share, per-state coverage, gain per question, Claims ledger, 08 Evaluation: SOUL-Bench, Seven evaluation questions (answers needed, baseline gain, questions saved, voice vs words, coverage, drift, proximal calm), Where it may fail: flat voices, same-answer users, rare states, Label efficiency: area under the answers -> accuracy curve, Model ladder B0-B6, Split by person and in time (+5 more)

### Community 39 - "Cohort pilot and transfer"
Cohesion: 0.27
Nodes (10): E19 Cohort transfer, A private cohort helps everyone (0.550 -> 0.590 for users never asked), E. Cohort transfer (0.550 -> 0.590 with 50 users; full loop 0.652), Comparison: today -> personal baseline -> cohort answers -> full loop, Control arm: current SOUL readings computed in parallel, never shown, 19 — Private cohort pilot: from today's approach to SOUL-Calibrate, Held-out users never asked (transfer measurement), Limits: synthetic people, signal-only situation recognition, assumed answer error rates (+2 more)

### Community 40 - "Conformal speak, ask, quiet"
Cohesion: 0.28
Nodes (7): calibrate(), coverage(), decide(), prediction_sets(), _quantile(), test_decision_rule(), test_prediction_sets_are_never_empty()

### Community 41 - "People who don't know what they feel"
Cohesion: 0.27
Nodes (12): Alexithymia (low emotional awareness; TAS-20), answers_check simulation on the 462 real profiles: hard quarter vs others, 3 seeds (python -m soulcal understanding), Emotional awareness improves with training (interventions reduce alexithymia, g = -0.52; mindfulness lowers TAS-20 by ~5 points), The body comes first: shared bodily maps of emotions; interoceptive awareness predicts alexithymia; skills-based body-awareness training works best, understanding.body_first(): says what the bracelet and voice show before the question, then "where do you feel it?", Emotion knowledge raises differentiation (short emotion-knowledge intervention; online emotion-word training partial effects, 2024), Learn over weeks: the understanding layer adds finer words, so the questions get easier, A person who does not know what they feel: low emotional awareness, alexithymia at the far end; answers "tense" when low (+4 more)

### Community 42 - "Coarse to fine results"
Cohesion: 0.35
Nodes (11): E29 Level of detail per reading, Switching questions to coarse slows learning (fine 0.91 vs 0.95 at day 28; drop on switch day), Coarse-to-fine comparison: eight from day one 0.55/0.75 vs per-reading 0.75/0.85 shown at day 3/7; fine 0.95 at day 28, 25 — Coarse to fine, and toward a system that reads people on its own, Fine precision (model's best guess among eight states), Level of detail chosen per reading (show main or fine state by certainty; fine questions from day one), Shown precision (right at the level of detail shown), Coarse to fine and archetypes (shown precision 0.75 day 3, 0.85 week 1 vs 0.55/0.75) (+3 more)

### Community 43 - "Fusion head and channel trust"
Cohesion: 0.22
Nodes (3): Fusion of face, voice, words and body with missing channels (model.FusionHead); personal head shrunk toward a transparent prior (FusionHead.update), Learned channel weights (face 0.51, voice 0.59, words 0.73; start 0.50/0.60/0.80), FusionHead

### Community 44 - "Consent, factory calibration, archetype signature"
Cohesion: 0.28
Nodes (9): GDPR (voice as personal data), CGM: from user calibration to factory calibration, Dexcom G6 (first factory-calibrated real-time CGM), Consent level 2 — research cohort, GDPR, Personal incongruence score (Jensen-Shannon divergence vs personal usual distance), Label-free archetype signature from the first 4 days (usual look of each channel, rate of words-expression disagreement), grouped by k-means, Archetypes built from cohort answers (channel weights and priors per group) (+1 more)

### Community 45 - "Archetype checks"
Cohesion: 0.36
Nodes (8): E30 Archetypes vs one head pooled over the cohort, First synthetic archetype check: 24 consenting synthetic people of three types (serious face, flat voice, masks with words), 6 weeks, 10 seeds; generic vs pooled vs archetype start, Archetypes add nothing over the pooled head (personal baseline already removes constant biases; fits-no-archetype check matched 88% of the unseen type), One fusion head pooled over the cohort: +3 to +5 points in the first week, lasting into week 4, also for an unseen type, Archetypes (future phase, synthetic people only), Archetype match rates: 99% serious face, 100% flat voice, 98% masks with words, 88% unseen smiling face, Archetype demo setup: 24 synthetic people (3 types x 8), 4-day label-free signature, 3 archetypes, pooled-head control, up to 1 question a day, 10 seeds, Weekly accuracy weeks 1-4 by start: generic below pooled, archetype about equal to pooled (e.g. masks with words 0.626 / 0.672 / 0.676 in week 1)

### Community 47 - "Engine demo and tests"
Cohesion: 0.40
Nodes (5): Demo: today 0.57 vs baseline 0.63 vs engine 0.77 accuracy in week 6; 0.94 when speaking, Engine tests (29), incl. loop beats today and no supported moon pattern when none planted, Engine without the signature: generic speech model + body, personal baseline, answers (0.57, right 61% when speaking), Check: engine tests include need gate, prompts, scaffolded questions, answer reliability and the simulations on the open data, Engine demo, 20 synthetic people: week-6 accuracy 0.57 -> 0.77; when speaking 0.68 -> 0.94

## Knowledge Gaps
- **38 isolated node(s):** `soulcal`, `Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin)`, `Rolling baseline recovers after step change (0.581 vs 0.584; fixed 0.541)`, `Baseline per device`, `AI Act Annex III high-risk emotion recognition` (+33 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 215 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `29 — Your voice, your body, your signature: one fixed sentence, three uses` connect `Voice-and-body signatures` to `Voice, vibration and the pulse`, `Speech front end and real-voice check`, `Risks, traps and cold start`, `Signature checks (code)`, `README: voice, vibration and the loop`, `Active questions and decision rule`, `Enrollment details`, `Analogous systems`, `Understanding layer concept`, `Engine input and run`, `Engine overview and commands`, `Question budget experiments`, `Clinical practice`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `SoulEngine` (e.g. with `soulcal: decision and personalization layer on any face, voice and text emotion model plus bracelet signals (baseline, fusion, conformal speak/ask/quiet, memory, corrections, disagreement, pattern graph)` and `ArchetypeModel`) actually correct?**
  _`SoulEngine` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `soulcal`, `Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin)`, `Rolling baseline recovers after step change (0.581 vs 0.584; fixed 0.541)` to the rest of the system?**
  _38 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Recurring situations and question budget` be split into smaller, more focused modules?**
  _Cohesion score 0.060718252499074414 - nodes in this community are weakly interconnected._
- **Why does `30 · The understanding layer` connect `Understanding layer concept` to `Voice, vibration and the pulse`, `Risks, traps and cold start`, `Voice-and-body signatures`, `README: voice, vibration and the loop`, `People who don't know what they feel`, `Coarse to fine results`, `Active questions and decision rule`, `Understanding results`, `Engine demo and tests`, `Analogous systems`, `Answer reliability`, `Understanding layer code`, `Four lenses, one reading`?**
  _High betweenness centrality (0.082) - this node is a cross-community bridge._
- **Should `Voice, vibration and the pulse` be split into smaller, more focused modules?**
  _Cohesion score 0.05627545353572751 - nodes in this community are weakly interconnected._
- **Why does `27 — Voice and vibration: what each is for, and how to integrate them` connect `Voice, vibration and the pulse` to `Recurring situations and question budget`, `Speech front end and real-voice check`, `Risks, traps and cold start`, `Voice-and-body signatures`, `README: voice, vibration and the loop`, `Problem and evidence`, `Analogous systems`, `Archetype and channel checks (code)`, `Engine overview and commands`, `Pulse rhythm code`, `Clinical practice`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._