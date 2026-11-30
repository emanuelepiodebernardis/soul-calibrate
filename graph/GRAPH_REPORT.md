# Graph Report - graph-src  (2026-11-30)

## Corpus Check
- 119 files · ~125,077 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .cff 1)

## Summary
- 1868 nodes · 5397 edges · 79 communities (70 shown, 9 thin omitted)
- Extraction: 83% EXTRACTED · 17% INFERRED · 0% AMBIGUOUS · INFERRED: 919 edges (avg confidence: 0.86)
- Token cost: 202,526 input · 0 output

## Community Hubs (Navigation)
- Lenses code: presentation and traditions
- Voice-and-body signatures
- Cohort pilot and archetype path
- First simulation code
- Experiment plan, risks and checks
- User control and situations
- Signature checks (code)
- Understanding layer concept
- Pulse rhythm code
- Care graph: concerns, processes, programmes
- Engine demo commands
- Ideas from prior work
- Personal baseline and patterns code
- Coarse-to-fine and states simulation
- Situation memory and fusion code
- Engine overview and commands
- App, bridge to people, suggestions
- Enrollment details
- Problem and evidence
- Architecture, labels and consent
- Biofeedback and vibration evidence
- Archetype prototype
- Understanding results
- Care planner code and tests
- Simulation scripts and question budget results
- Care simulation (code)
- README: voice, vibration and the loop
- Analogous systems: sources
- Tarot cards per feeling
- Two layers of care: evidence and results
- Question budget experiments
- Lenses: astrology and personality evidence
- Speech front end checks
- Lenses: reappraisal and situation memory
- When the bracelet pulses: evidence
- Speech front end and real-voice check
- Active questions and decision rule
- Authorship and contributions
- Symbolic lenses and the reflection guardrails
- Engine API map
- Reflection layer guardrails
- Clinical practice
- Question budget and when to ask
- Ideas from prior work: deviation and audit
- Voice and vibration products
- Lenses: autonomy, why and not me
- Fusion head and why it rests on
- Engine input and run
- Recurring situations and question budget
- Open speech models
- Incongruence and masking
- Haptic tuning check
- Astrology reflection code
- What precise means, eight states
- Personal pattern graph and guardrails
- Calm now, prevention and care entry points
- Evaluation: SOUL-Bench
- Public data only (situations results)
- Risks: measurement and confounders
- Random questions and selection bias
- Understanding layer code
- Calm now and support policy (docs)
- README: engine and understanding modules
- Conformal speak, ask, quiet
- Drift and life change
- README: SOUL-Bench and modules
- Understanding layer code (dosing)
- README: signatures and products
- Wellbeing, not diagnosis
- Real-voice sources
- Engine API map: reflection and patterns
- Basic emotions to states
- Channel and haptic checks
- Weekly accuracy
- Accuracy when speaking
- Share of speaking
- soulcal package
- EU AI Act
- Question budget presets

## God Nodes (most connected - your core abstractions)
1. `References` - 89 edges
2. `30 · The understanding layer` - 71 edges
3. `SoulEngine` - 63 edges
4. `README: SOUL-Calibrate` - 60 edges
5. `Reading` - 59 edges
6. `22 — The engine: code Nightlet can run on its own data` - 59 edges
7. `Experiment plan E1-E54` - 53 edges
8. `05 Active questions` - 52 edges
9. `27 — Voice and vibration: what each is for, and how to integrate them` - 52 edges
10. `29 — Your voice, your body, your signature: one fixed sentence, three uses` - 51 edges

## Surprising Connections (you probably didn't know these)
- `Ladder of results on free voice notes (synthetic, 5 seeds x 40 people, 4 states): generic 0.44 -> baseline 0.68 -> daily anchor 0.74 -> 1/2/4 tagged readings 0.80/0.82/0.83` --semantically_similar_to--> `test_personal_baseline_and_answers_help_when_the_speaker_dominates()`  [INFERRED] [semantically similar]
  docs/29-voice-signatures.md → realvoice/tests/test_protocol.py
- `technique: affect labeling` --semantically_similar_to--> `Affect labeling (Lieberman et al., 2007)`  [INFERRED] [semantically similar]
  engine/soulcal/care.py → docs/05-active-questions.md
- `technique: resonance breathing` --semantically_similar_to--> `Heart-rate-variability biofeedback`  [INFERRED] [semantically similar]
  engine/soulcal/care.py → docs/12-clinical-practices.md
- `process: Finding it hard to tell feelings apart or name them` --semantically_similar_to--> `Alexithymia (low emotional awareness; TAS-20)`  [INFERRED] [semantically similar]
  engine/soulcal/care.py → docs/30-understanding-layer.md
