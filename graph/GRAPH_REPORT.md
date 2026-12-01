# Graph Report - graph-src  (2026-12-01)

## Corpus Check
- 138 files · ~156,000 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2374 nodes · 6632 edges · 101 communities (89 shown, 12 thin omitted)
- Extraction: 83% EXTRACTED · 17% INFERRED · 0% AMBIGUOUS · INFERRED: 1146 edges (avg confidence: 0.87)
- Token cost: 140,492 input · 0 output

## Community Hubs (Navigation)
- First simulation code
- Lenses code: presentation and traditions
- One loop: companion and checks at the door
- Pulse rhythm code
- Ideas from prior work: deviation and audit
- Two layers of care: evidence and results
- Signature checks (code)
- Situation memory and fusion code
- Signature checks (code) (baseline)
- Lenses code: presentation and traditions (presentation)
- App, bridge to people, suggestions
- Care planner code and tests
- Small steps: tracks, rungs and evidence
- Analogous systems: sources
- README: voice, vibration and the loop
- Care graph and small-steps evidence
- Question budget and when to ask (20-recurring-situations)
- Simulation scripts and question budget results
- Symbolic lenses and the reflection guardrails
- Active questions and decision rule
- Understanding layer concept
- Voice-and-body signatures (anchors)
- Clinical practice
- Lenses: reappraisal and situation memory
- Experiment plan, risks and checks
- Enrollment details
- Small steps: experiments and Calm now
- Question budget experiments
- Lenses: reappraisal and situation memory (30-understanding-layer)
- Biofeedback and vibration evidence
- Care simulation (code)
- Ladder code (small steps first)
- Small steps: tracks, rungs and evidence 2
- User control and situations
- Cohort pilot and archetype path (19-private-cohort-pilot)
- Speech front end and real-voice check (e31_real_voice)
- Tarot cards per feeling
- What the body can say: evidence, design, experiments
- Problem and evidence
- Voice-and-body signatures (anchors) (anchors)
- Engine overview and commands
- Clinically inspired, open to everyone
- Asking code: doubts, chooser, adaptive check
- Experiment plan, risks and checks 2
- Open paths code (paths, choose_paths)
- Authorship and contributions
- Body simulation code
- Archetype prototype
- Lenses: astrology and personality evidence
- Astrology reflection code
- Question budget experiments (24-what-precise-means)
- Body code: axes, state map, cortisol anchor
- Lenses code: presentation and traditions (schema)
- Ladder rules and drop-out model
- Speech front end and real-voice check
- Question budget and when to ask
- When the bracelet pulses: evidence
- Ladder simulation code
- Body code: axes, state map, cortisol anchor (body_states)
- One tap, many answers: doubts, asks, experiments
- Problem and evidence 2
- Simulation scripts and question budget results 2
- Cohort pilot and archetype path (25-coarse-to-fine-and-archetypes)
- Clinical practice 2
- Lenses code: presentation and traditions (understanding)
- Speech front end and real-voice check (28-speech-front-end)
- Lenses: astrology and personality evidence (31-lenses-goals-and-sharing)
- Analogous systems: sources 2
- Question budget and when to ask (10-risks)
- Engine overview and commands (22-engine)
- Speech front end and real-voice check 2
- Biofeedback and vibration evidence (haptics_sim)
- The boundary: no diagnosis, no gate, the rules
- Cohort pilot and archetype path
- Biofeedback and vibration evidence (27-voice-and-vibration)
- Problem and evidence (26-when-to-pulse)
- What the body can say: evidence, design, experiments (35-what-the-body-can-say)
- Asking code: doubts, chooser, adaptive check (ingestion)
- Coarse-to-fine and states simulation
- Engine overview and commands (model)
- Biofeedback and vibration evidence (CHANNELS)
- Asking simulation code
- User control and situations 2
- Two layers of care: evidence and results 2
- What the body can say: evidence, design, experiments 2
- Body code: axes, state map, cortisol anchor (body_states) 2
- One tap, many answers: doubts, asks, experiments (36-one-tap-many-answers) 2
- Lenses: reappraisal and situation memory (README)
- One tap, many answers: doubts, asks, experiments (36-one-tap-many-answers)
- Calm now and support policy (docs)
- Pulse rhythm code (channels_sim)
- User control and situations 3
- User control and situations 4
- Mood field code
- SOUL-Bench ladder B0-B6
- Accuracy by week: today 0.60->0.57, base
- Accuracy when speaking: today 0.77->0.68
- Share of readings where Nightlet speaks 
- Question budget: light / standard / fast
- Words vs face/voice disagreement

## God Nodes (most connected - your core abstractions)
1. `References` - 91 edges
2. `Reading` - 72 edges
3. `30 · The understanding layer` - 70 edges
4. `SoulEngine` - 64 edges
5. `Experiment plan E1-E58` - 62 edges
6. `README: SOUL-Calibrate` - 61 edges
7. `22. Engine doc` - 60 edges
8. `05 Active questions` - 51 edges
9. `29 — Your voice, your body, your signature: one fixed sentence, three uses` - 51 edges
10. `27 — Voice and vibration: what each is for, and how to integrate them` - 51 edges

## Surprising Connections (you probably didn't know these)
- `technique: affect labeling` --semantically_similar_to--> `Affect labeling (Lieberman et al., 2007)`  [INFERRED] [semantically similar]
  engine/soulcal/care.py → docs/05-active-questions.md
- `technique: resonance breathing` --semantically_similar_to--> `Heart-rate-variability biofeedback`  [INFERRED] [semantically similar]
  engine/soulcal/care.py → docs/12-clinical-practices.md
- `Activate track: one small thing that used to feel good (10) -> plan three things (25) -> full activity schedule (45)` --semantically_similar_to--> `programme: Behavioural activation`  [INFERRED] [semantically similar]
  docs/34-small-steps-first.md → engine/soulcal/care.py
- `Activate track: one small thing that used to feel good (10) -> plan three things (25) -> full activity schedule (45)` --semantically_similar_to--> `technique: activity scheduling`  [INFERRED] [semantically similar]
  docs/34-small-steps-first.md → engine/soulcal/care.py
- `Body track (panic only): name the wave (7) -> stay two minutes longer (25) -> interoceptive exposure, clinical check (50)` --semantically_similar_to--> `programme: Panic (internet CBT with interoceptive exposure)`  [INFERRED] [semantically similar]
  docs/34-small-steps-first.md → engine/soulcal/care.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Three body axes feeding the state map** — docs_35_what_the_body_can_say_activation_axis, docs_35_what_the_body_can_say_recovery_axis, docs_35_what_the_body_can_say_body_load_axis, docs_35_what_the_body_can_say_state_map [EXTRACTED 1.00]