- `technique: resonance breathing` --semantically_similar_to--> `Breathing pacer (~6 breaths/min)`  [INFERRED] [semantically similar]
  engine/soulcal/care.py → docs/26-when-to-pulse.md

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
- **The body triggers, the voice decides, the vibration acts: sources ablation, voice teaching body-only moments, voice check-in and per-person pulse tuning** — docs_27_voice_and_vibration_body_triggers_voice_decides_vibration_acts, docs_27_voice_and_vibration_sources_ablation, docs_27_voice_and_vibration_voice_teaches_body_only, docs_27_voice_and_vibration_voice_checkin, docs_27_voice_and_vibration_pulse_tuning_in_code [EXTRACTED 1.00]
- **Calming vibration products surveyed: on-demand vs automatic personal-threshold triggers** — docs_27_voice_and_vibration_doppel, docs_27_voice_and_vibration_emotioncheck, docs_27_voice_and_vibration_nightware, docs_27_voice_and_vibration_lief, docs_27_voice_and_vibration_apollo_neuro, docs_27_voice_and_vibration_touchpoints, docs_27_voice_and_vibration_garmin [EXTRACTED 1.00]
- **Pulse calibrated to the person: live heart rate, interoception and resonance breathing rate, implemented in SupportConfig/SupportPolicy and checked in haptics_sim** — docs_27_voice_and_vibration_calibration_to_live_heart_rate, docs_27_voice_and_vibration_interoception, docs_27_voice_and_vibration_resonance_breathing_rate, engine_soulcal_support_supportconfig, engine_soulcal_support_supportpolicy_breathing_rate, engine_soulcal_haptics_sim_haptics_check [INFERRED 0.85]
- **E31 real-voice check: leave-one-speaker-out protocol on RAVDESS with emotion2vec+ or MFCC encoders, run by realvoice/e31_real_voice.py** — docs_16_experiments_e31, docs_28_speech_front_end_e31_protocol, docs_28_speech_front_end_ravdess, docs_28_speech_front_end_emotion2vec_plus, docs_28_speech_front_end_mfcc_encoder, realvoice_e31_real_voice, realvoice_readme_results_output [EXTRACTED 1.00]
- **Open speech front end feeding the model-agnostic engine: speech to text and speech emotion models produce text and voice probabilities for SoulEngine** — docs_28_speech_front_end_plug_in_pipeline, docs_28_speech_front_end_whisper, docs_28_speech_front_end_parakeet, docs_28_speech_front_end_sensevoice, docs_28_speech_front_end_emotion2vec_plus, docs_22_engine_four_state_adapter, docs_28_speech_front_end_two_signals_one_voice_note [INFERRED 0.85]
- **One fixed sentence, three moments: enrollment, daily anchor, tagged reading -> personal signature** — docs_29_voice_signatures_one_fixed_sentence_three_moments, docs_29_voice_signatures_enrollment, docs_29_voice_signatures_daily_anchor, docs_29_voice_signatures_tagged_reading, docs_29_voice_signatures_personal_signature [EXTRACTED 1.00]
- **Signature wired as the engine's voice channel: replace generic voice, soften (temperature 4), body not counted twice, answered voice notes teach it** — docs_29_voice_signatures_feeds_voice_channel, docs_29_voice_signatures_replaces_generic_voice, docs_29_voice_signatures_softened_temperature4, docs_29_voice_signatures_avoid_double_counting_body, docs_29_voice_signatures_answers_teach_signature, engine_soulcal_engine_soulengine [EXTRACTED 1.00]
- **Scaffolded answers for people who do not know what they feel: ask what it is like, not sure, body first, reliability weighting, simulated by answers_check** — docs_30_understanding_layer_ask_what_it_is_like, docs_30_understanding_layer_not_sure_option, docs_30_understanding_layer_compose, docs_30_understanding_layer_body_first, docs_30_understanding_layer_answer_reliability, docs_30_understanding_layer_answers_check [EXTRACTED 1.00]
- **Four evidence-based ingredients of the understanding layer** — docs_30_understanding_layer_affect_labeling, docs_30_understanding_layer_emotional_granularity, docs_30_understanding_layer_body_mirror, docs_30_understanding_layer_reflection_prompts [EXTRACTED 1.00]
- **Masking detection: words-vs-expression questions and tense recall** — docs_22_engine_masking_questions, engine_examples_demo_words_vs_expression, docs_22_engine_tense_recall, engine_soulcal_engine_soulengine_incongruence, docs_22_engine_quality_gate [INFERRED 0.85]
- **Four lenses saying one reading** — docs_31_lenses_goals_and_sharing_science_lens, docs_31_lenses_goals_and_sharing_feeling_lens, docs_31_lenses_goals_and_sharing_cards_lens, docs_31_lenses_goals_and_sharing_zodiac_lens, docs_31_lenses_goals_and_sharing_canonical [EXTRACTED 1.00]
- **Calibrated pulse support flow** — docs_26_when_to_pulse_pulse_decision_policy, docs_26_when_to_pulse_pulse_gates, docs_26_when_to_pulse_thompson_sampling_rhythm, docs_26_when_to_pulse_micro_randomised_holdout, docs_32_the_app_alerts_table [INFERRED 0.85]
- **Layer-2 care planning pipeline** — docs_33_two_layers_of_care_care_graph, docs_33_two_layers_of_care_concern_sharing_cosine, docs_33_two_layers_of_care_layer2_planner, docs_33_two_layers_of_care_sleep_as_bridge, docs_33_two_layers_of_care_twelve_week_simulation [EXTRACTED 1.00]
- **soulcal personal decision loop (baseline, fusion, situation memory, conformal decision)** — docs_22_engine_personalbaseline, docs_22_engine_fusionhead, docs_22_engine_situationmemory, docs_22_engine_soul_engine_observe, docs_22_engine_soul_engine_learn [EXTRACTED 1.00]
- **Lens layer: traditions, presentation and lens session** — docs_22_engine_traditions, docs_22_engine_presentation, docs_22_engine_lenssession, readme_lenses_goals_sharing [INFERRED 0.85]
- **Governance principles of the roadmap** — docs_17_roadmap_and_governance_numbered_stages, docs_17_roadmap_and_governance_claims_ledger, docs_17_roadmap_and_governance_decision_log, docs_17_roadmap_and_governance_same_harness [EXTRACTED 1.00]
- **The lenses join areas the project already had (card by confirmed word, data element, card direction, week spread)** — docs_31_lenses_goals_and_sharing_card_per_confirmed_feeling, docs_30_understanding_layer_learn_over_weeks, docs_31_lenses_goals_and_sharing_data_element, docs_30_understanding_layer_open_esm_data, docs_31_lenses_goals_and_sharing_reversals_where_fit, docs_31_lenses_goals_and_sharing_direction_question, docs_31_lenses_goals_and_sharing_three_card_weekly_spread, docs_31_lenses_goals_and_sharing_weekly_overview [EXTRACTED 1.00]
- **When to pulse: calibrated decision, gates, held-out moments and per-person rhythm learning in SupportPolicy** — docs_26_when_to_pulse_pulse_follows_reading_rule, docs_26_when_to_pulse_gates, docs_26_when_to_pulse_held_out_moments, docs_26_when_to_pulse_thompson_sampling, engine_soulcal_support_supportpolicy [EXTRACTED 1.00]
- **Who decides: the person, backed by contestability, reflective interpretability, autonomy, acceptance, emodiversity, ESM feedback, self-attribution** — docs_31_lenses_goals_and_sharing_who_decides, docs_31_lenses_goals_and_sharing_contestability, docs_31_lenses_goals_and_sharing_reflective_interpretability, docs_31_lenses_goals_and_sharing_autonomy_sdt, docs_31_lenses_goals_and_sharing_acceptance_negative_emotions, docs_31_lenses_goals_and_sharing_emodiversity, docs_31_lenses_goals_and_sharing_esm_personalised_feedback, docs_31_lenses_goals_and_sharing_self_attribution [EXTRACTED 1.00]
- **One loop: reading, why it rests on, answers weighed per lens, not me, correction** — docs_31_lenses_goals_and_sharing_lens_session, docs_31_lenses_goals_and_sharing_why_it_rests_on, docs_31_lenses_goals_and_sharing_answers_weighed_per_lens, docs_31_lenses_goals_and_sharing_not_me, docs_22_engine_per_channel_explanation, docs_30_understanding_layer_answer_reliability, docs_22_engine_corrections_code [INFERRED 0.85]

## Communities (79 total, 9 thin omitted)

### Community 0 - "Lenses code: presentation and traditions"
Cohesion: 0.05
Nodes (35): A person who does not know what they feel in code: ask what it is like (pleasant? energy?), body first, weigh answers by reliability (understanding.compose, body_first, AnswerReliability; understanding_sim.answers_check), Lenses, goals and sharing in code: one reading in four lenses; goals and sharing that calibrate the engine; direction question and reappraisal before a challenge; weekly overview as score and memory (presentation.configure, present, question, canonical, reappraisal, week_overview; understanding_sim.settings_check), understanding.compose(): turns the two easy answers (valence, energy) into the state, LensSession, lenses_demo(), canonical(), configure(), Plan (+27 more)