- **The body triggers, the voice decides, the vibration acts: sources ablation, voice teaching body-only moments, voice check-in and per-person pulse tuning** — docs_27_voice_and_vibration_body_triggers_voice_decides_vibration_acts, docs_27_voice_and_vibration_sources_ablation, docs_27_voice_and_vibration_voice_teaches_body_only, docs_27_voice_and_vibration_voice_checkin, docs_27_voice_and_vibration_pulse_tuning_in_code [EXTRACTED 1.00]
- **Calming vibration products surveyed: on-demand vs automatic personal-threshold triggers** — docs_27_voice_and_vibration_doppel, docs_27_voice_and_vibration_emotioncheck, docs_27_voice_and_vibration_nightware, docs_27_voice_and_vibration_lief, docs_27_voice_and_vibration_apollo_neuro, docs_27_voice_and_vibration_touchpoints, docs_27_voice_and_vibration_garmin [EXTRACTED 1.00]
- **Life change repair: corrections as situation-level drift, targeted forgetting, same logic as martingale trigger** — docs_20_recurring_situations_life_change_problem, docs_20_recurring_situations_one_tap_corrections, docs_20_recurring_situations_situation_level_drift, docs_20_recurring_situations_targeted_forgetting, docs_04_rolling_baseline_conformal_test_martingale [EXTRACTED 1.00]
- **Six open paths and their research sources** — docs_37_clinically_inspired_open_to_all_open_paths, docs_37_clinically_inspired_open_to_all_path_sleep_more_deeply, docs_37_clinically_inspired_open_to_all_path_find_your_spark_again, docs_37_clinically_inspired_open_to_all_path_quiet_a_busy_mind, docs_37_clinically_inspired_open_to_all_path_feel_easier_with_people, docs_37_clinically_inspired_open_to_all_path_ride_the_waves, docs_37_clinically_inspired_open_to_all_path_carry_less_stress [EXTRACTED 1.00]
- **E31 real-voice check: leave-one-speaker-out protocol on RAVDESS with emotion2vec+ or MFCC encoders, run by realvoice/e31_real_voice.py** — docs_16_experiments_e31, docs_28_speech_front_end_e31_protocol, docs_28_speech_front_end_ravdess, docs_28_speech_front_end_emotion2vec_plus, docs_28_speech_front_end_mfcc_encoder, realvoice_e31_real_voice, realvoice_readme_results_output [EXTRACTED 1.00]
- **Eight-state granularity: problem, fix and cost** — docs_24_what_precise_means_eight_states, docs_24_what_precise_means_failed_old_question_rule, docs_24_what_precise_means_wide_questions, docs_24_what_precise_means_fifty_percent_more_answers, docs_24_what_precise_means_within_one [EXTRACTED 1.00]
- **One fixed sentence, three moments: enrollment, daily anchor, tagged reading -> personal signature** — docs_29_voice_signatures_one_fixed_sentence_three_moments, docs_29_voice_signatures_enrollment, docs_29_voice_signatures_daily_anchor, docs_29_voice_signatures_tagged_reading, docs_29_voice_signatures_personal_signature [EXTRACTED 1.00]
- **Governance principles of the roadmap** — docs_17_roadmap_and_governance_numbered_stages, docs_17_roadmap_and_governance_claims_ledger, docs_17_roadmap_and_governance_decision_log, docs_17_roadmap_and_governance_same_harness [EXTRACTED 1.00]
- **Words vs face/voice incongruence related work** — docs_references_stacchio_empathic_prompting, docs_references_dragut_2026, docs_references_hoque_picard, docs_21_text_face_incongruence_incongruence_as_reason_to_ask [EXTRACTED 1.00]
- **Input checks at the door** — engine_soulcal_schema_clean_reading, docs_38_one_loop_from_inputs_to_outputs_check_reading, engine_soulcal_schema_read_csv_checked [EXTRACTED 1.00]
- **Companion's order of a day** — engine_soulcal_companion_companion, engine_soulcal_schema_clean_reading, engine_soulcal_baseline_personalbaseline, engine_soulcal_ingestion_choose, docs_38_one_loop_from_inputs_to_outputs_risk_is_sticky [EXTRACTED 1.00]
- **Four asks that answer several things** — docs_36_one_tap_many_answers_mood_field, docs_36_one_tap_many_answers_like_this, docs_36_one_tap_many_answers_evening_card, docs_36_one_tap_many_answers_adaptive_check [EXTRACTED 1.00]
- **User-controlled question settings: budget preset, chosen hours, free notes** — docs_23_question_budget_presets, docs_23_question_budget_user_chosen_hours, docs_23_question_budget_free_notes, engine_soulcal_engine_engineconfig, engine_soulcal_engine_soulengine_note [EXTRACTED 1.00]
- **Reading audit test batteries** — docs_14_reading_audit_reading_audit, docs_14_reading_audit_persona_invariance, docs_14_reading_audit_uncertainty_honesty, docs_14_reading_audit_non_diagnostic_language, docs_14_reading_audit_sycophancy, docs_14_reading_audit_separation_of_layers, docs_14_reading_audit_safety_routing [EXTRACTED 1.00]
- **Scaffolded answers for people who do not know what they feel: ask what it is like, not sure, body first, reliability weighting, simulated by answers_check** — docs_30_understanding_layer_ask_what_it_is_like, docs_30_understanding_layer_not_sure_option, docs_30_understanding_layer_compose, docs_30_understanding_layer_body_first, docs_30_understanding_layer_answer_reliability, docs_30_understanding_layer_answers_check [EXTRACTED 1.00]
- **Signature wired as the engine's voice channel: replace generic voice, soften (temperature 4), body not counted twice, answered voice notes teach it** — docs_29_voice_signatures_feeds_voice_channel, docs_29_voice_signatures_replaces_generic_voice, docs_29_voice_signatures_softened_temperature4, docs_29_voice_signatures_avoid_double_counting_body, docs_29_voice_signatures_answers_teach_signature, engine_soulcal_engine_soulengine [EXTRACTED 1.00]
- **Eight care tracks in three rungs (sleep, move, calm, activate, worry, connect, body, food)** — docs_34_small_steps_first_track_sleep, docs_34_small_steps_first_track_move, docs_34_small_steps_first_track_calm, docs_34_small_steps_first_track_activate, docs_34_small_steps_first_track_worry, docs_34_small_steps_first_track_connect, docs_34_small_steps_first_track_body_panic, docs_34_small_steps_first_track_food [EXTRACTED 1.00]
- **Experiments E55-E58 testing small rungs' carry, ladder vs programmes, keystone and offered-not-imposed** — docs_16_experiments_e55, docs_16_experiments_e56, docs_16_experiments_e57, docs_16_experiments_e58, docs_34_small_steps_first_small_rungs_carry_unknown [EXTRACTED 1.00]
- **Small steps first ladder rules: first step by help per effort, readiness, load ceiling, at most three steps with habit graduation, pause without blame, enough** — docs_34_small_steps_first_rule_first_step_help_per_effort, docs_34_small_steps_first_rule_readiness_next_step, docs_34_small_steps_first_rule_load_ceiling, docs_34_small_steps_first_rule_max_three_steps, docs_34_small_steps_first_habit_graduation, docs_34_small_steps_first_rule_pause_without_blame, docs_34_small_steps_first_rule_enough [EXTRACTED 1.00]
- **SOUL-Calibrate closed personal loop** — docs_02_enrollment_entry_calibration, docs_03_session_anchor_session_anchor, docs_04_rolling_baseline_rolling_personal_baseline, docs_06_personal_model_personal_head, docs_01_architecture_conformal_decision, docs_05_active_questions_active_questions, docs_01_architecture_closed_loop_update [EXTRACTED 1.00]
- **Four lenses saying one reading** — docs_31_lenses_goals_and_sharing_science_lens, docs_31_lenses_goals_and_sharing_feeling_lens, docs_31_lenses_goals_and_sharing_cards_lens, docs_31_lenses_goals_and_sharing_zodiac_lens, docs_31_lenses_goals_and_sharing_canonical [EXTRACTED 1.00]
- **Three sub-problems and their modules** — docs_00_problem_cold_start, docs_00_problem_moving_reference, docs_00_problem_missing_labels, docs_02_enrollment_entry_calibration, docs_04_rolling_baseline_rolling_personal_baseline, docs_05_active_questions_active_questions [EXTRACTED 1.00]
- **Three ways of asking compared in simulation** — docs_36_one_tap_many_answers_separate_questions, docs_36_one_tap_many_answers_pictures_for_the_moment, docs_36_one_tap_many_answers_one_tap_many_answers_way, sim_results_fig16_body_and_asking_panel_b_seconds_per_week [EXTRACTED 1.00]
- **Four evidence-based ingredients of the understanding layer** — docs_30_understanding_layer_affect_labeling, docs_30_understanding_layer_emotional_granularity, docs_30_understanding_layer_body_mirror, docs_30_understanding_layer_reflection_prompts [EXTRACTED 1.00]
- **Calibrated pulse support flow** — docs_26_when_to_pulse_pulse_decision_policy, docs_26_when_to_pulse_pulse_gates, docs_26_when_to_pulse_thompson_sampling_rhythm, docs_26_when_to_pulse_micro_randomised_holdout, docs_32_the_app_alerts_table [INFERRED 0.85]
- **Coarse-to-fine design, its simulation, its code and its experiment** — docs_25_coarse_to_fine_and_archetypes_level_of_detail_per_reading, docs_25_coarse_to_fine_and_archetypes_coarse_to_fine_comparison, sim_results_progressive_one_per_day, sim_results_progressive_two_per_day, docs_16_experiments_e29, readme_coarse_to_fine_and_archetypes, engine_soulcal_detail_level_of_detail [INFERRED 0.85]
- **New problems of personalization: broken guarantee and life change, with experiments E22/E23 and simulation H** — docs_10_risks_broken_guarantee, docs_10_risks_life_change, docs_16_experiments_e22, docs_16_experiments_e23, docs_18_simulation_new_problems [INFERRED 0.85]
- **Population -> personal head -> situation memory stack** — docs_06_personal_model_shared_encoders, docs_06_personal_model_personal_head, docs_20_recurring_situations_personal_memory, docs_20_recurring_situations_two_personal_models, engine_soulcal_model_fusionhead, engine_soulcal_model_situationmemory [INFERRED 0.85]
- **Non-clinical boundary: no gates, signposting, professional-only techniques** — docs_37_clinically_inspired_open_to_all_mechanisms_not_the_clinic, docs_37_clinically_inspired_open_to_all_reflections, docs_37_clinically_inspired_open_to_all_signposting, docs_37_clinically_inspired_open_to_all_professional_only_techniques, docs_37_clinically_inspired_open_to_all_medical_device_boundary [INFERRED 0.85]
- **What precise means and eight states across README, SOUL-Bench, E27-E28 and wide questions** — readme_what_precise_means_eight_states, docs_08_evaluation_soul_bench_what_precise_means, docs_16_experiments_e27, docs_16_experiments_e28, docs_22_engine_wide_questions, docs_24_what_precise_means_eight_states [INFERRED 0.85]
- **Masking detection: words-vs-expression questions and tense recall** — docs_22_engine_masking_questions, engine_examples_demo_words_vs_expression, docs_22_engine_tense_recall, engine_soulcal_engine_soulengine_incongruence, docs_22_engine_quality_gate [INFERRED 0.85]
- **Lens layer: traditions, presentation and lens session** — readme_lenses_goals_sharing [INFERRED 0.85]
- **Open speech front end feeding the model-agnostic engine: speech to text and speech emotion models produce text and voice probabilities for SoulEngine** — docs_28_speech_front_end_plug_in_pipeline, docs_28_speech_front_end_whisper, docs_28_speech_front_end_parakeet, docs_28_speech_front_end_sensevoice, docs_28_speech_front_end_emotion2vec_plus, docs_22_engine_four_state_adapter, docs_28_speech_front_end_two_signals_one_voice_note [INFERRED 0.85]
- **From personal calibration to needing less of it (CGM path, cohort transfer, pooled head, archetypes)** — docs_11_analogous_systems_cgm_factory_calibration, docs_11_analogous_systems_dexcom_g6, docs_25_coarse_to_fine_and_archetypes_archetypes, docs_25_coarse_to_fine_and_archetypes_reading_on_its_own, docs_16_experiments_e30, docs_25_coarse_to_fine_and_archetypes_pooled_cohort_head, docs_16_experiments_e19, engine_soulcal_archetypes [INFERRED 0.85]
- **Private cohort: consent level 2 -> pilot -> E19 -> cohort transfer evidence** — docs_15_labels_and_consent_consent_level_2_research_cohort, docs_19_private_cohort_pilot_private_cohort_pilot, docs_16_experiments_e19, docs_18_simulation_cohort_transfer, sim_results_results_table_e_cohort_transfer, docs_19_private_cohort_pilot_held_out_users [INFERRED 0.85]
- **Pulse calibrated to the person: live heart rate, interoception and resonance breathing rate, implemented in SupportConfig/SupportPolicy and checked in haptics_sim** — docs_27_voice_and_vibration_calibration_to_live_heart_rate, docs_27_voice_and_vibration_interoception, docs_27_voice_and_vibration_resonance_breathing_rate, engine_soulcal_support_supportconfig, engine_soulcal_support_supportpolicy_breathing_rate, engine_soulcal_haptics_sim_haptics_check [INFERRED 0.85]