### Community 1 - "Voice-and-body signatures"
Cohesion: 0.06
Nodes (35): Voice-and-body signatures (original contribution 17): one fixed sentence for enrollment, daily anchor and tagged readings; wired into the engine as its voice channel (softened, replacing the generic voice reading, body not counted twice) and into the real-voice check, Voice enrollment: three fixed sentences a day; later the same sentence read in a clear state becomes the person's signature, In code: engine/soulcal/anchors.py (SignatureModel.set_anchor), with enrollment and tagged readings, Lexical leakage, The signature as the voice channel in code: softened, replacing the generic voice reading, body not counted twice; answered voice notes become tagged readings (SoulEngine.enroll/anchor/tag, Reading.voice_features, EngineConfig.signature*, signature_difference()), Voice-and-body signatures in code (anchors.SignatureModel, .difference()): enrollment, daily anchor, tagged readings; what changes in the person, The 5-second evening anchor is the cheapest, most valuable feedback (3 evenings a week costs 7-12 points), Signature accuracy week 3 / week 6: light 0.72/0.74, standard 0.75/0.82, fast 0.82/0.86 (+27 more)

### Community 2 - "Cohort pilot and archetype path"
Cohesion: 0.06
Nodes (52): Coarse to fine, cohort learning and archetype prototype (original contribution 13), CGM: from user calibration to factory calibration, Dexcom G6 (first factory-calibrated real-time CGM), E19 Cohort transfer, E29 Level of detail per reading, E30 Archetypes, A private cohort helps everyone (0.550 -> 0.590 for users never asked), E. Cohort transfer (0.550 -> 0.590 with 50 users; full loop 0.652) (+44 more)

### Community 3 - "First simulation code"
Cohesion: 0.11
Nodes (33): main(), style(), summarise(), make_population(), _neighbour(), SimConfig, state_from_affect(), User (+25 more)

### Community 4 - "Experiment plan, risks and checks"
Cohesion: 0.09
Nodes (55): Checks: gain of voice over words (B4 vs B1), conflict accuracy, per-source ablation, Cold start, Face signal risk, Novelty during enrollment, Before the interview: synthetic simulation of E1/E2/E3/E4/E9/E19/E20-like experiments, Claims ledger (days 1-30), CREMA-D, 16 — Experiment plan: where it works and where it does not (+47 more)

### Community 5 - "User control and situations"
Cohesion: 0.09
Nodes (25): main(), mean_runs(), main(), run(), prediction_sets(), answer(), configure_states(), exp_life_change() (+17 more)

### Community 6 - "Signature checks (code)"
Cohesion: 0.10
Nodes (21): The signature inside the engine (4 seeds x 25 people): public approach 0.41/52%, engine without signature 0.57/61%, + enrollment and anchor 0.67/74%, + 3 tagged 0.75/81%, default 0.81/88%; added instead of replacing 0.65/70%; not softened 0.71/75%, engine_check(), _person(), _reading(), simulate(), _to_reading(), EngineConfig, SoulEngine (+13 more)

### Community 7 - "Understanding layer concept"
Cohesion: 0.11
Nodes (42): Naming the feeling (affect labeling) lowers amygdala response and distress, Alexithymia (low emotional awareness; TAS-20), answers_check simulation on the 462 real profiles: hard quarter vs others, 3 seeds (python -m soulcal understanding), Ask what it is like, not its name: pleasant or unpleasant first (valence), then a lot of energy or little, with 'not sure' always allowed, Emotional awareness improves with training (interventions reduce alexithymia, g = -0.52; mindfulness lowers TAS-20 by ~5 points), The body comes first: shared bodily maps of emotions; interoceptive awareness predicts alexithymia; skills-based body-awareness training works best, understanding.body_first(): says what the bracelet and voice show before the question, then "where do you feel it?", Interoception, the body as a mirror: heartbeat-synchronised wrist vibration; signature shown back and the heartbeat pulse (+34 more)

### Community 8 - "Pulse rhythm code"
Cohesion: 0.12
Nodes (18): Rhythm chosen per person by Thompson sampling on the measured effect (SupportPolicy), Pulse tuning in support.py: slow heartbeat at 80% of the current heart rate, never above 90%; breathing pacer starts at 6/min and learns resonance rate by Thompson sampling over 4.5-7 on a separate random stream, app_use_check(), checkin_check(), _mask(), _score(), Decision, _Arm (+10 more)

### Community 9 - "Care graph: concerns, processes, programmes"
Cohesion: 0.16
Nodes (37): Pauley et al. 2021, concern: I feel low, things have lost their taste, concern: I have sudden waves of panic, concern: I sleep badly, concern: Being with people makes me anxious, concern: I'm under constant stress, concern: I worry a lot and can't stop, graph() (+29 more)

### Community 10 - "Engine demo commands"
Cohesion: 0.13
Nodes (24): seconds_per_week(), anchors_check(), bench_table(), _only(), _running_average(), _score(), soul_bench(), frontend_check() (+16 more)

### Community 11 - "Ideas from prior work"
Cohesion: 0.08
Nodes (31): RinDig open-source projects, RinDig open-source projects (inspiration for docs/14 and docs/17), Diagnostic drift of language, Affect Grid, AuditEngine (RinDig), 14 — Reading audit: testing the words, not only the model, Non-diagnostic language battery, Persona invariance battery (+23 more)

### Community 12 - "Personal baseline and patterns code"
Cohesion: 0.11
Nodes (14): PersonalBaseline, _bh(), factors_for(), find_patterns(), _fisher_two_sided(), Link, report(), _table() (+6 more)

### Community 13 - "Coarse-to-fine and states simulation"
Cohesion: 0.11
Nodes (17): Days to 0.80/0.85/0.90 per budget (0.90 in 23/11/8/7 days), SPEED.md — Personalization speed per question budget (results), main(), aggregate(), fmt(), main(), curves(), main() (+9 more)

### Community 14 - "Situation memory and fusion code"
Cohesion: 0.08
Nodes (8): Words vs expression: 29 questions, 48% at real masking (masking 9% of readings), EMA, calibrate_thresholds(), _js_bits(), _softmax(), context_vector(), feature_vector(), SituationMemory