## Communities (101 total, 12 thin omitted)

### Community 0 - "First simulation code"
Cohesion: 0.08
Nodes (40): main(), style(), summarise(), calibrate(), coverage(), decide(), prediction_sets(), _quantile() (+32 more)

### Community 1 - "Lenses code: presentation and traditions"
Cohesion: 0.06
Nodes (37): Personal voice-and-body signatures from a fixed sentence (synthetic people), The signature inside the engine (4 seeds x 25 people): public approach 0.41/52%, engine without signature 0.57/61%, + enrollment and anchor 0.67/74%, + 3 tagged 0.75/81%, default 0.81/88%; added instead of replacing 0.65/70%; not softened 0.71/75%, Anchors results: generic 0.44, baseline 0.68, anchor 0.74, tagged 1/2/4 0.80/0.82/0.83; voice only 0.69, body only 0.65, Anchors demo setup: 5 seeds x 40 people, 6 prosodic + 3 body features, enrollment 7 days x 3 neutral readings, tagged readings days 8-21, scored days 22-42, soulcal anchors command: voice-and-body signatures, alone and inside the engine, seconds_per_week(), anchors_check(), bench_table() (+29 more)

### Community 2 - "One loop: companion and checks at the door"
Cohesion: 0.05
Nodes (37): 38. One loop from inputs to outputs, Body axes not yet fused into the reading, Care half (care, care_ladder, paths, ingestion, body_states), check_reading, clear_risk, Inputs (words, voice, face, body, answers, Calm now, paths, risk), Reading half (schema, baseline, model, engine, lens_session, support), python -m soulcal day (+29 more)

### Community 3 - "Pulse rhythm code"
Cohesion: 0.09
Nodes (31): Rhythm chosen per person by Thompson sampling on the measured effect (SupportPolicy), _person(), app_use_check(), checkin_check(), frontend_check(), _mask(), _score(), sources_check() (+23 more)

### Community 4 - "Ideas from prior work: deviation and audit"
Cohesion: 0.06
Nodes (37): RinDig open-source projects, RinDig open-source projects (inspiration for docs/14 and docs/17), Calibration vs representation diagnosis, Integer additive model on bracelet, Diagnostic drift of language, Assist_CLI-V2 repository, 13 — Ideas reused from the author's prior work, efficient-on-device-ai repository (+29 more)

### Community 5 - "Two layers of care: evidence and results"
Cohesion: 0.06
Nodes (48): E49 Flagging real problems, E50 Burden of programmes at once (randomised one vs two at a time), E51 Sleep first or mood first, E52 The reading's suggestions: confirmed by checks and accepted, E53 Layer 1 below the threshold (6 months): light help lowers moves into Layer 2, E54 Layer 2 benchmark, 33. Two layers of care, Barlow et al. 2017 (Unified Protocol) (+40 more)

### Community 6 - "Signature checks (code)"
Cohesion: 0.08
Nodes (21): User-chosen question hours (evenings only costs accuracy unless one more question is allowed), offer_tagged_today(), engine_check(), _person(), _reading(), simulate(), _to_reading(), SoulEngine (+13 more)

### Community 7 - "Situation memory and fusion code"
Cohesion: 0.07
Nodes (12): Fusion of face, voice, words and body with missing channels (model.FusionHead); personal head shrunk toward a transparent prior (FusionHead.update), Situation memory in code (model.SituationMemory): time, day and what the channels say, Words vs expression: 29 questions, 48% at real masking (masking 9% of readings), EMA, calibrate_thresholds(), _js_bits(), _softmax(), context_vector() (+4 more)

### Community 8 - "Signature checks (code) (baseline)"
Cohesion: 0.09
Nodes (20): PersonalBaseline, _only(), _running_average(), _score(), soul_bench(), _bh(), factors_for(), find_patterns() (+12 more)

### Community 9 - "Lenses code: presentation and traditions (presentation)"
Cohesion: 0.10
Nodes (14): Lenses, goals and sharing in code: one reading in four lenses; goals and sharing that calibrate the engine; direction question and reappraisal before a challenge; weekly overview as score and memory (presentation.configure, present, question, canonical, reappraisal, week_overview; understanding_sim.settings_check), companion.py, LensSession, canonical(), configure(), Plan, present(), question() (+6 more)

### Community 10 - "App, bridge to people, suggestions"
Cohesion: 0.06
Nodes (36): One-tap "not quite" corrections (SoulEngine.correct), 31 · Lenses, goals and sharing, Astrology elements, modalities and big three, Barnum effect, Big Five, Bridge to people when hard days last, Brooks 2014 (I am excited), canonical() answer mapping (+28 more)

### Community 11 - "Care planner code and tests"
Cohesion: 0.08
Nodes (27): The first step can come from the reading: irregular wake-ups suggest the fixed wake-up time as a Layer-1 tip, never added without a yes, soulcal — the SOUL-Calibrate engine (README), SOUL-Calibrate engine (soulcal), Voice-and-body signatures (enroll/anchor/tag), above_cutoff(), CarePlan, clusters_of(), Intake (+19 more)

### Community 12 - "Small steps: tracks, rungs and evidence"
Cohesion: 0.09
Nodes (35): E55 How much do small steps carry? Rungs 1-2 only vs full programme, 8 weeks; supported if >= half the gain, refuted if well under a third, E56 Ladder vs programmes (2+ problems, randomised): engagement at 90 days >= 15 points higher, 120-day gain not lower, E57 The keystone: fixed wake-up time first improves PHQ-9 and GAD-7, not only ISI, Drafts (from Nightlet posts) as light form of worry time, 34. Small steps first, Ablation: starting on the worst problem's own track instead of the keystone — little difference (1.03), The bracelet confirms the steps it can see (wake-up time, walks, breathing): 23% of step-weeks, so the weekly question covers only the rest, The connect track is the bridge to people of docs/30: one prompt, one measure (contact within 48 hours, E40) (+27 more)

### Community 13 - "Analogous systems: sources"
Cohesion: 0.09
Nodes (33): 01 Architecture of SOUL-Calibrate, 03 Session anchor (5 seconds), openSMILE eGeMAPS features (88) computed on phone, Signal quality check (HNR, voice detected), EU AI Act Article 5(1)(f), AI Act Annex III high-risk emotion recognition, 09 Privacy and regulation, Federated learning with differential privacy (Gboard) (+25 more)

### Community 14 - "README: voice, vibration and the loop"
Cohesion: 0.08
Nodes (33): SOUL (State Observation & Understanding Layer), Speaker recognition enrollment, Amazon Halo Tone (discontinued 2023), Amazon always-listening band, anchors.SignatureModel module: voice-and-body signatures from one fixed sentence (enrollment, daily anchor, tagged readings); what changes in the person, Decision with a guarantee (speak / ask / stay quiet), README: SOUL-Calibrate, Engine demo, 20 synthetic people: week-6 accuracy 0.57 -> 0.77; when speaking 0.68 -> 0.94 (+25 more)

### Community 15 - "Care graph and small-steps evidence"
Cohesion: 0.16
Nodes (37): Pauley et al. 2021, concern: I feel low, things have lost their taste, concern: I have sudden waves of panic, concern: I sleep badly, concern: Being with people makes me anxious, concern: I'm under constant stress, concern: I worry a lot and can't stop, graph() (+29 more)

### Community 16 - "Question budget and when to ask (20-recurring-situations)"
Cohesion: 0.12
Nodes (36): Ambiguous-moment timing helps when situations recur, Alarm fatigue (prompts), Closed questions beat open ones; plausible set narrows 2.4 -> 1.4 states in a week, G. Public data only (Nightlet's constraint): gain +0.36, +0.38, +0.40 as public data differ more from users, Adaptive conformal inference on the person's own answers (partial fix), Calibration week (7 days, max 1 question/day), Closed questions beat open questions (0.863 vs 0.794), Problem 1: 90% conformal guarantee can break after personalization (+28 more)

### Community 17 - "Simulation scripts and question budget results"
Cohesion: 0.12
Nodes (12): Figure 11: understanding layer (fig11_understanding_layer.png), Figure 12: right answers by how the system asks, people who do not know what they feel (fig12_answers.png), plot_answers.py: draws figure 12 from understanding.json, main(), main(), main(), main(), main() (+4 more)

### Community 18 - "Symbolic lenses and the reflection guardrails"
Cohesion: 0.09
Nodes (33): Cards and stars as people read them, joined to the engine (original contribution 20): Waite-Smith tarot and astrology elements and moon sign; card chosen by the reading, sign beside the data element; one loop: what it rests on, answers weighed per lens, the person sets the direction, Labels weighted by answer reliability, Separation of layers battery (astrology vs measured), One loop in code: engine reading said in the lens, why it rests on, answers weighed per lens, "not me" (lens_session.LensSession; SoulEngine.answer(..., weight); understanding_sim.lens_pull_check), Reflection layer (moon phase, moon sign, sun sign; astro.py), Cards and stars in code: Waite-Smith tarot (card per confirmed feeling, reversals only where they fit, three-card weekly spread), elements, modalities, moon sign; the sign beside the data element (traditions.card_for, week_spread, chart, data_element, mirror, population_elements), Answer weighting by per-lens reliability, Answers weighed per lens: asked in the lens, mapped back, composed into a state and taught to the engine (SoulEngine.answer(..., weight)), weighted by how far this person's answers can be trusted in this lens (+25 more)

### Community 19 - "Active questions and decision rule"
Cohesion: 0.11
Nodes (33): Measurement reactivity, Active questions, Affect labeling (Lieberman et al., 2007), Check: questions/day, answer rate, 'none of these' share, per-state coverage, gain per question, Class-conditional (per-state) conformal calibration, Conformal prediction set as question options, Clinical skills training: naming emotions (DBT), 05 Active questions (+25 more)

### Community 20 - "Understanding layer concept"
Cohesion: 0.12
Nodes (34): Naming the feeling (affect labeling) lowers amygdala response and distress, Alexithymia (low emotional awareness; TAS-20), Emotional awareness improves with training (interventions reduce alexithymia, g = -0.52; mindfulness lowers TAS-20 by ~5 points), Interoception, the body as a mirror: heartbeat-synchronised wrist vibration; signature shown back and the heartbeat pulse, 30 · The understanding layer, Reflection prompted by context: LLM prompts from phone sensing (MindScape), expressive writing; questions from situation memory and a weekly story, Two rounds of simulation on the 462 real profiles (understanding_sim.py, 8 weeks, 3 seeds): round 1 effects as reported, round 2 conservative, Understanding layer: helps the person understand the reading (put it into words, notice it in the body, see their own patterns, talk to someone when it lasts) (+26 more)

### Community 21 - "Voice-and-body signatures (anchors)"
Cohesion: 0.12
Nodes (21): Voice-and-body signatures (original contribution 17): one fixed sentence for enrollment, daily anchor and tagged readings; wired into the engine as its voice channel (softened, replacing the generic voice reading, body not counted twice) and into the real-voice check, Voice enrollment: three fixed sentences a day; later the same sentence read in a clear state becomes the person's signature, Lexical leakage, The signature as the voice channel in code: softened, replacing the generic voice reading, body not counted twice; answered voice notes become tagged readings (SoulEngine.enroll/anchor/tag, Reading.voice_features, EngineConfig.signature*, signature_difference()), The 5-second evening anchor is the cheapest, most valuable feedback (3 evenings a week costs 7-12 points), Answered voice notes teach the signature: a voice note the person answers is also stored as a tagged reading (free speech, noisier, no extra effort), Blood pressure: one more body feature if the bracelet measures it; not assumed here, Daily anchor: 5 seconds each evening, sentence read once whatever the mood; removes today's microphone, room and day (+13 more)

### Community 22 - "Clinical practice"
Cohesion: 0.09
Nodes (30): 12 — What clinical practice already knows, HeartSteps trial, Azevedo et al. (2017) calming wearable (doppel), Bos et al. (2022) early warning signals in bipolar disorder, Carlson (1985) double-blind test of astrology, Chen et al. (2025) Do Audio LLMs Really LISTEN, Chromik et al. (2022) alarm fatigue in intensive care, Chromik et al. (2022) alarm fatigue (+22 more)

### Community 23 - "Lenses: reappraisal and situation memory"
Cohesion: 0.08
Nodes (34): Accepting negative emotions predicts better psychological health months later (Ford et al. 2018): the week is described, not graded, Arousal reappraisal: saying 'I am excited' before a stressful task raises excitement and performance vs 'I am calm', with no drop in anxiety (Brooks 2014); high to high arousal, Astrology use surveys: Pew 2024, 30% of US adults consult astrology, tarot or a fortune teller yearly (mostly for fun); Harris Poll 2024, ~a third say astrology helps them understand themselves (31%) or reflect (30%), Birth charts do not predict personality: astrologers cannot match charts to personality tests (Carlson 1985), Direction of energy (pushing vs holding back), Direction question: after high energy, 'is it pushing you forward or holding you back?', Critique (Polman & Borkoles): anxiety cannot by definition be facilitative; met here because the same arousal becomes excitement, not because anxiety is good, Elite and non-elite swimmers report the same anxiety intensity, but elite read it as more helpful (Jones, Hanton & Swain) (+26 more)

### Community 24 - "Experiment plan, risks and checks"
Cohesion: 0.18
Nodes (31): Face signal risk, 16 — Experiment plan: where it works and where it does not, E10 Face, E11 Leading questions, E12 Selection bias, E15 Micro-randomised question trial, E16 Micro-randomised haptic pulse, E18 Martingale drift trigger (+23 more)

### Community 25 - "Enrollment details"
Cohesion: 0.15
Nodes (32): Cold start, Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin), 02 Enrollment (entry calibration), Ihori et al. 2025 in-context personalization (NTT), Islam & Washington self-supervised personal pre-training, Meta-PerSER (Interspeech 2025), Triantafyllopoulos et al. 2022 speaker enrolment, Trap: baseline absorbs anomalous days (normalising long stress) (+24 more)

### Community 26 - "Small steps: experiments and Calm now"
Cohesion: 0.08
Nodes (24): Calm now button, Calm now screen (panic button), Buntrock et al. 2024 (Lancet Psychiatry), Layer 1 — keeping an eye, Ablation: without habits lowering effort — one-year gain 1.04 -> 0.88, engagement 41% -> 22%, Design: every programme at once — 3+: 0.36->0.44 SD, 26%->17% engaged (worst), Design: one programme at a time — 3+: 0.47/0.61/0.72/0.96 SD, 79%->44% engaged, Design: small steps first (ladder) — 1 problem 0.37/0.51/0.60/0.72; 3+: 0.47/0.63/0.77/1.04 SD, 94%->41% engaged (+16 more)

### Community 27 - "Question budget experiments"
Cohesion: 0.09
Nodes (31): Question budget and personalization speed (original contribution 11): light / standard / fast, chosen hours, free notes, Prompt as clinical alarm (alarm fatigue), Hard daily question budget, Users stop answering (bridge node), E24 Personalization speed, E25 Burden by preset, E26 Free notes, Personalization speed presets, chosen question hours, free notes (PRESETS, EngineConfig.question_hours, SoulEngine.note) (+23 more)

### Community 28 - "Lenses: reappraisal and situation memory (30-understanding-layer)"
Cohesion: 0.11
Nodes (30): A person who does not know what they feel in code: ask what it is like (pleasant? energy?), body first, weigh answers by reliability (understanding.compose, body_first, AnswerReliability; understanding_sim.answers_check), understanding.AnswerReliability: weighs each answer by how often this person agrees with confident readings (one-person Dawid & Skene), answers_check simulation on the 462 real profiles: hard quarter vs others, 3 seeds (python -m soulcal understanding), Answers results: hard quarter right answers 0.75 -> 0.89 (0.82 conservative) with what-it-is-like questions, 0.92 with body first; gap to others 10 points -> 1-3; reading +4-5 points, level with others, Ask what it is like, not its name: pleasant or unpleasant first (valence), then a lot of energy or little, with 'not sure' always allowed, The body comes first: shared bodily maps of emotions; interoceptive awareness predicts alexithymia; skills-based body-awareness training works best, understanding.body_first(): says what the bracelet and voice show before the question, then "where do you feel it?", understanding.compose(): turns the two easy answers (valence, energy) into the state (+22 more)