### Community 15 - "Engine overview and commands"
Cohesion: 0.09
Nodes (31): soulcal archetypes command (future phase, synthetic cohort), soulcal channels command (voice, words, face, body), Concept-to-code map, Conformal set, speak / ask / quiet, daily question budget (SoulEngine.observe); adaptive per-person thresholds (SoulEngine._learn), Demo: today 0.57 vs baseline 0.63 vs engine 0.77 accuracy in week 6; 0.94 when speaking, 22 — The engine: code Nightlet can run on its own data, Drift trigger: conformal test martingale (PersonalBaseline._martingale_step), Engine tests (31), incl. loop beats today and no supported moon pattern when none planted (+23 more)

### Community 16 - "App, bridge to people, suggestions"
Cohesion: 0.08
Nodes (32): Synthetic pulse check (python -m soulcal support), Bridge to people: when distress lasts (10 days in a row of mostly negative readings) the prompt points to a person, never to more time in the app, understanding.NeedGate: watches share of negative readings and swaps of confidently separated negative states; decides only the bridge to a person, The step towards a person is precise: 12-16% of people who need it, about 0.1% of people doing well, 31 · Lenses, goals and sharing, Astrology elements, modalities and big three, The bridge to people when hard days last is always on, whatever the goal or sharing, Bridge to people when hard days last (+24 more)

### Community 17 - "Enrollment details"
Cohesion: 0.14
Nodes (33): Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin), 02 Enrollment (entry calibration), Ihori et al. 2025 in-context personalization (NTT), Islam & Washington self-supervised personal pre-training, Meta-PerSER (Interspeech 2025), Triantafyllopoulos et al. 2022 speaker enrolment, Trap: baseline absorbs anomalous days (normalising long stress), Baseline per device (+25 more)

### Community 18 - "Problem and evidence"
Cohesion: 0.10
Nodes (28): Barrett et al. 2019 (faces not reliable emotion read-outs), Cold start, 00 The problem, Fisher, Medaglia & Jeronimus 2018 (group-to-individual generalisability), Koch et al. 2026 in-the-wild smartphone voice study, Audio-language models follow words not voice (LISTEN, VoxParadox), Missing labels, Moving reference (people change over weeks) (+20 more)

### Community 19 - "Architecture, labels and consent"
Cohesion: 0.10
Nodes (26): 01 Architecture of SOUL-Calibrate, 03 Session anchor (5 seconds), openSMILE eGeMAPS features (88) computed on phone, Signal quality check (HNR, voice detected), Labels weighted by answer reliability, EU AI Act Article 5(1)(f), 09 Privacy and regulation, Federated learning with differential privacy (Gboard) (+18 more)

### Community 20 - "Biofeedback and vibration evidence"
Cohesion: 0.11
Nodes (30): HRV biofeedback (Goessl et al., 2017), Breathing pacer (~6 breaths/min), Miri et al. 2020, Paredes et al. 2018, Slow heartbeat rhythm: heartbeat-like vibration at 80% of the person's heart rate at that moment, never faster, Apollo Neuro: on-demand or scheduled patterned waves by mode (calm, sleep, focus); small double-blind placebo-controlled crossover HRV trials, doppel: on-demand heartbeat-like vibration slower than resting heart rate; smaller arousal rise and less anxiety before a speech (Azevedo et al., 2017), EmotionCheck (research): false slow heart-rate feedback on the wrist during a stress task; 67 participants, anxiety regulated (Costa et al., 2017) (+22 more)

### Community 21 - "Archetype prototype"
Cohesion: 0.11
Nodes (15): Archetypes from a consenting cohort, new people matched after a few days (archetypes.fit, ArchetypeModel.start_engine; future phase, prototype), First synthetic archetype check: 24 consenting synthetic people of three types (serious face, flat voice, masks with words), 6 weeks, 10 seeds; generic vs pooled vs archetype start, Archetype demo setup: 24 synthetic people (3 types x 8), 4-day label-free signature, 3 archetypes, pooled-head control, up to 1 question a day, 10 seeds, Archetype, ArchetypeModel, fit(), _js(), _kmeans() (+7 more)

### Community 22 - "Understanding results"
Cohesion: 0.10
Nodes (29): Answers results: hard quarter right answers 0.75 -> 0.89 (0.82 conservative) with what-it-is-like questions, 0.92 with body first; gap to others 10 points -> 1-3; reading +4-5 points, level with others, Lowest quarter of differentiation: answers right 75% vs 85% for the others, Understanding layer results: tense/low confusion 0.30 -> 0.17 (0.24 conservative), negative affect -10% (-4%) for people who need it; ~4 prompts a week vs ~1 for people doing well, Finding: people with more negative affect tell their negative emotions apart less well (Spearman rho = -0.27, p < 1e-8), 'Needs it': top quarter of negative affect or bottom quarter of differentiation (42% of people; overlap 8%, two different needs), Negative-emotion differentiation (1 minus the mean correlation between negative emotions), Open experience-sampling data: 462 people with 30+ prompts from five studies (archive jmbh/EmotionTimeSeries); person-level summaries only (esm_profiles.json, sim/esm/extract_profiles.py), Two rounds of simulation on the 462 real profiles (understanding_sim.py, 8 weeks, 3 seeds): round 1 effects as reported, round 2 conservative (+21 more)

### Community 23 - "Care planner code and tests"
Cohesion: 0.11
Nodes (20): Experiments E49-E54, above_cutoff(), CarePlan, clusters_of(), Intake, leverage(), overlap(), plan() (+12 more)

### Community 24 - "Simulation scripts and question budget results"
Cohesion: 0.11
Nodes (11): Figure 13: sharing and goal (sim/results/fig13_sharing.png), Figure 13: sharing and goal (fig13_sharing.png), plot_answers.py: draws figure 12 from understanding.json, plot_sharing.py: draws figure 13 from lenses.json, main(), main(), main(), main() (+3 more)

### Community 25 - "Care simulation (code)"
Cohesion: 0.16
Nodes (16): ablation(), Assumptions, calibrate_floor(), calibration_check(), _capacity(), _gain(), _population(), _Prog (+8 more)

### Community 26 - "README: voice, vibration and the loop"
Cohesion: 0.11
Nodes (24): SOUL (State Observation & Understanding Layer), Speaker recognition enrollment, Voice and body together beat either alone (0.82 vs voice 0.69, body 0.65): the signature is multimodal by design, Clinical methods for timing and testing (JITAI, MRT, outcome monitoring, HRV biofeedback, alarm fatigue), Decision with a guarantee (speak / ask / stay quiet), README: SOUL-Calibrate, Enrollment, Experiment plan E1-E48, each with what would prove it wrong (+16 more)

### Community 27 - "Analogous systems: sources"
Cohesion: 0.11
Nodes (28): Fitbit Body Response, BCI cross-subject/cross-session transfer learning, 11 — Analogous systems in other fields, Empatica Embrace wearable seizure detection, Fitbit Body Response (Google), Gboard federated learning with differential privacy, Tazarv et al. (2023) stress detector with ask-when agent, Abdel-Ghaffar et al. (2025) Fitbit Body Response (+20 more)