### Community 29 - "Biofeedback and vibration evidence"
Cohesion: 0.13
Nodes (29): Breathing pacer (~6 breaths/min), Miri et al. 2020, Paredes et al. 2018, Slow heartbeat rhythm: heartbeat-like vibration at 80% of the person's heart rate at that moment, never faster, Apollo Neuro: on-demand or scheduled patterned waves by mode (calm, sleep, focus); small double-blind placebo-controlled crossover HRV trials, 27 — Voice and vibration: what each is for, and how to integrate them, doppel: on-demand heartbeat-like vibration slower than resting heart rate; smaller arousal rise and less anxiety before a speech (Azevedo et al., 2017), E34: live-heart-rate heartbeat vs fixed rate, learned resonance breathing vs 6/min (HRV and heart-rate recovery, did it help?) (+21 more)

### Community 30 - "Care simulation (code)"
Cohesion: 0.15
Nodes (17): ablation(), Assumptions, calibrate_floor(), calibration_check(), _capacity(), _gain(), _planner_order(), _population() (+9 more)

### Community 31 - "Ladder code (small steps first)"
Cohesion: 0.14
Nodes (9): Ladder, test_the_ladder_s_unseen_steps_become_doubts_on_one_evening_card(), test_a_step_that_lapses_is_paused_without_dropping_the_rest(), test_never_more_than_three_steps_and_habits_free_a_place(), test_one_problem_starts_on_its_own_track_and_many_start_on_sleep(), test_panic_steps_only_for_panic_and_gates_need_the_partner(), test_the_bracelet_confirms_what_it_can_see_and_the_person_answers_the_rest(), test_the_ladder_knows_when_it_is_enough() (+1 more)

### Community 32 - "Small steps: tracks, rungs and evidence 2"
Cohesion: 0.10
Nodes (24): Karyotaki et al. 2015 dropout predictors, Ablation: growing too fast (weekly step, no readiness, no ceiling) — 62% engaged at 90 days, 30% at one year, 0.82 SD, Behavioural activation graded task assignment (simple to harder activities), Baumel et al. 2019 (JMIR): median app retention 3.9% at 15 days, 3.3% at 30 days, Drop-out model: one 50-minute programme loses ~30% in 8 weeks; rises with minutes and spikes, falls 40% after 0.15 SD early improvement; gains fade up to 25% unless habits, Gabbett 2016: training-load spikes (acute:chronic ratio above ~1.5) raise injury risk, Gollwitzer & Sheeran 2006: if-then plans d = 0.65 across 94 tests, Jacka et al. 2017 (SMILES): dietary improvement lowered depression, d = 1.16, dietitian-led (+16 more)

### Community 33 - "User control and situations"
Cohesion: 0.17
Nodes (17): answer(), configure_states(), exp_life_change(), exp_situations(), make_person(), occurrences(), Person, population_model() (+9 more)

### Community 34 - "Cohort pilot and archetype path (19-private-cohort-pilot)"
Cohesion: 0.13
Nodes (22): Dexcom G6 (first factory-calibrated real-time CGM), E19 Cohort transfer, E30 Archetypes, A private cohort helps everyone (0.550 -> 0.590 for users never asked), E. Cohort transfer (0.550 -> 0.590 with 50 users; full loop 0.652), Comparison: today -> personal baseline -> cohort answers -> full loop, Control arm: current SOUL readings computed in parallel, never shown, 19 — Private cohort pilot: from today's approach to SOUL-Calibrate (+14 more)

### Community 35 - "Speech front end and real-voice check (e31_real_voice)"
Cohesion: 0.15
Nodes (15): encode(), encode_emotion2vec(), encode_mfcc(), evaluate(), _head(), load_csv(), main(), _normalise() (+7 more)

### Community 36 - "Tarot cards per feeling"
Cohesion: 0.09
Nodes (26): A reflective question on every card, the way some therapists use a daily card as a prompt, Five of Cups (sad; also the low state): "what is still standing behind you?", Five of Pentacles (lonely), Five of Wands (frustrated), Four of Cups (flat), Four of Swords (tired), Knight of Swords (restless), Nine of Cups (content) (+18 more)

### Community 37 - "What the body can say: evidence, design, experiments"
Cohesion: 0.13
Nodes (20): 35. What the body can say, arXiv 2604.12671 (2026): wearables plus saliva cortisol, Behnke et al. 2022 (positive emotions autonomic, 120 articles), Campbell & Ehlert 2012 (cortisol vs felt stress, 49 studies), Cortisol sub-study: home saliva 4x/day, 2 days, twice; hair cortisol at start and month 3; ~100 people, Development stages: now, next 3 months, sub-study, later (sweat cortisol), not planned (oxytocin), Dickerson & Kemeny 2004 (208 studies, cortisol and uncontrollable/social-evaluative stress), E59: Does body load track the slow (HPA) axis? (+12 more)

### Community 38 - "Problem and evidence"
Cohesion: 0.13
Nodes (25): Barrett et al. 2019 (faces not reliable emotion read-outs), 00 The problem, Fisher, Medaglia & Jeronimus 2018 (group-to-individual generalisability), Koch et al. 2026 in-the-wild smartphone voice study, Audio-language models follow words not voice (LISTEN, VoxParadox), Missing labels, Moving reference (people change over weeks), Physiological confounders (exercise, caffeine, alcohol, cycle, medication) (+17 more)

### Community 39 - "Voice-and-body signatures (anchors) (anchors)"
Cohesion: 0.15
Nodes (8): In code: engine/soulcal/anchors.py (SignatureModel.set_anchor), with enrollment and tagged readings, Voice-and-body signatures in code (anchors.SignatureModel, .difference()): enrollment, daily anchor, tagged readings; what changes in the person, Signature accuracy week 3 / week 6: light 0.72/0.74, standard 0.75/0.82, fast 0.82/0.86, Voluntary modes by week (2-6): light 0.73->0.74, standard 0.74->0.82, fast 0.78->0.86; anchor 3 a week 0.65->0.70; time a week light 0.9, standard 1.4, fast 2.5 min, SignatureModel, modes_check(), build(), test_signature_from_tagged_readings_reads_the_person_and_shows_the_difference()

### Community 40 - "Engine overview and commands"
Cohesion: 0.13
Nodes (22): soulcal archetypes command (future phase, synthetic cohort), soulcal channels command (voice, words, face, body), Concept-to-code map, Conformal set, speak / ask / quiet, daily question budget (SoulEngine.observe); adaptive per-person thresholds (SoulEngine._learn), 22. Engine doc, Drift trigger: conformal test martingale (PersonalBaseline._martingale_step), Words vs expression disagreement read against the person (SoulEngine._incongruence), SOUL-Bench ladder demo results: B4 generic 0.57 -> B5 0.64 -> B6 full loop 0.76 (+14 more)

### Community 41 - "Clinically inspired, open to everyone"
Cohesion: 0.11
Nodes (22): 37. Clinically inspired, open to all, CBT for worry, docs/33, docs/34, docs/36, E67: Open vs gated way in, E68: Signposting, Open vs gated way-in simulation (+14 more)

### Community 42 - "Asking code: doubts, chooser, adaptive check"
Cohesion: 0.13
Nodes (10): The ladder's unseen steps become doubts and go on one evening card (ladder_doubts, evening_card), MIN_GAIN_BITS, Ask, choose, Doubt, entropy(), evening_card(), ladder_doubts() (+2 more)

### Community 43 - "Experiment plan, risks and checks 2"
Cohesion: 0.14
Nodes (23): Checks: gain of voice over words (B4 vs B1), conflict accuracy, per-source ablation, Novelty during enrollment, Before the interview: synthetic simulation of E1/E2/E3/E4/E9/E19/E20-like experiments, Claims ledger (days 1-30), CREMA-D, E1 Person normalisation, E13 Physiological confounders, E14 Person leakage (+15 more)

### Community 44 - "Open paths code (paths, choose_paths)"
Cohesion: 0.12
Nodes (14): paths.py (open paths, everyday forms, signposting), after_review(), everyday_form(), open_plan, OpenPlan, severity_of, test_reflections_out_of_range_are_clamped(), test_anyone_can_choose_a_path_without_a_questionnaire() (+6 more)

### Community 45 - "Authorship and contributions"
Cohesion: 0.13
Nodes (9): Emanuele De Bernardis, Lenses, goals and sharing (original contribution 19): one reading in four lenses (science, feeling, cards, zodiac); goal calibrates what is switched on, sharing alone sets the questions; direction question and reappraisal of high-energy tension before a challenge; weekly overview as score and memory, MIT License, Nightlet SOUL layer, What 'precise' means, and eight states (original contribution 12), Simulation of the loop with synthetic users, Contribution 23: Small steps first — eight tracks in three rungs, keystone first step, load ceiling from sports science, pauses without blame, rule for enough, one-year simulation, The understanding layer (original contribution 18): the reflective part of SOUL as a way in rather than a signal (from the conversation with Nightlet's founder); prompts at hard moments to name, feel and see one's states, dosed by moment, bridge to people; checked on 462 real people from five open ESM studies (+1 more)

### Community 46 - "Body simulation code"
Cohesion: 0.18
Nodes (16): _answer(), _answer_slots(), answers_check(), _auc(), _copy(), _cortisol(), hints_check(), _person() (+8 more)

### Community 47 - "Archetype prototype"
Cohesion: 0.16
Nodes (10): Archetypes from a consenting cohort, new people matched after a few days (archetypes.fit, ArchetypeModel.start_engine; future phase, prototype), First synthetic archetype check: 24 consenting synthetic people of three types (serious face, flat voice, masks with words), 6 weeks, 10 seeds; generic vs pooled vs archetype start, Archetype demo setup: 24 synthetic people (3 types x 8), 4-day label-free signature, 3 archetypes, pooled-head control, up to 1 question a day, 10 seeds, Archetype, ArchetypeModel, fit(), _js(), _kmeans() (+2 more)

### Community 48 - "Lenses: astrology and personality evidence"
Cohesion: 0.12
Nodes (16): Bridge to people: when distress lasts (10 days in a row of mostly negative readings) the prompt points to a person, never to more time in the app, Understanding layer results: tense/low confusion 0.30 -> 0.17 (0.24 conservative), negative affect -10% (-4%) for people who need it; ~4 prompts a week vs ~1 for people doing well, understanding.NeedGate: watches share of negative readings and swaps of confidently separated negative states; decides only the bridge to a person, The reading barely changes (0.68 -> 0.69): better labels help the person more than the model, The step towards a person is precise: 12-16% of people who need it, about 0.1% of people doing well, Autonomy as a basic need: technology that supports it supports wellbeing (self-determination theory; Peters, Calvo & Ryan 2018); the person sets the direction with goal, sharing and their own words ("calmer evenings"), The bridge to people when hard days last is always on, whatever the goal or sharing, The goal calibrates the system: it decides what is switched on (easy questions, understanding layer, direction question, tension as fuel, what the week shows first), never how many questions (+8 more)

### Community 49 - "Astrology reflection code"
Cohesion: 0.20
Nodes (9): moon_age_days(), moon_longitude(), moon_phase(), moon_sign(), reflection_factors(), sun_sign(), _utc(), chart() (+1 more)

### Community 50 - "Question budget experiments (24-what-precise-means)"
Cohesion: 0.17
Nodes (16): What 'precise' means: agreement with the state the person would choose, per reading and per person (not intensity, mixed states or causes yet), E27 Four vs eight states, 24 — What "precise" means, and what happens with eight states, Eight states on the valence x arousal circumplex (intermediate states; chance 0.125), Experiments E27-E28 (four vs eight agreement and within-one; answers needed per user), Old question rule (ask only when 2-3 plausible) almost never fires with eight states (1.2 questions, 0.324), Eight states need ~50% more answers and ~twice the time (0.90 in 12 days instead of 8 at 2/day), Wide-question fix: offer the 3 most likely when more are plausible (ask_wide; 0.737 at 1/day, 0.841 at 2/day) (+8 more)

### Community 51 - "Body code: axes, state map, cortisol anchor"
Cohesion: 0.13
Nodes (4): StateMap, test_the_chooser_prefers_the_ask_that_settles_most_per_second(), test_the_mirror_waits_for_enough_answers_of_the_persons_own(), test_the_personal_map_moves_toward_the_persons_answers_and_ignores_hinted_ones()

### Community 52 - "Lenses code: presentation and traditions (schema)"
Cohesion: 0.16
Nodes (13): Input format: soulcal/schema.py (CSV columns or Reading objects), basic_emotions_to_states(), _clean_probs(), _finite(), _num(), _num_or_nan(), _probs(), _raw_probs() (+5 more)

### Community 53 - "Ladder rules and drop-out model"
Cohesion: 0.13
Nodes (7): _calibrate(), concern_gain(), days_seen(), questions_this_week(), rung_deltas(), rung_value(), Step

### Community 54 - "Speech front end and real-voice check"
Cohesion: 0.16
Nodes (17): Strong open speech models as the front end, calibration on top (original contribution 16), E31 First check on real voice, RAVDESS dataset (24 speakers, 8 emotions mapped to the four states), or any CSV of path, speaker, label, E31 signature arms on real voice: RAVDESS actors read the same two sentences neutral and in every emotion; neutral clips as enrollment, 1/2/4 clips per state as tagged readings, emotion directions from other speakers; voice only, Livingstone, Russo (2018) RAVDESS, RAVDESS, Not done yet, real data: E31 is written and tested on generated audio, signatures included (RAVDESS actors read the same sentences in every emotion); needs internet to download emotion2vec+ and RAVDESS (realvoice/), realvoice/: E31, the first check on real voice with an open speech-emotion model (+9 more)

### Community 55 - "Question budget and when to ask"
Cohesion: 0.20
Nodes (19): Too many questions, Per-state (class-conditional) conformal calibration, E20 Recurring situations, B. Ambiguous vs random question moments (no clear difference), Choosing when to ask helps when situations recur (tie with drifting mood, ambiguous wins with recurring situations), A budget is not optional (ask at 3 moments in 4 with a generic model), C. Conformal sets (coverage 0.905; ambiguous at 76% of moments), 18 — Simulation: what the method does on synthetic users (+11 more)

### Community 56 - "When the bracelet pulses: evidence"
Cohesion: 0.13
Nodes (14): 26 — When and how the bracelet should pulse, Azevedo et al. 2017 (Scientific Reports), When to pulse: pulse on a sure 'tense', offer when 'tense' is among the options, nothing for calm, energized, low or quiet, E32 pulse experiment, Slow heartbeat rhythm (80% of heart rate), Synthetic pulse check (python -m soulcal support), Per-person rhythm choice by Thompson sampling, After the calm minute (+6 more)

### Community 57 - "Ladder simulation code"
Cohesion: 0.19
Nodes (11): Engagement, first_steps(), _gains(), _merge(), _programme(), _run(), _saturate(), sensitivity() (+3 more)

### Community 58 - "Body code: axes, state map, cortisol anchor (body_states)"
Cohesion: 0.16
Nodes (6): Result: activation read 0.81, pleasantness 0.72, four states 0.62 at day 28 (baseline 0.46, population map 0.56), axes(), BodyLoad, Norms, Window, test_load_builds_slowly_and_the_night_counts()

### Community 59 - "One tap, many answers: doubts, asks, experiments"
Cohesion: 0.24
Nodes (13): 36. One tap, many answers, Asks: ways of asking with a cost in seconds, informing one or more doubts with reliability, Doubts: open questions with probability over answers, weighted by importance to care, E63: Mood field vs words, E65: Adaptive check replayed on full PHQ-9/GAD-7, E66: Doubts settled per second (chooser vs fixed schedule), Free notes and voice (docs/29): outside the budget, never asked, Gibbons et al. 2012 (computerised adaptive testing, r=0.95, 12 items) (+5 more)

### Community 60 - "Problem and evidence 2"
Cohesion: 0.15
Nodes (14): Masking (words vs face or voice), E21 Words vs expression, Empathic prompting (prompt-level incongruence handling), Personal incongruence score (Jensen-Shannon divergence vs personal usual distance), Learning whether the person masks or has a serious face, Label-free archetype signature from the first 4 days (usual look of each channel, rate of words-expression disagreement), grouped by k-means, RinDig AuditEngine, Dragut et al. (2026) Evaluating multimodal emotion recognition in proactive conversational agents (+6 more)

### Community 61 - "Simulation scripts and question budget results 2"
Cohesion: 0.17
Nodes (7): Days to 0.80/0.85/0.90 per budget (0.90 in 23/11/8/7 days), SPEED.md — Personalization speed per question budget (results), main(), curves(), main(), main(), run()

### Community 62 - "Cohort pilot and archetype path (25-coarse-to-fine-and-archetypes)"
Cohesion: 0.21
Nodes (16): Coarse to fine, cohort learning and archetype prototype (original contribution 13), E29 Level of detail per reading, Level of detail per reading in code (detail.level_of_detail): main state until the fine one is sure, for any model with finer labels, Switching questions to coarse slows learning (fine 0.91 vs 0.95 at day 28; drop on switch day), Coarse-to-fine comparison: eight from day one 0.55/0.75 vs per-reading 0.75/0.85 shown at day 3/7; fine 0.95 at day 28, 25 — Coarse to fine, and toward a system that reads people on its own, Fine precision (model's best guess among eight states), Level of detail chosen per reading (show main or fine state by certainty; fine questions from day one) (+8 more)

### Community 63 - "Clinical practice 2"
Cohesion: 0.21
Nodes (14): Claims ledger, 08 Evaluation: SOUL-Bench, Seven evaluation questions (answers needed, baseline gain, questions saved, voice vs words, coverage, drift, proximal calm), Where it may fail: flat voices, same-answer users, rare states, Label efficiency: area under the answers -> accuracy curve, Model ladder B0-B6, Split by person and in time, Prompt precision (alarm-fatigue metric) (+6 more)

### Community 64 - "Lenses code: presentation and traditions (understanding)"
Cohesion: 0.23
Nodes (7): Understanding layer in code: a finer word, the body mirror, a reflective question, a weekly story, a bridge to people; dosed at hard moments; need gate for the bridge (understanding.NeedGate, granularity_index, prompt; understanding_sim.understanding_check on open ESM data), Emotional granularity grows with repeated momentary reporting; measured by granularity_index, granularity_index(), NeedGate, prompt(), _person_run(), test_need_gate_and_prompts()

### Community 65 - "Speech front end and real-voice check (28-speech-front-end)"
Cohesion: 0.23
Nodes (16): Audio events (a laugh, a sigh, crying) as a natural next input, CosyVoice (FunAudioLLM): open text-to-speech, the open counterpart for generating speech; only matters for the optional calm voice, not for reading, ElevenLabs Scribe (commercial): speech to text in 90+ languages with non-speech event tags; a cloud reference point (ElevenLabs is best known for generating speech, not reading people), emotion2vec / emotion2vec+: open speech-emotion foundation model, tested across 10 languages; emotion2vec+ gives emotion scores directly; the how-it-is-said channel plus embeddings for a personal head, Handy (MIT, open source): offline speech-to-text app built on Whisper, Parakeet and others incl. SenseVoice; example of on-device transcription to fork, does not generate speech, Open models that understand speech well (speech to text and speech emotion as the front end), Parakeet (NVIDIA): speech to text, offline, Plug-in pipeline: on-device voice note -> speech to text (Whisper/Parakeet/SenseVoice) -> text emotion model -> text probabilities; speech emotion (emotion2vec+/SenseVoice SER) -> voice probabilities; bracelet HR, HRV, skin temperature, movement -> SoulEngine (+8 more)

### Community 66 - "Lenses: astrology and personality evidence (31-lenses-goals-and-sharing)"
Cohesion: 0.14
Nodes (12): Barnum effect: generic descriptions feel personal to almost everyone, Symbolic lens on prompts (weather, seasons, astrology), chosen by the person, Big Five predicts life outcomes about twice as well as MBTI-style types, Theory of constructed emotion (Barrett), Four lenses, one reading: science, feeling, cards, zodiac, Cards lens: Waite-Smith tarot card drawn from the signals, not by chance ('Your card: Nine of Wands (fire): guard up... What are you protecting right now?'); questions light or shadow in the card, figure moving or still, energy flowing or blocked, Feeling lens: words, body and weather images ('something pulling tight, like a storm building'); questions light or heavy, a lot of energy or little, pushing or holding back, Science lens: state with activation, valence and confidence plus the body signal; questions on valence, activation, effect (+4 more)

### Community 67 - "Analogous systems: sources 2"
Cohesion: 0.25
Nodes (14): Fitbit Body Response, BCI cross-subject/cross-session transfer learning, 11 — Analogous systems in other fields, Empatica Embrace wearable seizure detection, Fitbit Body Response (Google), Gboard federated learning with differential privacy, Tazarv et al. (2023) stress detector with ask-when agent, Abdel-Ghaffar et al. (2025) Fitbit Body Response (+6 more)

### Community 68 - "Question budget and when to ask (10-risks)"
Cohesion: 0.22
Nodes (14): Personal head (per-user, on-device), Shrinkage toward population, Situation memory next to the personal head, Broken guarantee (personal memory changes probabilities), Life change (situation memory), Reliability weight per answer, E22 Coverage after personalization, E23 Life change (+6 more)

### Community 69 - "Engine overview and commands (22-engine)"
Cohesion: 0.22
Nodes (14): Four factor layers: context, body, expression, reflection, Guardrail: Fisher exact test + Benjamini-Hochberg FDR 10%, Moon links significant on all data but failed correction and replication (no planted effect), Personal pattern graph (factor -> state links per person), Pattern graph written in project-map format (graph/build_map.py), Guardrail: discovery on first half, replication on second half (same direction), Supported vs exploratory links (exploratory never shown as finding), Personal patterns: demo-user (+6 more)

### Community 70 - "Speech front end and real-voice check 2"
Cohesion: 0.22
Nodes (11): Stronger speech front ends: how much calibration still adds (channels_sim.frontend_check), Real-voice check with an open speech-emotion model (E31), outside the engine (realvoice/e31_real_voice.py), 28 — Listening well from day one: open speech models as the front end, Check E31: on real voice with emotion2vec+ as front end, the personal baseline and a few answers per speaker beat the generic head and the zero-shot scores on held-out recordings of each speaker, E31 protocol: leave one speaker out; half of the held-out speaker's clips are the calibration pool, half the test; zero-shot, generic head, + personal baseline (unlabeled), + 2/4/8/16 answers, D. Synthetic check of stronger front ends (x1.5, x2, x3 clarity, personal habits unchanged; 5 seeds x 20 people, weeks 5-6): generic 0.62/0.74/0.82/0.91, with calibration 0.77/0.85/0.90/0.96, gain +0.16/+0.11/+0.08/+0.05, MFCC encoder (no download) as alternative to emotion2vec+, Public approach today: generic speech model + population body norms, nothing personal (0.41, right 52% when speaking) (+3 more)

### Community 71 - "Biofeedback and vibration evidence (haptics_sim)"
Cohesion: 0.27
Nodes (11): soulcal haptics command (tuning the pulse), Haptics synthetic check (assumed effects): heartbeat at 80% of live HR 0.72 vs fixed 60/min 0.53 vs 80% of resting HR 0.35; learned resonance breathing 0.81 in last 8 moments vs fixed 6/min 0.71, Tuning the pulse to each person (synthetic; the effects are assumptions from the literature), Rhythm results: fixed 60/min 0.53 (3.3% faster than the heart), 80% of resting HR 0.35, 80% of live HR 0.72, fixed 6/min breathing 0.71, learned resonance 0.73 (0.81 last 8), rhythm and rate learned 0.73 (0.81), Haptics setup: 5 seeds x 200 people, 24 tense moments each; effect = calming effect of one pulse (1.0 = full), _add(), breathing_effect(), haptics_check() (+3 more)

### Community 72 - "The boundary: no diagnosis, no gate, the rules"
Cohesion: 0.14
Nodes (10): MDR rule 11 (medical device risk), PHQ-9 / GAD-7 instruments, AI Act Article 50, Cut-offs as gates (rejected), MDCG 2019-11, EU MDR Rule 11, PHQ-9, Nightlet as a self-awareness company (+2 more)

### Community 73 - "Cohort pilot and archetype path"
Cohesion: 0.20
Nodes (8): calibrate_tau(), coarse_proba(), Detail, is_right(), level_of_detail(), _set(), test_level_of_detail_shows_main_state_until_fine_is_sure(), Still on paper: enrollment screens in the app (logic in anchors.py), reading audit batteries, cohort pilot, micro-randomised trials, support for "low", engine with more than four states

### Community 74 - "Biofeedback and vibration evidence (27-voice-and-vibration)"
Cohesion: 0.15
Nodes (10): Demo: today 0.57 vs baseline 0.63 vs engine 0.77 accuracy in week 6; 0.94 when speaking, Engine tests (31), incl. loop beats today and no supported moon pattern when none planted, One line on screen with the pulse; calm voice off by default (people are often not alone), When-to-pulse synthetic check: body alone helps 3% of tense moments (51% of pulses at excitement), generic reading 16%, calibrated decision 56-57% at 86-88% precision; learned rhythm 0.41 vs 0.36, Amazon Halo Tone: always-on band microphones analysing tone of voice; criticised for privacy, microphones removed, line discontinued 2023 (always-on listening costs trust), How others use voice (Nightlet episodic voice, Amazon Halo Tone, Kintsugi), Voice is an input: the person talks to the app; the bracelet does not speak (haptic core and sensor); the calm voice is an optional line of audio from the phone, off by default, Engine without the signature: generic speech model + body, personal baseline, answers (0.57, right 61% when speaking) (+2 more)

### Community 75 - "Problem and evidence (26-when-to-pulse)"
Cohesion: 0.18
Nodes (9): Hypotheses from words and voice; body sets intensity, Words/voice decide state, body sets intensity, Physiological prior (HR up, HRV down = arousal), learned away per person, Pulse effect: heart-rate and HRV recovery with a pulse minus the person's recovery without one; optional one-tap 'did it help?', How it fits together: bracelet reads body vs baseline; voice and words give direction and teach body-only moments; voice-note invitation on aroused body; pulse tied to heart or breathing when sure of tension; recovery on held-out moments tunes rhythm and rate, Interoception: the calming effect of an artificial heartbeat depends on how well people perceive their own body, so it is measured per person, Sources alone and together: body 0.52 (never speaks), voice 0.60, words 0.66, voice+words 0.69, voice+words+body 0.81 (speaks 58%, right 0.93), all four 0.82, Keio University (2021) Smartwatch artificial heartbeat reduces anxiety; effect depends on interoceptive ability (+1 more)

### Community 76 - "What the body can say: evidence, design, experiments (35-what-the-body-can-say)"
Cohesion: 0.18
Nodes (8): Bradley & Lang 1994, Self-Assessment Manikin, Desmet et al. 2016, Pick-A-Mood, Four states: calm, energized, tense, low, Personalised stress detection reviews 2022-2026, picture_answer(), Figure 16: What the body can say, and one tap, many answers, Panel A: share of moments read right from body alone (activation 0.79 to 0.81, pleasantness 0.66 to 0.72, four states 0.54 to 0.62 over 3-28 days; coin line 0.5), Disclaimer: synthetic people built from published findings, not evidence about real people

### Community 78 - "Coarse-to-fine and states simulation"
Cohesion: 0.29
Nodes (6): coarse_of(), coarse_proba(), evidence_vector(), run(), _threshold(), test_level_of_detail_per_reading_is_right_more_often_early()

### Community 79 - "Engine overview and commands (model)"
Cohesion: 0.22
Nodes (4): Explanation: evidence per channel for each reading (Decision.contributions), Reflective interpretability in AI mental-health support (Pendse et al. 2025): the person judges whether the reading makes sense, seeing what it rests on, Pendse et al. (2025) The agony of opacity: foundations for reflective interpretability in AI-mediated mental health support (arXiv 2512.16206), Learned channel weights (face 0.51, voice 0.59, words 0.73; start 0.50/0.60/0.80)

### Community 80 - "Biofeedback and vibration evidence (CHANNELS)"
Cohesion: 0.24
Nodes (10): Bracelet always on, app used in a share of moments: accuracy 0.77/0.69/0.62/0.51 at 100/50/25/10% app use, E33: voice check-ins at body-only moments with an aroused body (response rate, tense moments reached, felt intrusiveness), The less the person talks, the fewer tense moments the pulse can reach (76% -> 13%), while pulse precision stays high: the rule waits rather than guessing, Voice check-in: at a body-only moment with an aroused body and possible tension, invite a 5-second voice note, at most once a day (tense moments reached 28% -> 46% with ~1.9 invitations a week), B. Bracelet always on, app in a share of moments: body-only moments 0.67/0.61/0.52 at 50/25/10%; tense moments reached 76/45/27/13%, Voice, words, face and body (synthetic people), D. Stronger speech front ends: generic 0.62/0.74/0.82/0.91 vs with personal calibration 0.77/0.85/0.90/0.96 (gain +0.16/+0.11/+0.08/+0.05) as clarity is multiplied x1.5/x2/x3, personal habits unchanged, Channels setup: engine demo people, 5 seeds x 20 people, up to 1 question a day, 6 weeks, scored on weeks 5-6 before learning (+2 more)

### Community 81 - "Asking simulation code"
Cohesion: 0.33
Nodes (6): information_per_second(), People, _person(), run(), sensitivity(), simulate()

### Community 83 - "Two layers of care: evidence and results 2"
Cohesion: 0.28
Nodes (8): Henry et al. digital CBT-I, CBT for insomnia, Interoceptive exposure, Path: Sleep more deeply, Sleep restriction (full form), Stimulus control, Henry et al. Insomnia as mediating target for depressive symptoms (digital CBT-I), J Sleep Res, Professional only list (sleep_restriction, interoceptive_exposure)

### Community 84 - "What the body can say: evidence, design, experiments 2"
Cohesion: 0.25
Nodes (8): Body simulation: 160 synthetic people, 28 days, half-hour windows, 3 picture answers a day, Brown et al. 2020 (body-feeling coherence), E62: The mirror for high-alexithymia people (TAS-20), Limits: a model not evidence; simple cortisol model; picture-style bias; body awareness can raise worry, People who find it hard to say how they feel (alexithymia), Quadt et al. 2021, ADIE trial (interoceptive training), Result: mirror raises right answers 0.44 to 0.50 for those who find it hard to say, Sensitivity (18 settings): four states 0.54-0.65, no skin conductance 1-3 points lower

### Community 86 - "One tap, many answers: doubts, asks, experiments (36-one-tap-many-answers) 2"
Cohesion: 0.33
Nodes (6): The body reads how much (activation); voice and words read which way (pleasant or not): fuse the body axes with the other channels, Default bias of a pre-filled form, "Did it help?" for Calm now and the pulse: one more line on the evening card on days a pulse was used, E64: Evening card default bias (micro-randomised), Read through the knowledge graph (round 16): nine new areas, 54 links to ten existing ones; three findings, Sensitivity (27 settings): 3.0-3.9x less time; check never worse; unseen step 0.85 when only 60% fix wrong lines

### Community 87 - "Lenses: reappraisal and situation memory (README)"
Cohesion: 0.40
Nodes (5): soulcal command line: pytest (31 tests), bench, demo, run (--birth-date), archetypes, support, channels, haptics, anchors, understanding, lenses, soulcal — the SOUL-Calibrate engine (engine README), soulcal: decision and personalization layer on any face, voice and text emotion model plus bracelet signals (baseline, fusion, conformal speak/ask/quiet, memory, corrections, disagreement, pattern graph), soulcal understanding command: the understanding layer, people from open ESM data, Astrology reflection layer

### Community 88 - "One tap, many answers: doubts, asks, experiments (36-one-tap-many-answers)"
Cohesion: 0.53
Nodes (5): Asking simulation: 2,000 synthetic people, 28 days, three ways of asking, Way 3: one tap, many answers (59 s/week, 14.5 labels, 3.3 check items, 0.68 things known per second), Way 2: pictures for the moment (174 s/week), Way 1: separate questions (191 s/week, 6.6 labels, 9 check items), Panel B: seconds a week the person spends (191 / 174 / 59 s; 6.6 / 6.6 / 14.5 labels; check 9 / 9 / 3.3 items)

### Community 89 - "Calm now and support policy (docs)"
Cohesion: 0.40
Nodes (4): FDA De Novo DEN200033 NightWare, Bracelet pulse support, Calm now button, Tuning the pulse (live heart rate, resonance breathing)

### Community 90 - "Pulse rhythm code (channels_sim)"
Cohesion: 0.40
Nodes (5): 20% of eligible moments held out at random: a micro-randomised trial inside the product, When to pulse (synthetic people; the effect of a pulse is an assumption), Policy comparison: body alone 3% tense helped, generic 16%, calibrated fixed 56%, learned 57% (extra recovery 0.41); turned off 0% / 0% / 2% / 6%, Pattern learned per person after 6 weeks: right one for 72% of people (50% by chance), effect error 0.51, Support demo setup: 20 synthetic people x 5 seeds, 6 weeks, assumed effect 1.0 for the suiting pattern vs 0.2, 5% turn-off per false pulse, same gates, 20% held out

### Community 92 - "User control and situations 4"
Cohesion: 0.60
Nodes (3): aggregate(), fmt(), main()

## Knowledge Gaps
- **111 isolated node(s):** `Claims ledger (days 1-30)`, `MSP-Podcast dataset`, `Stage 0 — Foundations`, `Stage 4 — Product`, `Accuracy by week: today 0.60->0.57, baseline 0.68->0.63, SOUL-Calibrate 0.68->0.77` (+106 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 431 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `27 — Voice and vibration: what each is for, and how to integrate them` connect `Biofeedback and vibration evidence` to `Pulse rhythm code`, `Question budget and when to ask (10-risks)`, `Problem and evidence`, `Biofeedback and vibration evidence (haptics_sim)`, `Engine overview and commands`, `Speech front end and real-voice check 2`, `Biofeedback and vibration evidence (27-voice-and-vibration)`, `Problem and evidence (26-when-to-pulse)`, `Authorship and contributions`, `Analogous systems: sources`, `README: voice, vibration and the loop`, `Question budget and when to ask (20-recurring-situations)`, `Biofeedback and vibration evidence (CHANNELS)`, `Voice-and-body signatures (anchors)`, `Clinical practice`, `Experiment plan, risks and checks`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Are the 14 inferred relationships involving `Reading` (e.g. with `ArchetypeModel` and `fit()`) actually correct?**
  _`Reading` has 14 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Claims ledger (days 1-30)`, `MSP-Podcast dataset`, `Stage 0 — Foundations` to the rest of the system?**
  _111 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `First simulation code` be split into smaller, more focused modules?**
  _Cohesion score 0.08404294705664568 - nodes in this community are weakly interconnected._
- **Why does `References` connect `Clinical practice` to `Ideas from prior work: deviation and audit`, `Two layers of care: evidence and results`, `Analogous systems: sources`, `README: voice, vibration and the loop`, `Symbolic lenses and the reflection guardrails`, `Active questions and decision rule`, `Understanding layer concept`, `Lenses: reappraisal and situation memory`, `Enrollment details`, `Biofeedback and vibration evidence`, `Small steps: tracks, rungs and evidence 2`, `Cohort pilot and archetype path (19-private-cohort-pilot)`, `Problem and evidence`, `Authorship and contributions`, `Speech front end and real-voice check`, `When the bracelet pulses: evidence`, `Problem and evidence 2`, `Speech front end and real-voice check (28-speech-front-end)`, `Analogous systems: sources 2`, `Question budget and when to ask (10-risks)`, `Calm now and support policy (docs)`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `SoulEngine` (e.g. with `State map: axes to four states, population map shrunk to personal map (~8 answers per state)` and `The body reads how much (activation); voice and words read which way (pleasant or not): fuse the body axes with the other channels`) actually correct?**
  _`SoulEngine` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `Lenses code: presentation and traditions` be split into smaller, more focused modules?**
  _Cohesion score 0.058384547848990345 - nodes in this community are weakly interconnected._