### Community 28 - "Tarot cards per feeling"
Cohesion: 0.09
Nodes (25): Cards and stars in code: Waite-Smith tarot (card per confirmed feeling, reversals only where they fit, three-card weekly spread), elements, modalities, moon sign; the sign beside the data element (traditions.card_for, week_spread, chart, data_element, mirror, population_elements), A reflective question on every card, the way some therapists use a daily card as a prompt, Five of Cups (sad; also the low state): "what is still standing behind you?", Five of Pentacles (lonely), Five of Wands (frustrated), Four of Cups (flat), Four of Swords (tired), Knight of Swords (restless) (+17 more)

### Community 29 - "Two layers of care: evidence and results"
Cohesion: 0.10
Nodes (26): 33. Two layers of care: keeping an eye, and going deeper, Barlow et al. 2017 (Unified Protocol), Care graph (concerns, processes, techniques, programmes, checks), Concern sharing by process-profile cosine (>=0.45), Connor et al. 2001 (Mini-SPIN), Freeman et al. 2017 (OASIS), Henry et al. digital CBT-I, Johansson et al. 2012 (+18 more)

### Community 30 - "Question budget experiments"
Cohesion: 0.10
Nodes (27): Question budget and personalization speed (original contribution 11): light / standard / fast, chosen hours, free notes, E24 Personalization speed, E25 Burden by preset, E26 Free notes, Ambiguous moments beat random moments at every budget (0.92 vs ~0.80 plateau), 23 — How many questions: budget, timing and personalization speed, Harder engine demo check (week 6: 0.63 none, 0.77 1/day, 0.81 2-3/day), Experiments E24-E26 (presets on real users, answer rate/drop-out, notes vs questions) (+19 more)

### Community 31 - "Lenses: astrology and personality evidence"
Cohesion: 0.09
Nodes (25): Astrology use surveys: Pew 2024, 30% of US adults consult astrology, tarot or a fortune teller yearly (mostly for fun); Harris Poll 2024, ~a third say astrology helps them understand themselves (31%) or reflect (30%), Big Five, Big Five predicts life outcomes about twice as well as MBTI-style types, Cards (tarot) lens, Birth charts do not predict personality: astrologers cannot match charts to personality tests (Carlson 1985), Theory of constructed emotion (Barrett), Feeling lens, Confirmed feeling to tarot card mapping (+17 more)

### Community 32 - "Speech front end checks"
Cohesion: 0.13
Nodes (21): Strong open speech models as the front end, calibration on top (original contribution 16), E31 First check on real voice, 28 — Listening well from day one: open speech models as the front end, Check E31: on real voice with emotion2vec+ as front end, the personal baseline and a few answers per speaker beat the generic head and the zero-shot scores on held-out recordings of each speaker, E31 protocol: leave one speaker out; half of the held-out speaker's clips are the calibration pool, half the test; zero-shot, generic head, + personal baseline (unlabeled), + 2/4/8/16 answers, D. Synthetic check of stronger front ends (x1.5, x2, x3 clarity, personal habits unchanged; 5 seeds x 20 people, weeks 5-6): generic 0.62/0.74/0.82/0.91, with calibration 0.77/0.85/0.90/0.96, gain +0.16/+0.11/+0.08/+0.05, MFCC encoder (no download) as alternative to emotion2vec+, RAVDESS dataset (24 speakers, 8 emotions mapped to the four states), or any CSV of path, speaker, label (+13 more)

### Community 33 - "Lenses: reappraisal and situation memory"
Cohesion: 0.11
Nodes (25): Situation memory in code (model.SituationMemory): time, day and what the channels say, The reading barely changes (0.68 -> 0.69): better labels help the person more than the model, Arousal reappraisal: saying 'I am excited' before a stressful task raises excitement and performance vs 'I am calm', with no drop in anxiety (Brooks 2014); high to high arousal, Autonomy as a basic need: technology that supports it supports wellbeing (self-determination theory; Peters, Calvo & Ryan 2018); the person sets the direction with goal, sharing and their own words ("calmer evenings"), Direction of energy (pushing vs holding back), Direction question: after high energy, 'is it pushing you forward or holding you back?', Critique (Polman & Borkoles): anxiety cannot by definition be facilitative; met here because the same arousal becomes excitement, not because anxiety is good, Elite and non-elite swimmers report the same anxiety intensity, but elite read it as more helpful (Jones, Hanton & Swain) (+17 more)

### Community 34 - "When the bracelet pulses: evidence"
Cohesion: 0.10
Nodes (20): 26 — When and how the bracelet should pulse, Azevedo et al. 2017 (Scientific Reports), When to pulse: pulse on a sure 'tense', offer when 'tense' is among the options, nothing for calm, energized, low or quiet, E32 pulse experiment, 20% of eligible moments held out at random: a micro-randomised trial inside the product, Pulse effect: heart-rate and HRV recovery with a pulse minus the person's recovery without one; optional one-tap 'did it help?', One line on screen with the pulse; calm voice off by default (people are often not alone), Slow heartbeat rhythm (80% of heart rate) (+12 more)

### Community 35 - "Speech front end and real-voice check"
Cohesion: 0.15
Nodes (15): encode(), encode_emotion2vec(), encode_mfcc(), evaluate(), _head(), load_csv(), main(), _normalise() (+7 more)

### Community 36 - "Active questions and decision rule"
Cohesion: 0.16
Nodes (23): Active questions, Affect labeling (Lieberman et al., 2007), Class-conditional (per-state) conformal calibration, Conformal prediction set as question options, Clinical skills training: naming emotions (DBT), 05 Active questions, Emotional granularity (Hoemann, Barrett & Quigley, 2021), Just-in-time adaptive intervention (JITAI) framework (+15 more)

### Community 37 - "Authorship and contributions"
Cohesion: 0.13
Nodes (8): Emanuele De Bernardis, Lenses, goals and sharing (original contribution 19): one reading in four lenses (science, feeling, cards, zodiac); goal calibrates what is switched on, sharing alone sets the questions; direction question and reappraisal of high-energy tension before a challenge; weekly overview as score and memory, MIT License, Nightlet SOUL layer, What 'precise' means, and eight states (original contribution 12), Simulation of the loop with synthetic users, The understanding layer (original contribution 18): the reflective part of SOUL as a way in rather than a signal (from the conversation with Nightlet's founder); prompts at hard moments to name, feel and see one's states, dosed by moment, bridge to people; checked on 462 real people from five open ESM studies, Two layers of care

### Community 38 - "Symbolic lenses and the reflection guardrails"
Cohesion: 0.15
Nodes (22): Cards and stars as people read them, joined to the engine (original contribution 20): Waite-Smith tarot and astrology elements and moon sign; card chosen by the reading, sign beside the data element; one loop: what it rests on, answers weighed per lens, the person sets the direction, Separation of layers battery (astrology vs measured), One loop in code: engine reading said in the lens, why it rests on, answers weighed per lens, "not me" (lens_session.LensSession; SoulEngine.answer(..., weight); understanding_sim.lens_pull_check), understanding.AnswerReliability: weighs each answer by how often this person agrees with confident readings (one-person Dawid & Skene), Answer weighting by per-lens reliability, Answers weighed per lens: asked in the lens, mapped back, composed into a state and taught to the engine (SoulEngine.answer(..., weight)), weighted by how far this person's answers can be trusted in this lens, 31 · One reading, many ways to see it: lenses, goals and sharing, A lens costs the reading little: under 3 points even with 30% of answers pulled (body and voice keep it honest); weighing answers adds 0.6 to 2.3 points; real pull size unknown (E47) (+14 more)

### Community 39 - "Engine API map"
Cohesion: 0.09
Nodes (21): Decision.contributions, model.FusionHead, FusionHead.update, lens_session.LensSession, baseline.PersonalBaseline, PersonalBaseline._martingale_step, presentation (configure, present, reappraisal, week_overview), PRESETS (+13 more)

### Community 40 - "Reflection layer guardrails"
Cohesion: 0.13
Nodes (18): Reflection layer (moon phase, moon sign, sun sign; astro.py), Barnum effect: generic descriptions feel personal to almost everyone, Symbolic lens on prompts (weather, seasons, astrology), chosen by the person, Astrology elements: fire drive, quick to flare and let go; earth steady, slow to change; air talks feelings through; water feels deeply, in tides, Astrology modalities: cardinal starts things, fixed holds on, mutable adapts, Barnum effect, The big three: sun is identity, moon the emotional nature, rising how one meets the world, A feeling said in elements: worried is air with racing thoughts, sad water running low, tired earth heavy and slow, excited fire catching (+10 more)

### Community 41 - "Clinical practice"
Cohesion: 0.18
Nodes (14): Prompt as clinical alarm (alarm fatigue), 12 — What clinical practice already knows, HeartSteps trial, Answer rate (bridge node), Weekly review, Pulse gates: bracelet worn, no strong movement, at most 3 a day and 90 minutes apart, only in the user's hours (question budget applied to the wrist), Bos et al. (2022) early warning signals in bipolar disorder, Chromik et al. (2022) alarm fatigue in intensive care (+6 more)

### Community 42 - "Question budget and when to ask"
Cohesion: 0.17
Nodes (20): Hard daily question budget, Cold start: 10-20 labels for the head; head adds 2-8 points between 5 and 40 answers, Too many questions, Per-state (class-conditional) conformal calibration, B. Ambiguous vs random question moments (no clear difference), A budget is not optional (ask at 3 moments in 4 with a generic model), C. Conformal sets (coverage 0.905; ambiguous at 76% of moments), 18 — Simulation: what the method does on synthetic users (+12 more)

### Community 43 - "Ideas from prior work: deviation and audit"
Cohesion: 0.18
Nodes (8): Calibration vs representation diagnosis, Integer additive model on bracelet, Assist_CLI-V2 repository, 13 — Ideas reused from the author's prior work, efficient-on-device-ai repository, IDS-KAN repository, kan-ids-v2 repository (KAN-IDS drift-adaptation study), sentineledge-core repository

### Community 44 - "Voice and vibration products"
Cohesion: 0.20
Nodes (16): Amazon Halo Tone: always-on band microphones analysing tone of voice; criticised for privacy, microphones removed, line discontinued 2023 (always-on listening costs trust), Bracelet always on, app used in a share of moments: accuracy 0.77/0.69/0.62/0.51 at 100/50/25/10% app use, 27 — Voice and vibration: what each is for, and how to integrate them, E33: voice check-ins at body-only moments with an aroused body (response rate, tense moments reached, felt intrusiveness), How it fits together: bracelet reads body vs baseline; voice and words give direction and teach body-only moments; voice-note invitation on aroused body; pulse tied to heart or breathing when sure of tension; recovery on held-out moments tunes rhythm and rate, How others use voice (Nightlet episodic voice, Amazon Halo Tone, Kintsugi), The less the person talks, the fewer tense moments the pulse can reach (76% -> 13%), while pulse precision stays high: the rule waits rather than guessing, Voice check-in: at a body-only moment with an aroused body and possible tension, invite a 5-second voice note, at most once a day (tense moments reached 28% -> 46% with ~1.9 invitations a week) (+8 more)

### Community 45 - "Lenses: autonomy, why and not me"
Cohesion: 0.15
Nodes (13): AI Act Annex III high-risk emotion recognition, E48 Why and not me (randomised): "this rests on..." raises trust that the reading makes sense, with a lower "not me" rate over time; refuted by no difference in trust or contest rate, One-tap "not quite" corrections (SoulEngine.correct), Accepting negative emotions predicts better psychological health months later (Ford et al. 2018): the week is described, not graded, Contestability: a requirement for AI that affects people (EU AI Act); the answers are the ground truth, Weekly personalised feedback from experience sampling reduced depressive symptoms in a randomised trial (Kramer et al. 2014): the system shows personal patterns, the person interprets them, Not me correction, Reflective interpretability in AI mental-health support (Pendse et al. 2025): the person judges whether the reading makes sense, seeing what it rests on (+5 more)

### Community 46 - "Fusion head and why it rests on"
Cohesion: 0.15
Nodes (4): Fusion of face, voice, words and body with missing channels (model.FusionHead); personal head shrunk toward a transparent prior (FusionHead.update), Explanation: evidence per channel for each reading (Decision.contributions), Learned channel weights (face 0.51, voice 0.59, words 0.73; start 0.50/0.60/0.80), FusionHead

### Community 47 - "Engine input and run"
Cohesion: 0.21
Nodes (8): Input format: soulcal/schema.py (CSV columns or Reading objects), basic_emotions_to_states(), _num(), _probs(), read_csv(), write_csv(), test_basic_emotions_map_to_four_states(), test_csv_round_trip()

### Community 48 - "Recurring situations and question budget"
Cohesion: 0.26
Nodes (16): Ambiguous-moment timing helps when situations recur, E20 Recurring situations, Choosing when to ask helps when situations recur (tie with drifting mood, ambiguous wins with recurring situations), Closed questions beat open ones; plausible set narrows 2.4 -> 1.4 states in a week, F. Recurring situations (0.504 -> 0.751 -> 0.863; 0.892 after one answer), Adaptive conformal inference on the person's own answers (partial fix), Calibration week (7 days, max 1 question/day), Closed questions beat open questions (0.863 vs 0.794) (+8 more)

### Community 49 - "Open speech models"
Cohesion: 0.23
Nodes (16): Audio events (a laugh, a sigh, crying) as a natural next input, CosyVoice (FunAudioLLM): open text-to-speech, the open counterpart for generating speech; only matters for the optional calm voice, not for reading, ElevenLabs Scribe (commercial): speech to text in 90+ languages with non-speech event tags; a cloud reference point (ElevenLabs is best known for generating speech, not reading people), emotion2vec / emotion2vec+: open speech-emotion foundation model, tested across 10 languages; emotion2vec+ gives emotion scores directly; the how-it-is-said channel plus embeddings for a personal head, Handy (MIT, open source): offline speech-to-text app built on Whisper, Parakeet and others incl. SenseVoice; example of on-device transcription to fork, does not generate speech, Open models that understand speech well (speech to text and speech emotion as the front end), Parakeet (NVIDIA): speech to text, offline, Plug-in pipeline: on-device voice note -> speech to text (Whisper/Parakeet/SenseVoice) -> text emotion model -> text probabilities; speech emotion (emotion2vec+/SenseVoice SER) -> voice probabilities; bracelet HR, HRV, skin temperature, movement -> SoulEngine (+8 more)

### Community 50 - "Incongruence and masking"
Cohesion: 0.18
Nodes (12): Masking (words vs face or voice), E21 Words vs expression, Empathic prompting (prompt-level incongruence handling), Learning whether the person masks or has a serious face, RinDig AuditEngine, Dragut et al. (2026) Evaluating multimodal emotion recognition in proactive conversational agents, Hoque & Picard, Acted vs. natural frustration and delight, Section: Recurring situations and incongruence (20, 21) (+4 more)

### Community 51 - "Haptic tuning check"
Cohesion: 0.25
Nodes (12): The body triggers, the voice decides, the vibration acts (original contribution 15): voice moments teach body-only moments, voice check-in, pulse tied to live heart rate and resonance breathing, soulcal haptics command (tuning the pulse), Haptics synthetic check (assumed effects): heartbeat at 80% of live HR 0.72 vs fixed 60/min 0.53 vs 80% of resting HR 0.35; learned resonance breathing 0.81 in last 8 moments vs fixed 6/min 0.71, Tuning the pulse to each person (synthetic; the effects are assumptions from the literature), Rhythm results: fixed 60/min 0.53 (3.3% faster than the heart), 80% of resting HR 0.35, 80% of live HR 0.72, fixed 6/min breathing 0.71, learned resonance 0.73 (0.81 last 8), rhythm and rate learned 0.73 (0.81), Haptics setup: 5 seeds x 200 people, 24 tense moments each; effect = calming effect of one pulse (1.0 = full), _add(), breathing_effect() (+4 more)

### Community 52 - "Astrology reflection code"
Cohesion: 0.30
Nodes (8): moon_age_days(), moon_longitude(), moon_phase(), moon_sign(), reflection_factors(), sun_sign(), _utc(), test_astro_reference_dates()

### Community 53 - "What precise means, eight states"
Cohesion: 0.25
Nodes (13): What 'precise' means: agreement with the state the person would choose, per reading and per person (not intensity, mixed states or causes yet), E27 Four vs eight states, 24 — What "precise" means, and what happens with eight states, Eight states on the valence x arousal circumplex (intermediate states; chance 0.125), Experiments E27-E28 (four vs eight agreement and within-one; answers needed per user), Old question rule (ask only when 2-3 plausible) almost never fires with eight states (1.2 questions, 0.324), Eight states need ~50% more answers and ~twice the time (0.90 in 12 days instead of 8 at 2/day), Wide-question fix: offer the 3 most likely when more are plausible (ask_wide; 0.737 at 1/day, 0.841 at 2/day) (+5 more)

### Community 54 - "Personal pattern graph and guardrails"
Cohesion: 0.22
Nodes (14): Four factor layers: context, body, expression, reflection, Guardrail: Fisher exact test + Benjamini-Hochberg FDR 10%, Moon links significant on all data but failed correction and replication (no planted effect), Personal pattern graph (factor -> state links per person), Pattern graph written in project-map format (graph/build_map.py), Guardrail: discovery on first half, replication on second half (same direction), Supported vs exploratory links (exploratory never shown as finding), Personal patterns: demo-user (+6 more)

### Community 55 - "Calm now, prevention and care entry points"
Cohesion: 0.15
Nodes (11): Calm now button, Calm now screen (panic button), Buntrock et al. 2024 (Lancet Psychiatry), Layer 1 — keeping an eye, soulcal — the SOUL-Calibrate engine (README), SOUL-Calibrate engine (soulcal), Voice-and-body signatures (enroll/anchor/tag), layer1_offers() (+3 more)

### Community 56 - "Evaluation: SOUL-Bench"
Cohesion: 0.29
Nodes (12): Check: questions/day, answer rate, 'none of these' share, per-state coverage, gain per question, Claims ledger, 08 Evaluation: SOUL-Bench, Seven evaluation questions (answers needed, baseline gain, questions saved, voice vs words, coverage, drift, proximal calm), Where it may fail: flat voices, same-answer users, rare states, Label efficiency: area under the answers -> accuracy curve, Model ladder B0-B6, Split by person and in time (+4 more)

### Community 57 - "Public data only (situations results)"
Cohesion: 0.26
Nodes (12): G. Public data only (Nightlet's constraint): gain +0.36, +0.38, +0.40 as public data differ more from users, Field narrows: plausible states 2.4 on day 1 to 1.4 by day 7, Nightlet data constraint (shared model on public data only), Situation stability sensitivity, Spill-over to unasked situations (0.620 vs 0.519), Table F: coverage after personalization, with and without ACI (0.855 -> 0.881 random; 0.930 ambiguous), Recurring situations: does a question improve the next reading of the same situation?, Recurring situations: policy and question-type results table (+4 more)

### Community 58 - "Risks: measurement and confounders"
Cohesion: 0.22
Nodes (10): Measurement reactivity, Physiological confounders (exercise, caffeine, alcohol, cycle, medication), No strong emotion without neutral alternative; randomised option order, Rule out movement (accelerometer) before interpreting heart rate, 10 — Risks and failure modes, Leading questions, Measurement reactivity, Person leakage in evaluation (+2 more)

### Community 59 - "Random questions and selection bias"
Cohesion: 0.22
Nodes (11): 5-10% of questions at random ordinary moments (selection bias), Alarm fatigue (prompts), Selection bias (questions only at anomalous moments), E23 recovery after a life change (with/without one-tap corrections), Problem 2: a life change makes old answers wrong, One-tap 'not quite' corrections (fix that works), What it means for the product (6 rules), Nightlet should say so after repeated corrections instead of insisting (+3 more)

### Community 60 - "Understanding layer code"
Cohesion: 0.42
Nodes (3): NeedGate, _person_run(), test_need_gate_and_prompts()

### Community 61 - "Calm now and support policy (docs)"
Cohesion: 0.25
Nodes (8): SupportConfig.heartbeat_ratio / learn_resonance, support.SupportPolicy, SupportPolicy.calm_now, FDA De Novo DEN200033 NightWare, Shaffer, Meehan (2020) resonance frequency assessment, Bracelet pulse support, Calm now button, Tuning the pulse (live heart rate, resonance breathing)

### Community 62 - "README: engine and understanding modules"
Cohesion: 0.22
Nodes (7): understanding (NeedGate, granularity_index, prompt, AnswerReliability), understanding_sim, Astrology reflection layer, False-discovery correction and replication, Figure 11: understanding layer (fig11_understanding_layer.png), Personal pattern graph (context, body, expression, astrology reflection layer), Understanding layer

### Community 63 - "Conformal speak, ask, quiet"
Cohesion: 0.33
Nodes (5): calibrate(), coverage(), decide(), _quantile(), test_decision_rule()

### Community 64 - "Drift and life change"
Cohesion: 0.39
Nodes (8): Broken guarantee (personal memory changes probabilities), Life change (situation memory), E22 Coverage after personalization, E23 Life change, H. New problems: coverage 0.855 random / 0.881 adaptive conformal / 0.930 ambiguous; one-tap corrections recover life change 0.649 -> 0.711, Personal memory (Gaussian kernel over stored answers), Problem 3: two personal models must not compete (head then memory), Gibbs & Candès (2021) Adaptive Conformal Inference Under Distribution Shift (NeurIPS)

### Community 65 - "README: SOUL-Bench and modules"
Cohesion: 0.25
Nodes (8): SOUL-Bench ladder B0-B6, bench.soul_bench, anchors.SignatureModel module: voice-and-body signatures from one fixed sentence (enrollment, daily anchor, tagged readings); what changes in the person, presentation module: one reading in four lenses, goals and sharing that calibrate the engine, the direction question and reappraisal before a challenge, the weekly overview as score and memory, SOUL-Bench, soulcal bench: SOUL-Bench ladder B0-B6 on any readings with self-reports, soulcal engine (engine/soulcal, numpy-only Python package), understanding module: need gate, granularity index, reflective prompts with an optional lens; checked on 462 people from open ESM data

### Community 66 - "Understanding layer code (dosing)"
Cohesion: 0.29
Nodes (3): Understanding layer in code: a finer word, the body mirror, a reflective question, a weekly story, a bridge to people; dosed at hard moments; need gate for the bridge (understanding.NeedGate, granularity_index, prompt; understanding_sim.understanding_check on open ESM data), granularity_index(), prompt()

### Community 67 - "README: signatures and products"
Cohesion: 0.33
Nodes (5): anchors.SignatureModel, Amazon Halo Tone (discontinued 2023), Amazon always-listening band, Session anchor (5 seconds), Voice-and-body signature

### Community 68 - "Wellbeing, not diagnosis"
Cohesion: 0.53
Nodes (5): Kintsugi case, The medical line: name states, never conditions, Kintsugi: short prompted free-form voice answer (~25 s) screened for depression in 14,898 adults, sensitivity 71% (a short prompted sample carries signal), Behavioral Health Business (2026) Kintsugi closes, Mazur et al. (2025) AI-based voice biomarker tool for moderate to severe depression (Annals of Family Medicine)

### Community 69 - "Real-voice sources"
Cohesion: 0.40
Nodes (5): Livingstone, Russo (2018) RAVDESS, Radford et al. (2023) Whisper, realvoice/e31_real_voice.py (E31), Open speech models (Whisper, Parakeet, SenseVoice, emotion2vec+), RAVDESS

## Knowledge Gaps
- **116 isolated node(s):** `soulcal`, `Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin)`, `Rolling baseline recovers after step change (0.581 vs 0.584; fixed 0.541)`, `Baseline per device`, `Persona invariance battery` (+111 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 342 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `References` connect `Analogous systems: sources` to `Cohort pilot and archetype path`, `Understanding layer concept`, `Ideas from prior work`, `Enrollment details`, `Problem and evidence`, `Architecture, labels and consent`, `Biofeedback and vibration evidence`, `Two layers of care: evidence and results`, `Lenses: astrology and personality evidence`, `When the bracelet pulses: evidence`, `Active questions and decision rule`, `Authorship and contributions`, `Symbolic lenses and the reflection guardrails`, `Engine API map`, `Clinical practice`, `Voice and vibration products`, `Open speech models`, `Incongruence and masking`, `Calm now and support policy (docs)`, `Drift and life change`, `README: signatures and products`, `Wellbeing, not diagnosis`, `Real-voice sources`?**
  _High betweenness centrality (0.098) - this node is a cross-community bridge._
- **Are the 15 inferred relationships involving `SoulEngine` (e.g. with `soulcal: decision and personalization layer on any face, voice and text emotion model plus bracelet signals (baseline, fusion, conformal speak/ask/quiet, memory, corrections, disagreement, pattern graph)` and `ArchetypeModel`) actually correct?**
  _`SoulEngine` has 15 INFERRED edges - model-reasoned connections that need verification._
- **What connects `soulcal`, `Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin)`, `Rolling baseline recovers after step change (0.581 vs 0.584; fixed 0.541)` to the rest of the system?**
  _116 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Lenses code: presentation and traditions` be split into smaller, more focused modules?**
  _Cohesion score 0.04800817160367722 - nodes in this community are weakly interconnected._
- **Why does `26 — When and how the bracelet should pulse` connect `When the bracelet pulses: evidence` to `Speech front end checks`, `Cohort pilot and archetype path`, `Experiment plan, risks and checks`, `Authorship and contributions`, `Active questions and decision rule`, `Understanding layer concept`, `Pulse rhythm code`, `Clinical practice`, `Voice and vibration products`, `Engine overview and commands`, `App, bridge to people, suggestions`, `Problem and evidence`, `Biofeedback and vibration evidence`, `Calm now, prevention and care entry points`, `README: voice, vibration and the loop`, `Analogous systems: sources`, `Question budget experiments`?**
  _High betweenness centrality (0.093) - this node is a cross-community bridge._
- **Should `Voice-and-body signatures` be split into smaller, more focused modules?**
  _Cohesion score 0.0639386189258312 - nodes in this community are weakly interconnected._
- **Why does `SoulEngine` connect `Signature checks (code)` to `Lenses code: presentation and traditions`, `Voice-and-body signatures`, `README: SOUL-Bench and modules`, `Symbolic lenses and the reflection guardrails`, `Pulse rhythm code`, `Engine demo commands`, `Personal baseline and patterns code`, `Situation memory and fusion code`, `Engine overview and commands`, `Fusion head and why it rests on`, `Open speech models`, `Engine input and run`, `Archetype prototype`, `Understanding results`, `Care planner code and tests`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._