# Graph Report - graph-src  (2026-12-02)

## Corpus Check
- 160 files · ~172,000 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2689 nodes · 7412 edges · 105 communities (92 shown, 13 thin omitted)
- Extraction: 83% EXTRACTED · 17% INFERRED · 0% AMBIGUOUS · INFERRED: 1255 edges (avg confidence: 0.87)
- Token cost: 290,758 input · 0 output

## Community Hubs (Navigation)
- Training at scale and real-voice runs (docs/40)
- Speech front end and real-voice check (e31_real_voice)
- One loop: companion and checks at the door
- Personal adapters code
- Lenses code: presentation and traditions (presentation)
- Engine overview and commands
- Lenses: reappraisal and situation memory
- Understanding layer concept
- Signature checks (code)
- User control and situations
- Situation memory and fusion code
- Two layers of care: evidence and results
- README: voice, vibration and the loop
- Clinical practice
- Active questions and decision rule
- Care graph and small-steps evidence
- Simulation scripts and question budget results
- Problem and evidence
- Lenses code: presentation and traditions 2
- Ideas from prior work: deviation and audit
- Signature checks (code) (baseline)
- Voice benchmark scripts (E69, E70)
- Enrollment details
- Small steps: tracks, rungs and evidence
- First simulation code
- Lenses: reappraisal and situation memory (30-understanding-layer)
- Lenses code: presentation and traditions
- What the body can say: evidence, design, experiments
- The voice channel in PyTorch (docs/39)
- Speech model fine-tuning code (backbone, E70)
- Ideas from prior work: deviation and audit 2
- Biofeedback and vibration evidence
- Ladder code (small steps first)
- First simulation code 2
- Voice reader: the two fields the engine reads
- Question budget and when to ask (20-recurring-situations)
- Clinically inspired, open to everyone
- Care planner code and tests
- Pulse rhythm code 2
- Experiment plan, risks and checks
- Care simulation (code)
- Symbolic lenses and the reflection guardrails
- Voice-and-body signatures (anchors)
- Question budget experiments
- Small steps: experiments and Calm now
- Authorship and contributions
- Body simulation code
- Question budget and when to ask
- Asking code: doubts, chooser, adaptive check
- Tarot cards per feeling
- One loop: companion and checks at the door 2
- One tap, many answers: doubts, asks, experiments
- Analogous systems: sources
- Pulse rhythm code 2 2
- Pulse rhythm code
- Cohort pilot and archetype path (25-coarse-to-fine-and-archetypes)
- App, bridge to people, suggestions
- Body code: axes, state map, cortisol anchor (body_states)
- Open paths code (paths, choose_paths)
- Pulse rhythm code 2
- Experiment plan, risks and checks 2
- Lenses: astrology and personality evidence (31-lenses-goals-and-sharing)
- Lenses code: presentation and traditions 3
- Asking simulation code
- Body code: axes, state map, cortisol anchor
- Voice-and-body signatures (anchors) (anchors)
- First simulation code 2
- Clinical practice 2
- Ladder simulation code
- Cohort pilot and archetype path
- Question budget experiments (24-what-precise-means)
- The voice channel in PyTorch (docs/39) 2
- Astrology reflection code
- Analogous systems: sources 2
- Two layers of care: evidence and results 2
- Biofeedback and vibration evidence (haptics_sim)
- Ladder rules and drop-out model
- Lenses code: presentation and traditions 2
- Two layers of care: evidence and results 2 2
- Fine-tuning a speech transformer (E70 code)
- First simulation code 2 2
- Cohort pilot and archetype path (19-private-cohort-pilot) 2
- Small steps: tracks, rungs and evidence 2
- Asking code: doubts, chooser, adaptive check (ingestion)
- Lenses: astrology and personality evidence
- Body code: axes, state map, cortisol anchor (body_states) 2
- Voice-and-body signatures (anchors) 2
- Question budget and when to ask (10-risks)
- Care planner code and tests 2
- Lenses code: presentation and traditions 3 2
- Two layers of care: evidence and results 3
- The boundary: no diagnosis, no gate, the rules
- Care planner code and tests 3
- Pulse rhythm code 3
- When the bracelet pulses: evidence
- Signature checks (code) 2
- Question budget and when to ask (20-recurring-situations) 2
- Experiment plan, risks and checks 2 2
- SOUL-Bench ladder B0-B6
- Accuracy by week: today 0.60->0.57, base
- Accuracy when speaking: today 0.77->0.68
- Share of readings where Nightlet speaks 
- Question budget: light / standard / fast
- Words vs face/voice disagreement

## God Nodes (most connected - your core abstractions)
1. `References` - 91 edges
2. `Reading` - 77 edges
3. `30 · The understanding layer` - 70 edges
4. `SoulEngine` - 69 edges
5. `Experiment plan E1-E58` - 62 edges
6. `README: SOUL-Calibrate` - 61 edges
7. `22. Engine doc` - 60 edges
8. `Profile` - 54 edges
9. `05 Active questions` - 51 edges
10. `29 — Your voice, your body, your signature: one fixed sentence, three uses` - 51 edges

## Surprising Connections (you probably didn't know these)
- `technique: affect labeling` --semantically_similar_to--> `Affect labeling (Lieberman et al., 2007)`  [INFERRED] [semantically similar]
  engine/soulcal/care.py → docs/05-active-questions.md
- `Connect track: one message to someone (7) -> short meeting or call (25) -> exposure ladder for social fears (60)` --semantically_similar_to--> `programme: Social anxiety (internet CBT with exposure)`  [INFERRED] [semantically similar]
  docs/34-small-steps-first.md → engine/soulcal/care.py
- `Sleep track: fixed wake-up time (5) -> wind-down, get up if awake (20) -> sleep window, CBT-I, clinical check (45)` --semantically_similar_to--> `programme: Sleep (digital CBT for insomnia)`  [INFERRED] [semantically similar]
  docs/34-small-steps-first.md → engine/soulcal/care.py
- `Sleep track: fixed wake-up time (5) -> wind-down, get up if awake (20) -> sleep window, CBT-I, clinical check (45)` --semantically_similar_to--> `technique: stimulus control`  [INFERRED] [semantically similar]
  docs/34-small-steps-first.md → engine/soulcal/care.py
- `Activate track: one small thing that used to feel good (10) -> plan three things (25) -> full activity schedule (45)` --semantically_similar_to--> `programme: Behavioural activation`  [INFERRED] [semantically similar]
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
- **E69 benchmark and results** — realvoice_e69_voicehead, realvoice_voicehead_benchmark_evaluate, realvoice_synthetic_results_e69_synthetic, realvoice_synthetic_results_e69_synthetic_audio, docs_39_voice_channel_in_pytorch_e69_experiment [EXTRACTED 1.00]
- **CPU fine-tuning recipe for emotion2vec (E70)** — docs_40_training_infrastructure_cache_frozen_states, docs_40_training_infrastructure_partial_finetune_top_k, docs_40_training_infrastructure_leave_actors_out, realvoice_e70_finetune_emotion2vec [EXTRACTED 1.00]
- **Eight-state granularity: problem, fix and cost** — docs_24_what_precise_means_eight_states, docs_24_what_precise_means_failed_old_question_rule, docs_24_what_precise_means_wide_questions, docs_24_what_precise_means_fifty_percent_more_answers, docs_24_what_precise_means_within_one [EXTRACTED 1.00]
- **One fixed sentence, three moments: enrollment, daily anchor, tagged reading -> personal signature** — docs_29_voice_signatures_one_fixed_sentence_three_moments, docs_29_voice_signatures_enrollment, docs_29_voice_signatures_daily_anchor, docs_29_voice_signatures_tagged_reading, docs_29_voice_signatures_personal_signature [EXTRACTED 1.00]
- **Governance principles of the roadmap** — docs_17_roadmap_and_governance_numbered_stages, docs_17_roadmap_and_governance_claims_ledger, docs_17_roadmap_and_governance_decision_log, docs_17_roadmap_and_governance_same_harness [EXTRACTED 1.00]
- **Words vs face/voice incongruence related work** — docs_references_stacchio_empathic_prompting, docs_references_dragut_2026, docs_references_hoque_picard, docs_21_text_face_incongruence_incongruence_as_reason_to_ask [EXTRACTED 1.00]
- **Input checks at the door** — engine_soulcal_schema_clean_reading, engine_soulcal_schema_read_csv_checked [EXTRACTED 1.00]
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
- **Training loop capabilities of voicehead/trainer.py** — realvoice_voicehead_trainer_trainer, docs_40_training_infrastructure_memory_mapped_embeddings, docs_40_training_infrastructure_wave_augmentation, docs_40_training_infrastructure_mixed_precision, docs_40_training_infrastructure_gradient_accumulation, docs_40_training_infrastructure_ema_best_checkpoint, docs_40_training_infrastructure_exact_resume, docs_40_training_infrastructure_ddp_torchrun, docs_40_training_infrastructure_run_record [EXTRACTED 1.00]
- **Four evidence-based ingredients of the understanding layer** — docs_30_understanding_layer_affect_labeling, docs_30_understanding_layer_emotional_granularity, docs_30_understanding_layer_body_mirror, docs_30_understanding_layer_reflection_prompts [EXTRACTED 1.00]
- **On-phone personalisation flow** — realvoice_voicehead_reader_voicereader, realvoice_voicehead_train_personalise, realvoice_voicehead_model_personaladapter, docs_39_voice_channel_in_pytorch_adapter_guard, docs_39_voice_channel_in_pytorch_personal_baseline [EXTRACTED 1.00]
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
- **Personal layer: baseline, adapters, full refit** — docs_39_voice_channel_in_pytorch_personal_baseline, docs_39_voice_channel_in_pytorch_auto_adapter, docs_39_voice_channel_in_pytorch_full_refit, realvoice_real_results_e69_emotion2vec_base_adapter_levels [INFERRED 0.85]
- **Private cohort: consent level 2 -> pilot -> E19 -> cohort transfer evidence** — docs_15_labels_and_consent_consent_level_2_research_cohort, docs_19_private_cohort_pilot_private_cohort_pilot, docs_16_experiments_e19, docs_18_simulation_cohort_transfer, sim_results_results_table_e_cohort_transfer, docs_19_private_cohort_pilot_held_out_users [INFERRED 0.85]
- **Pulse calibrated to the person: live heart rate, interoception and resonance breathing rate, implemented in SupportConfig/SupportPolicy and checked in haptics_sim** — docs_27_voice_and_vibration_calibration_to_live_heart_rate, docs_27_voice_and_vibration_interoception, docs_27_voice_and_vibration_resonance_breathing_rate, engine_soulcal_support_supportconfig, engine_soulcal_support_supportpolicy_breathing_rate, engine_soulcal_haptics_sim_haptics_check [INFERRED 0.85]
- **Voice model to engine signature hand-off** — realvoice_voicehead_reader_voicereader, engine_soulcal_engine_engineconfig, engine_soulcal_engine_soulengine_set_signature_population, engine_soulcal_anchors_signaturemodel, engine_soulcal_schema_reading [INFERRED 0.85]

## Communities (105 total, 13 thin omitted)

### Community 0 - "Training at scale and real-voice runs (docs/40)"
Cohesion: 0.04
Nodes (24): 40. Training at scale: the loop, the records, and fine-tuning a speech transformer, E70: fine-tuning top blocks vs frozen encoder, emotion2vec base (clean control), emotion2vec+ base, RAVDESS (24 actors, 1,440 speech clips), perturb(), E70 results: fine-tuning top 2 blocks of emotion2vec base vs frozen, _data() (+16 more)

### Community 1 - "Speech front end and real-voice check (e31_real_voice)"
Cohesion: 0.06
Nodes (57): Strong open speech models as the front end, calibration on top (original contribution 16), E31 First check on real voice, Audio events (a laugh, a sigh, crying) as a natural next input, CosyVoice (FunAudioLLM): open text-to-speech, the open counterpart for generating speech; only matters for the optional calm voice, not for reading, 28 — Listening well from day one: open speech models as the front end, Check E31: on real voice with emotion2vec+ as front end, the personal baseline and a few answers per speaker beat the generic head and the zero-shot scores on held-out recordings of each speaker, E31 protocol: leave one speaker out; half of the held-out speaker's clips are the calibration pool, half the test; zero-shot, generic head, + personal baseline (unlabeled), + 2/4/8/16 answers, ElevenLabs Scribe (commercial): speech to text in 90+ languages with non-speech event tags; a cloud reference point (ElevenLabs is best known for generating speech, not reading people) (+49 more)

### Community 2 - "One loop: companion and checks at the door"
Cohesion: 0.06
Nodes (33): Doc 38: One loop from inputs to outputs, Body axes not yet fused into the reading, Care half (care, care_ladder, paths, ingestion, body_states), Inputs (words, voice, face, body, answers, Calm now, paths, risk), Reading half (schema, baseline, model, engine, lens_session, support), DAY.md: one loop demo output, The evening summary, The last day, 2026-09-27 trace (+25 more)

### Community 3 - "Personal adapters code"
Cohesion: 0.06
Nodes (29): On-phone footprint (197,639 params, 0.07 ms/clip), Temperature scaling (out-of-fold, bounded 0.5-5), _model(), test_an_adapter_at_zero_changes_nothing(), test_auto_level_only_tries_what_the_answers_can_support(), test_backbone_fine_tuning_unfreezes_only_the_top_layers(), test_benchmark_runs_end_to_end_and_compares_with_e31(), test_engine_refuses_a_population_of_the_wrong_shape() (+21 more)

### Community 4 - "Lenses code: presentation and traditions (presentation)"
Cohesion: 0.07
Nodes (22): Lenses, goals and sharing in code: one reading in four lenses; goals and sharing that calibrate the engine; direction question and reappraisal before a challenge; weekly overview as score and memory (presentation.configure, present, question, canonical, reappraisal, week_overview; understanding_sim.settings_check), LensSession, lenses_demo(), canonical(), configure(), Plan, present(), question() (+14 more)

### Community 5 - "Engine overview and commands"
Cohesion: 0.06
Nodes (45): AI Act Annex III high-risk emotion recognition, E48 Why and not me (randomised): "this rests on..." raises trust that the reading makes sense, with a lower "not me" rate over time; refuted by no difference in trust or contest rate, soulcal archetypes command (future phase, synthetic cohort), soulcal channels command (voice, words, face, body), Concept-to-code map, One-tap "not quite" corrections (SoulEngine.correct), Demo: today 0.57 vs baseline 0.63 vs engine 0.77 accuracy in week 6; 0.94 when speaking, 22. Engine doc (+37 more)

### Community 6 - "Lenses: reappraisal and situation memory"
Cohesion: 0.05
Nodes (51): Accepting negative emotions predicts better psychological health months later (Ford et al. 2018): the week is described, not graded, Arousal reappraisal: saying 'I am excited' before a stressful task raises excitement and performance vs 'I am calm', with no drop in anxiety (Brooks 2014); high to high arousal, Astrology use surveys: Pew 2024, 30% of US adults consult astrology, tarot or a fortune teller yearly (mostly for fun); Harris Poll 2024, ~a third say astrology helps them understand themselves (31%) or reflect (30%), Autonomy as a basic need: technology that supports it supports wellbeing (self-determination theory; Peters, Calvo & Ryan 2018); the person sets the direction with goal, sharing and their own words ("calmer evenings"), Big Five predicts life outcomes about twice as well as MBTI-style types, Birth charts do not predict personality: astrologers cannot match charts to personality tests (Carlson 1985), Direction of energy (pushing vs holding back), Direction question: after high energy, 'is it pushing you forward or holding you back?' (+43 more)

### Community 7 - "Understanding layer concept"
Cohesion: 0.09
Nodes (49): The understanding layer (original contribution 18): the reflective part of SOUL as a way in rather than a signal (from the conversation with Nightlet's founder); prompts at hard moments to name, feel and see one's states, dosed by moment, bridge to people; checked on 462 real people from five open ESM studies, A person who does not know what they feel in code: ask what it is like (pleasant? energy?), body first, weigh answers by reliability (understanding.compose, body_first, AnswerReliability; understanding_sim.answers_check), Naming the feeling (affect labeling) lowers amygdala response and distress, Alexithymia (low emotional awareness; TAS-20), understanding.AnswerReliability: weighs each answer by how often this person agrees with confident readings (one-person Dawid & Skene), answers_check simulation on the 462 real profiles: hard quarter vs others, 3 seeds (python -m soulcal understanding), Ask what it is like, not its name: pleasant or unpleasant first (valence), then a lot of energy or little, with 'not sure' always allowed, Emotional awareness improves with training (interventions reduce alexithymia, g = -0.52; mindfulness lowers TAS-20 by ~5 points) (+41 more)

### Community 8 - "Signature checks (code)"
Cohesion: 0.10
Nodes (20): Conformal set, speak / ask / quiet, daily question budget (SoulEngine.observe); adaptive per-person thresholds (SoulEngine._learn), User-chosen question hours (evenings only costs accuracy unless one more question is allowed), offer_tagged_today(), engine_check(), checkin_check(), EngineConfig, SoulEngine, Profile (+12 more)

### Community 9 - "User control and situations"
Cohesion: 0.11
Nodes (23): main(), mean_runs(), main(), run(), answer(), configure_states(), exp_life_change(), exp_situations() (+15 more)

### Community 10 - "Situation memory and fusion code"
Cohesion: 0.07
Nodes (13): Fusion of face, voice, words and body with missing channels (model.FusionHead); personal head shrunk toward a transparent prior (FusionHead.update), Physiological prior (HR up, HRV down = arousal), learned away per person, Situation memory in code (model.SituationMemory): time, day and what the channels say, Words vs expression: 29 questions, 48% at real masking (masking 9% of readings), EMA, calibrate_thresholds(), _js_bits(), _softmax() (+5 more)

### Community 11 - "Two layers of care: evidence and results"
Cohesion: 0.06
Nodes (38): Barlow et al. 2017 (Unified Protocol), Bastiaansen et al. 2022 (ZELF-i), Care graph (concerns, processes, techniques, programmes, checks), Concern sharing by process-profile cosine (>=0.45), Connor et al. 2001 (Mini-SPIN), Freeman et al. 2017 (OASIS), Johansson et al. 2012, Layer-2 planner — care.plan(Intake) six rules (+30 more)

### Community 12 - "README: voice, vibration and the loop"
Cohesion: 0.07
Nodes (39): SOUL (State Observation & Understanding Layer), Novelty during enrollment, Speaker recognition enrollment, E9 Drift, Voice and body together beat either alone (0.82 vs voice 0.69, body 0.65): the signature is multimodal by design, Amazon Halo Tone (discontinued 2023), Amazon always-listening band, anchors.SignatureModel module: voice-and-body signatures from one fixed sentence (enrollment, daily anchor, tagged readings); what changes in the person (+31 more)

### Community 13 - "Clinical practice"
Cohesion: 0.07
Nodes (43): 03 Session anchor (5 seconds), openSMILE eGeMAPS features (88) computed on phone, Fitbit Body Response, EU AI Act Article 5(1)(f), 09 Privacy and regulation, BCI cross-subject/cross-session transfer learning, 11 — Analogous systems in other fields, Empatica Embrace wearable seizure detection (+35 more)

### Community 14 - "Active questions and decision rule"
Cohesion: 0.10
Nodes (39): Measurement reactivity, Active questions, Affect labeling (Lieberman et al., 2007), Prompt as clinical alarm (alarm fatigue), Class-conditional (per-state) conformal calibration, Conformal prediction set as question options, Clinical skills training: naming emotions (DBT), 05 Active questions (+31 more)

### Community 15 - "Care graph and small-steps evidence"
Cohesion: 0.14
Nodes (41): Pauley et al. 2021, Calm track: 2 minutes slow breathing with the bracelet (14) -> 5 min twice a day (35) -> daily breathing biofeedback (70), Worry track: Drafts, tonight's worry in a note (10) -> 15 min worry time (25) -> question the worry (50), CBT for worry, Pauley et al. (2021) Digital interventions for anxiety disorders meta-analysis, Psychol Med, concern: I feel low, things have lost their taste, concern: I have sudden waves of panic, concern: I sleep badly (+33 more)

### Community 16 - "Simulation scripts and question budget results"
Cohesion: 0.11
Nodes (12): main(), main(), main(), main(), main(), main(), main(), main() (+4 more)

### Community 17 - "Problem and evidence"
Cohesion: 0.08
Nodes (37): Barrett et al. 2019 (faces not reliable emotion read-outs), 00 The problem, Fisher, Medaglia & Jeronimus 2018 (group-to-individual generalisability), Koch et al. 2026 in-the-wild smartphone voice study, Audio-language models follow words not voice (LISTEN, VoxParadox), Missing labels, Moving reference (people change over weeks), Physiological confounders (exercise, caffeine, alcohol, cycle, medication) (+29 more)

### Community 18 - "Lenses code: presentation and traditions 2"
Cohesion: 0.10
Nodes (18): Understanding layer in code: a finer word, the body mirror, a reflective question, a weekly story, a bridge to people; dosed at hard moments; need gate for the bridge (understanding.NeedGate, granularity_index, prompt; understanding_sim.understanding_check on open ESM data), understanding_demo(), AnswerReliability, granularity_index(), NeedGate, prompt(), answers_check(), _ar() (+10 more)

### Community 19 - "Ideas from prior work: deviation and audit"
Cohesion: 0.08
Nodes (33): RinDig open-source projects, RinDig open-source projects (inspiration for docs/14 and docs/17), Check: questions/day, answer rate, 'none of these' share, per-state coverage, gain per question, Claims ledger, 08 Evaluation: SOUL-Bench, Seven evaluation questions (answers needed, baseline gain, questions saved, voice vs words, coverage, drift, proximal calm), Where it may fail: flat voices, same-answer users, rare states, Label efficiency: area under the answers -> accuracy curve (+25 more)

### Community 20 - "Signature checks (code) (baseline)"
Cohesion: 0.10
Nodes (16): _to_reading(), PersonalBaseline, _bh(), factors_for(), find_patterns(), _fisher_two_sided(), Link, report() (+8 more)

### Community 21 - "Voice benchmark scripts (E69, E70)"
Cohesion: 0.13
Nodes (21): e69_voicehead.py, _backbone(), main(), _real(), e70_finetune_emotion2vec.py, load_model(), main(), run() (+13 more)

### Community 22 - "Enrollment details"
Cohesion: 0.12
Nodes (38): Cold start, Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin), 02 Enrollment (entry calibration), Ihori et al. 2025 in-context personalization (NTT), Islam & Washington self-supervised personal pre-training, Meta-PerSER (Interspeech 2025), Triantafyllopoulos et al. 2022 speaker enrolment, Trap: baseline absorbs anomalous days (normalising long stress) (+30 more)

### Community 23 - "Small steps: tracks, rungs and evidence"
Cohesion: 0.09
Nodes (35): Karyotaki et al. 2015 dropout predictors, Ablation: growing too fast (weekly step, no readiness, no ceiling) — 62% engaged at 90 days, 30% at one year, 0.82 SD, Behavioural activation graded task assignment (simple to harder activities), Baumel et al. 2019 (JMIR): median app retention 3.9% at 15 days, 3.3% at 30 days, Drop-out model: one 50-minute programme loses ~30% in 8 weeks; rises with minutes and spikes, falls 40% after 0.15 SD early improvement; gains fade up to 25% unless habits, Simulated person with low mood: small pleasant thing -> plan three things -> activity schedule -> message -> wake-up time, Simulated person with sleep, low mood and worry: wake-up time -> wind-down -> Drafts -> sleep window -> worry time -> walking, Gabbett 2016: training-load spikes (acute:chronic ratio above ~1.5) raise injury risk (+27 more)

### Community 24 - "First simulation code"
Cohesion: 0.19
Nodes (25): main(), style(), summarise(), make_population(), _neighbour(), SimConfig, User, _acc() (+17 more)

### Community 25 - "Lenses: reappraisal and situation memory (30-understanding-layer)"
Cohesion: 0.09
Nodes (33): Answers results: hard quarter right answers 0.75 -> 0.89 (0.82 conservative) with what-it-is-like questions, 0.92 with body first; gap to others 10 points -> 1-3; reading +4-5 points, level with others, Lowest quarter of differentiation: answers right 75% vs 85% for the others, Emotion knowledge raises differentiation (short emotion-knowledge intervention; online emotion-word training partial effects, 2024), Understanding layer results: tense/low confusion 0.30 -> 0.17 (0.24 conservative), negative affect -10% (-4%) for people who need it; ~4 prompts a week vs ~1 for people doing well, Finding: people with more negative affect tell their negative emotions apart less well (Spearman rho = -0.27, p < 1e-8), 'Needs it': top quarter of negative affect or bottom quarter of differentiation (42% of people; overlap 8%, two different needs), Negative-emotion differentiation (1 minus the mean correlation between negative emotions), Open experience-sampling data: 462 people with 30+ prompts from five studies (archive jmbh/EmotionTimeSeries); person-level summaries only (esm_profiles.json, sim/esm/extract_profiles.py) (+25 more)

### Community 26 - "Lenses code: presentation and traditions"
Cohesion: 0.11
Nodes (22): seconds_per_week(), bench_table(), _only(), _running_average(), _score(), soul_bench(), anchors_demo(), archetypes_demo() (+14 more)

### Community 27 - "What the body can say: evidence, design, experiments"
Cohesion: 0.11
Nodes (28): 35. What the body can say, arXiv 2604.12671 (2026): wearables plus saliva cortisol, Behnke et al. 2022 (positive emotions autonomic, 120 articles), Bradley & Lang 1994, Self-Assessment Manikin, Brown et al. 2020 (body-feeling coherence), Campbell & Ehlert 2012 (cortisol vs felt stress, 49 studies), Cortisol sub-study: home saliva 4x/day, 2 days, twice; hair cortisol at start and month 3; ~100 people, Desmet et al. 2016, Pick-A-Mood (+20 more)

### Community 28 - "The voice channel in PyTorch (docs/39)"
Cohesion: 0.07
Nodes (27): 16. Experiments, Doc 22: Engine, Doc 28: Speech front end, 39. Voice channel in PyTorch, Auto personal adapter (16 answers), E31 scikit-learn voice head, Experiment E69: PyTorch voice channel vs E31 inside the engine, emotion2vec base clean control (+19 more)

### Community 29 - "Speech model fine-tuning code (backbone, E70)"
Cohesion: 0.08
Nodes (15): Affine adapter in signature space (16 numbers), Fine-tuning speech encoder top layers (wav2vec 2.0 / HuBERT / WavLM), Bias adapter (4 numbers), Experiment E70: fine-tuned top of speech model vs frozen encoder, LoRA adapter with fixed down-projection (1,040 numbers), Personal adapters (bias / affine / LoRA / auto), AttentionPool, _augment() (+7 more)

### Community 30 - "Ideas from prior work: deviation and audit 2"
Cohesion: 0.09
Nodes (22): Calibration vs representation diagnosis, Integer additive model on bracelet, Diagnostic drift of language, Assist_CLI-V2 repository, 13 — Ideas reused from the author's prior work, efficient-on-device-ai repository, IDS-KAN repository, kan-ids-v2 repository (KAN-IDS drift-adaptation study) (+14 more)

### Community 31 - "Biofeedback and vibration evidence"
Cohesion: 0.12
Nodes (31): The body triggers, the voice decides, the vibration acts (original contribution 15): voice moments teach body-only moments, voice check-in, pulse tied to live heart rate and resonance breathing, Synthetic checks of sources (voice, words, face, body), app use, voice check-ins and pulse tuning in code (channels_sim, haptics_sim), Breathing pacer (~6 breaths/min), Miri et al. 2020, Paredes et al. 2018, Slow heartbeat rhythm: heartbeat-like vibration at 80% of the person's heart rate at that moment, never faster, Apollo Neuro: on-demand or scheduled patterned waves by mode (calm, sleep, focus); small double-blind placebo-controlled crossover HRV trials, 27 — Voice and vibration: what each is for, and how to integrate them (+23 more)

### Community 32 - "Ladder code (small steps first)"
Cohesion: 0.12
Nodes (10): Ladder, test_the_ladder_s_unseen_steps_become_doubts_on_one_evening_card(), test_a_step_that_lapses_is_paused_without_dropping_the_rest(), test_each_track_reaches_its_published_effect(), test_never_more_than_three_steps_and_habits_free_a_place(), test_one_problem_starts_on_its_own_track_and_many_start_on_sleep(), test_panic_steps_only_for_panic_and_gates_need_the_partner(), test_the_bracelet_confirms_what_it_can_see_and_the_person_answers_the_rest() (+2 more)

### Community 33 - "First simulation code 2"
Cohesion: 0.10
Nodes (17): test_synthetic_voices_have_the_ravdess_layout(), audio(), embeddings(), aggregate(), fmt(), main(), main(), speed() (+9 more)

### Community 34 - "Voice reader: the two fields the engine reads"
Cohesion: 0.10
Nodes (8): Reading.voice_features (signature point), Reading.voice (probabilities over four states), TorchScript shared head + per-person JSON, test_engine_config_adds_the_signature_at_a_quarter_weight(), test_the_baseline_follows_a_new_recording_place(), test_the_reader_gives_the_engine_exactly_its_two_voice_inputs(), VoiceReader, export_onnx

### Community 35 - "Question budget and when to ask (20-recurring-situations)"
Cohesion: 0.14
Nodes (30): Alarm fatigue (prompts), Adaptive conformal inference on the person's own answers (partial fix), Calibration week (7 days, max 1 question/day), Closed questions beat open questions (0.863 vs 0.794), Problem 1: 90% conformal guarantee can break after personalization, 20 — Recurring situations: one answer, every later reading of the same situation, E22 coverage per user after personalization (with/without adaptive conformal), E23 recovery after a life change (with/without one-tap corrections) (+22 more)

### Community 36 - "Clinically inspired, open to everyone"
Cohesion: 0.09
Nodes (25): HRV biofeedback (Goessl et al., 2017), PHQ-9 / GAD-7 instruments, 37. Clinically inspired, open to all, Behavioural activation, Cut-offs as gates (rejected), docs/33, docs/34, docs/36 (+17 more)

### Community 37 - "Care planner code and tests"
Cohesion: 0.11
Nodes (21): The first step can come from the reading: irregular wake-ups suggest the fixed wake-up time as a Layer-1 tip, never added without a yes, soulcal — the SOUL-Calibrate engine (README), SOUL-Calibrate engine (soulcal), Voice-and-body signatures (enroll/anchor/tag), above_cutoff(), CarePlan, Intake, layer1_offers() (+13 more)

### Community 38 - "Pulse rhythm code 2"
Cohesion: 0.14
Nodes (18): Voice, words, face and body (synthetic people), D. Stronger speech front ends: generic 0.62/0.74/0.82/0.91 vs with personal calibration 0.77/0.85/0.90/0.96 (gain +0.16/+0.11/+0.08/+0.05) as clarity is multiplied x1.5/x2/x3, personal habits unchanged, Channels setup: engine demo people, 5 seeds x 20 people, up to 1 question a day, 6 weeks, scored on weeks 5-6 before learning, A. One set of sources at a time: body 0.52, voice 0.60, words 0.66, voice+words 0.69, voice+words+body 0.81, all four 0.82, C. The body triggers, the voice decides: voice check-in 0.64 vs 0.62 on body-only moments, tense moments reached 46% vs 28%, 1.9 invitations a week, Demo setup: 20 synthetic people, 6 weeks, 3 evening readings/day, channels missing at realistic rates, max one question/day, app_use_check(), frontend_check() (+10 more)

### Community 39 - "Experiment plan, risks and checks"
Cohesion: 0.23
Nodes (26): 16 — Experiment plan: where it works and where it does not, E11 Leading questions, E12 Selection bias, E15 Micro-randomised question trial, E16 Micro-randomised haptic pulse, E18 Martingale drift trigger, E32 When to pulse, E33 Voice check-in: at body-only moments with an aroused body, an invited 5-second voice note raises the tense moments the pulse can reach without feeling intrusive (+18 more)

### Community 40 - "Care simulation (code)"
Cohesion: 0.17
Nodes (17): simulate(), ablation(), Assumptions, calibrate_floor(), calibration_check(), _capacity(), _gain(), _population() (+9 more)

### Community 41 - "Symbolic lenses and the reflection guardrails"
Cohesion: 0.11
Nodes (25): Cards and stars as people read them, joined to the engine (original contribution 20): Waite-Smith tarot and astrology elements and moon sign; card chosen by the reading, sign beside the data element; one loop: what it rests on, answers weighed per lens, the person sets the direction, Lenses, goals and sharing (original contribution 19): one reading in four lenses (science, feeling, cards, zodiac); goal calibrates what is switched on, sharing alone sets the questions; direction question and reappraisal of high-energy tension before a challenge; weekly overview as score and memory, Labels weighted by answer reliability, Separation of layers battery (astrology vs measured), One loop in code: engine reading said in the lens, why it rests on, answers weighed per lens, "not me" (lens_session.LensSession; SoulEngine.answer(..., weight); understanding_sim.lens_pull_check), Cards and stars in code: Waite-Smith tarot (card per confirmed feeling, reversals only where they fit, three-card weekly spread), elements, modalities, moon sign; the sign beside the data element (traditions.card_for, week_spread, chart, data_element, mirror, population_elements), Answer weighting by per-lens reliability, Answers weighed per lens: asked in the lens, mapped back, composed into a state and taught to the engine (SoulEngine.answer(..., weight)), weighted by how far this person's answers can be trusted in this lens (+17 more)

### Community 42 - "Voice-and-body signatures (anchors)"
Cohesion: 0.15
Nodes (17): Voice-and-body signatures (original contribution 17): one fixed sentence for enrollment, daily anchor and tagged readings; wired into the engine as its voice channel (softened, replacing the generic voice reading, body not counted twice) and into the real-voice check, The signature as the voice channel in code: softened, replacing the generic voice reading, body not counted twice; answered voice notes become tagged readings (SoulEngine.enroll/anchor/tag, Reading.voice_features, EngineConfig.signature*, signature_difference()), The 5-second evening anchor is the cheapest, most valuable feedback (3 evenings a week costs 7-12 points), Answered voice notes teach the signature: a voice note the person answers is also stored as a tagged reading (free speech, noisier, no extra effort), Blood pressure: one more body feature if the bracelet measures it; not assumed here, Daily anchor: 5 seconds each evening, sentence read once whatever the mood; removes today's microphone, room and day, 29 — Your voice, your body, your signature: one fixed sentence, three uses, Engine API for signatures: engine.enroll, engine.anchor, engine.tag, Reading(voice_features=...), engine.signature_difference (+9 more)

### Community 43 - "Question budget experiments"
Cohesion: 0.10
Nodes (28): E24 Personalization speed, E25 Burden by preset, E26 Free notes, Personalization speed presets, chosen question hours, free notes (PRESETS, EngineConfig.question_hours, SoulEngine.note), Ambiguous moments beat random moments at every budget (0.92 vs ~0.80 plateau), 23 — How many questions: budget, timing and personalization speed, Harder engine demo check (week 6: 0.63 none, 0.77 1/day, 0.81 2-3/day), Experiments E24-E26 (presets on real users, answer rate/drop-out, notes vs questions) (+20 more)

### Community 44 - "Small steps: experiments and Calm now"
Cohesion: 0.10
Nodes (21): van Straten et al. 2015 (stepped care), Ablation: without habits lowering effort — one-year gain 1.04 -> 0.88, engagement 41% -> 22%, Design: every programme at once — 3+: 0.36->0.44 SD, 26%->17% engaged (worst), Design: one programme at a time — 3+: 0.47/0.61/0.72/0.96 SD, 79%->44% engaged, Design: small steps first (ladder) — 1 problem 0.37/0.51/0.60/0.72; 3+: 0.47/0.63/0.77/1.04 SD, 94%->41% engaged, Habit graduation: habitual steps stop being prompted, freeing a place and lowering effort, Idea that did not help: deepen first (main track to full programme first) — 1.00 at one year, 81% engaged at 90 days, Idea that did not help: escalating at the week-6 review to the main problem's next rung — 1.00 at one year (+13 more)

### Community 45 - "Authorship and contributions"
Cohesion: 0.11
Nodes (11): Emanuele De Bernardis, MIT License, Nightlet SOUL layer, What 'precise' means, and eight states (original contribution 12), Question budget and personalization speed (original contribution 11): light / standard / fast, chosen hours, free notes, Simulation of the loop with synthetic users, Contribution 23: Small steps first — eight tracks in three rungs, keystone first step, load ceiling from sports science, pauses without blame, rule for enough, one-year simulation, FDA De Novo DEN200033 NightWare (+3 more)

### Community 46 - "Body simulation code"
Cohesion: 0.15
Nodes (19): Body simulation: 160 synthetic people, 28 days, half-hour windows, 3 picture answers a day, Result: mirror raises right answers 0.44 to 0.50 for those who find it hard to say, Sensitivity (18 settings): four states 0.54-0.65, no skin conductance 1-3 points lower, _answer(), _answer_slots(), answers_check(), _auc(), _copy() (+11 more)

### Community 47 - "Question budget and when to ask"
Cohesion: 0.16
Nodes (26): Ambiguous-moment timing helps when situations recur, Too many questions, Per-state (class-conditional) conformal calibration, Before the interview: synthetic simulation of E1/E2/E3/E4/E9/E19/E20-like experiments, E20 Recurring situations, E3 Simulated active questions, B. Ambiguous vs random question moments (no clear difference), Choosing when to ask helps when situations recur (tie with drifting mood, ambiguous wins with recurring situations) (+18 more)

### Community 48 - "Asking code: doubts, chooser, adaptive check"
Cohesion: 0.12
Nodes (10): The ladder's unseen steps become doubts and go on one evening card (ladder_doubts, evening_card), Ask, choose(), Doubt, entropy(), evening_card(), field_cell(), ladder_doubts() (+2 more)

### Community 49 - "Tarot cards per feeling"
Cohesion: 0.09
Nodes (23): A reflective question on every card, the way some therapists use a daily card as a prompt, Five of Cups (sad; also the low state): "what is still standing behind you?", Five of Pentacles (lonely), Five of Wands (frustrated), Four of Cups (flat), Four of Swords (tired), Knight of Swords (restless), Nine of Cups (content) (+15 more)

### Community 50 - "One loop: companion and checks at the door 2"
Cohesion: 0.13
Nodes (12): basic_emotions_to_states(), _clean_probs(), _finite(), _num(), _num_or_nan(), _probs(), _raw_probs(), read_csv() (+4 more)

### Community 51 - "One tap, many answers: doubts, asks, experiments"
Cohesion: 0.17
Nodes (18): 36. One tap, many answers, Asks: ways of asking with a cost in seconds, informing one or more doubts with reliability, The body reads how much (activation); voice and words read which way (pleasant or not): fuse the body axes with the other channels, Default bias of a pre-filled form, "Did it help?" for Calm now and the pulse: one more line on the evening card on days a pulse was used, Doubts: open questions with probability over answers, weighted by importance to care, E63: Mood field vs words, E64: Evening card default bias (micro-randomised) (+10 more)

### Community 52 - "Analogous systems: sources"
Cohesion: 0.13
Nodes (20): 01 Architecture of SOUL-Calibrate, Signal quality check (HNR, voice detected), Federated learning with differential privacy (Gboard), GDPR (voice as personal data), User error in labels, CGM: from user calibration to factory calibration, Dexcom G6 (first factory-calibrated real-time CGM), Audio quality check gates questions (+12 more)

### Community 53 - "Pulse rhythm code 2 2"
Cohesion: 0.16
Nodes (11): Archetypes from a consenting cohort, new people matched after a few days (archetypes.fit, ArchetypeModel.start_engine; future phase, prototype), First synthetic archetype check: 24 consenting synthetic people of three types (serious face, flat voice, masks with words), 6 weeks, 10 seeds; generic vs pooled vs archetype start, Archetype demo setup: 24 synthetic people (3 types x 8), 4-day label-free signature, 3 archetypes, pooled-head control, up to 1 question a day, 10 seeds, Archetype, ArchetypeModel, fit(), _js(), _kmeans() (+3 more)

### Community 54 - "Pulse rhythm code"
Cohesion: 0.12
Nodes (9): Pulse tuned to the person in code: heartbeat at 80% of the live heart rate (never above 90%), breathing at the learned resonance rate (SupportConfig.heartbeat_ratio, learn_resonance), Body-only moment, body aroused, tension possible: invite a 5-second voice note, at most once a day (SupportPolicy.decide -> invite), Pulse effect: heart-rate and HRV recovery with a pulse minus the person's recovery without one; optional one-tap 'did it help?', Pattern learned per person after 6 weeks: right one for 72% of people (50% by chance), effect error 0.51, SupportConfig, test_body_only_moment_invites_a_voice_note_once_a_day(), test_breathing_rate_learns_the_person_resonance(), test_calm_now_button() (+1 more)

### Community 55 - "Cohort pilot and archetype path (25-coarse-to-fine-and-archetypes)"
Cohesion: 0.16
Nodes (21): E29 Level of detail per reading, E30 Archetypes, Archetypes add nothing over the pooled head (personal baseline already removes constant biases; fits-no-archetype check matched 88% of the unseen type), Switching questions to coarse slows learning (fine 0.91 vs 0.95 at day 28; drop on switch day), Coarse-to-fine comparison: eight from day one 0.55/0.75 vs per-reading 0.75/0.85 shown at day 3/7; fine 0.95 at day 28, 25 — Coarse to fine, and toward a system that reads people on its own, Fine precision (model's best guess among eight states), Level of detail chosen per reading (show main or fine state by certainty; fine questions from day one) (+13 more)

### Community 56 - "App, bridge to people, suggestions"
Cohesion: 0.11
Nodes (19): Synthetic pulse check (python -m soulcal support), 31 · Lenses, goals and sharing, Astrology elements, modalities and big three, Brooks 2014 (I am excited), canonical() answer mapping, Carlson 1985, Emodiversity, Experiments E44-E48 (+11 more)

### Community 57 - "Body code: axes, state map, cortisol anchor (body_states)"
Cohesion: 0.13
Nodes (8): Result: activation read 0.81, pleasantness 0.72, four states 0.62 at day 28 (baseline 0.46, population map 0.56), axes(), BodyLoad, Norms, picture_answer(), what_the_body_says(), Window, test_load_builds_slowly_and_the_night_counts()

### Community 58 - "Open paths code (paths, choose_paths)"
Cohesion: 0.11
Nodes (14): after_review(), everyday_form(), open_plan(), OpenPlan, summarise(), test_wrong_choices_fail_with_a_clear_message_even_with_python_O(), test_anyone_can_choose_a_path_without_a_questionnaire(), test_high_reflection_signposts_without_stopping_the_path() (+6 more)

### Community 59 - "Pulse rhythm code 2"
Cohesion: 0.15
Nodes (15): When and how the bracelet pulses in code (support.SupportPolicy): pulse when sure, offer when unsure, gates, rhythm learned per person with held-out moments, 26 — When and how the bracelet should pulse, Azevedo et al. 2017 (Scientific Reports), Calm now button, E32 pulse experiment, Slow heartbeat rhythm (80% of heart rate), Rhythm chosen per person by Thompson sampling on the measured effect (SupportPolicy), Per-person rhythm choice by Thompson sampling (+7 more)

### Community 60 - "Experiment plan, risks and checks 2"
Cohesion: 0.14
Nodes (20): Checks: gain of voice over words (B4 vs B1), conflict accuracy, per-source ablation, Person leakage in evaluation, Claims ledger (days 1-30), CREMA-D, E1 Person normalisation, E13 Physiological confounders, E14 Person leakage, E2 Answers to accuracy curve (+12 more)

### Community 61 - "Lenses: astrology and personality evidence (31-lenses-goals-and-sharing)"
Cohesion: 0.12
Nodes (18): Big Five, Cards (tarot) lens, Theory of constructed emotion (Barrett), Feeling lens, Confirmed feeling to tarot card mapping, Four lenses, one reading: science, feeling, cards, zodiac, Lens (way a reading is said), Cards lens: Waite-Smith tarot card drawn from the signals, not by chance ('Your card: Nine of Wands (fire): guard up... What are you protecting right now?'); questions light or shadow in the card, figure moving or still, energy flowing or blocked (+10 more)

### Community 62 - "Lenses code: presentation and traditions 3"
Cohesion: 0.15
Nodes (14): Signature accuracy week 3 / week 6: light 0.72/0.74, standard 0.75/0.82, fast 0.82/0.86, Ladder of results on free voice notes (synthetic, 5 seeds x 40 people, 4 states): generic 0.44 -> baseline 0.68 -> daily anchor 0.74 -> 1/2/4 tagged readings 0.80/0.82/0.83, Voluntary modes: light ~1 min, standard ~1.5 min, fast ~2.5 min a week, Personal voice-and-body signatures from a fixed sentence (synthetic people), The signature inside the engine (4 seeds x 25 people): public approach 0.41/52%, engine without signature 0.57/61%, + enrollment and anchor 0.67/74%, + 3 tagged 0.75/81%, default 0.81/88%; added instead of replacing 0.65/70%; not softened 0.71/75%, Voluntary modes by week (2-6): light 0.73->0.74, standard 0.74->0.82, fast 0.78->0.86; anchor 3 a week 0.65->0.70; time a week light 0.9, standard 1.4, fast 2.5 min, Anchors results: generic 0.44, baseline 0.68, anchor 0.74, tagged 1/2/4 0.80/0.82/0.83; voice only 0.69, body only 0.65, Anchors demo setup: 5 seeds x 40 people, 6 prosodic + 3 body features, enrollment 7 days x 3 neutral readings, tagged readings days 8-21, scored days 22-42 (+6 more)

### Community 63 - "Asking simulation code"
Cohesion: 0.16
Nodes (15): Asking simulation: 2,000 synthetic people, 28 days, three ways of asking, Way 3: one tap, many answers (59 s/week, 14.5 labels, 3.3 check items, 0.68 things known per second), Way 2: pictures for the moment (174 s/week), Sensitivity (27 settings): 3.0-3.9x less time; check never worse; unseen step 0.85 when only 60% fix wrong lines, Way 1: separate questions (191 s/week, 6.6 labels, 9 check items), information_per_second(), People, _person() (+7 more)

### Community 64 - "Body code: axes, state map, cortisol anchor"
Cohesion: 0.13
Nodes (4): StateMap, test_the_chooser_prefers_the_ask_that_settles_most_per_second(), test_the_mirror_waits_for_enough_answers_of_the_persons_own(), test_the_personal_map_moves_toward_the_persons_answers_and_ignores_hinted_ones()

### Community 65 - "Voice-and-body signatures (anchors) (anchors)"
Cohesion: 0.20
Nodes (4): Voice-and-body signatures in code (anchors.SignatureModel, .difference()): enrollment, daily anchor, tagged readings; what changes in the person, SignatureModel, build(), test_signature_from_tagged_readings_reads_the_person_and_shows_the_difference()

### Community 66 - "First simulation code 2"
Cohesion: 0.19
Nodes (6): centered_matrix(), PersonalHead, rolling_transform(), RollingBaseline, test_fixed_baseline_does_not_move(), test_personal_head_falls_back_to_population_without_answers()

### Community 67 - "Clinical practice 2"
Cohesion: 0.20
Nodes (13): 12 — What clinical practice already knows, HeartSteps trial, Read through the knowledge graph (round 14): care work forms six areas linked to 26 existing areas, Review every two weeks; no reliable change by week 6 -> a person reviews, Bos et al. (2022) early warning signals in bipolar disorder, Chromik et al. (2022) alarm fatigue in intensive care, Goessl, Curtiss, Hofmann (2017) HRV biofeedback meta-analysis, Klasnja et al. (2019) HeartSteps micro-randomized trial (+5 more)

### Community 68 - "Ladder simulation code"
Cohesion: 0.18
Nodes (10): Engagement, first_steps(), _gains(), _merge(), _programme(), _run(), _saturate(), sensitivity() (+2 more)

### Community 69 - "Cohort pilot and archetype path"
Cohesion: 0.18
Nodes (9): Coarse to fine, cohort learning and archetype prototype (original contribution 13), Level of detail per reading in code (detail.level_of_detail): main state until the fine one is sure, for any model with finer labels, calibrate_tau(), coarse_proba(), Detail, is_right(), level_of_detail(), _set() (+1 more)

### Community 70 - "Question budget experiments (24-what-precise-means)"
Cohesion: 0.24
Nodes (14): What 'precise' means: agreement with the state the person would choose, per reading and per person (not intensity, mixed states or causes yet), E27 Four vs eight states, E28 Answers needed by granularity, 24 — What "precise" means, and what happens with eight states, Eight states on the valence x arousal circumplex (intermediate states; chance 0.125), Experiments E27-E28 (four vs eight agreement and within-one; answers needed per user), Old question rule (ask only when 2-3 plausible) almost never fires with eight states (1.2 questions, 0.324), Eight states need ~50% more answers and ~twice the time (0.90 in 12 days instead of 8 at 2/day) (+6 more)

### Community 71 - "The voice channel in PyTorch (docs/39) 2"
Cohesion: 0.14
Nodes (13): Doc 29: Voice signatures, 40 MFCC features (E31 mfcc encoder), Synthetic voice generator (realvoice/voicehead/data.py), E69 synthetic results (768-d embeddings, 24 speakers), Personal adapters kept by k-fold guard (rich), E69 synthetic audio results (40 MFCCs, 12 speakers), Personal adapters kept by k-fold guard (audio), Inside the engine results (audio) (+5 more)

### Community 72 - "Astrology reflection code"
Cohesion: 0.30
Nodes (8): moon_age_days(), moon_longitude(), moon_phase(), moon_sign(), reflection_factors(), sun_sign(), _utc(), test_astro_reference_dates()

### Community 73 - "Analogous systems: sources 2"
Cohesion: 0.18
Nodes (10): Kintsugi case, The medical line: name states, never conditions, One line on screen with the pulse; calm voice off by default (people are often not alone), Amazon Halo Tone: always-on band microphones analysing tone of voice; criticised for privacy, microphones removed, line discontinued 2023 (always-on listening costs trust), How others use voice (Nightlet episodic voice, Amazon Halo Tone, Kintsugi), Kintsugi: short prompted free-form voice answer (~25 s) screened for depression in 14,898 adults, sensitivity 71% (a short prompted sample carries signal), Voice is an input: the person talks to the app; the bracelet does not speak (haptic core and sensor); the calm voice is an optional line of audio from the phone, off by default, Amazon Halo Tone: always-on voice tone analysis, microphones removed, line discontinued 2023 (MacRumors, Mozilla Privacy Not Included) (+2 more)

### Community 74 - "Two layers of care: evidence and results 2"
Cohesion: 0.24
Nodes (13): E49 Flagging real problems, E50 Burden of programmes at once (randomised one vs two at a time), E51 Sleep first or mood first, E52 The reading's suggestions: confirmed by checks and accepted, E53 Layer 1 below the threshold (6 months): light help lowers moves into Layer 2, E54 Layer 2 benchmark, 33. Two layers of care, Buntrock et al. 2024 (Lancet Psychiatry) (+5 more)

### Community 75 - "Biofeedback and vibration evidence (haptics_sim)"
Cohesion: 0.27
Nodes (11): soulcal haptics command (tuning the pulse), Haptics synthetic check (assumed effects): heartbeat at 80% of live HR 0.72 vs fixed 60/min 0.53 vs 80% of resting HR 0.35; learned resonance breathing 0.81 in last 8 moments vs fixed 6/min 0.71, Tuning the pulse to each person (synthetic; the effects are assumptions from the literature), Rhythm results: fixed 60/min 0.53 (3.3% faster than the heart), 80% of resting HR 0.35, 80% of live HR 0.72, fixed 6/min breathing 0.71, learned resonance 0.73 (0.81 last 8), rhythm and rate learned 0.73 (0.81), Haptics setup: 5 seeds x 200 people, 24 tense moments each; effect = calming effect of one pulse (1.0 = full), _add(), breathing_effect(), haptics_check() (+3 more)

### Community 76 - "Ladder rules and drop-out model"
Cohesion: 0.18
Nodes (6): The bracelet confirms the steps it can see (wake-up time, walks, breathing): 23% of step-weeks, so the weekly question covers only the rest, The connect track is the bridge to people of docs/30: one prompt, one measure (contact within 48 hours, E40), Read through the knowledge graph (round 15): the ladder links mostly to care; three findings, days_seen(), questions_this_week(), Step

### Community 77 - "Lenses code: presentation and traditions 2"
Cohesion: 0.21
Nodes (11): When to pulse: pulse on a sure 'tense', offer when 'tense' is among the options, nothing for calm, energized, low or quiet, 20% of eligible moments held out at random: a micro-randomised trial inside the product, When-to-pulse synthetic check: body alone helps 3% of tense moments (51% of pulses at excitement), generic reading 16%, calibrated decision 56-57% at 86-88% precision; learned rhythm 0.41 vs 0.36, Interoception: the calming effect of an artificial heartbeat depends on how well people perceive their own body, so it is measured per person, Two kinds of trigger: on demand (user decides) and automatic against a personal threshold; SOUL-Calibrate uses the reading, not the body alone, as automatic trigger and keeps the user-started calm minute, Keio University (2021) Smartwatch artificial heartbeat reduces anxiety; effect depends on interoceptive ability, When to pulse (synthetic people; the effect of a pulse is an assumption), Policy comparison: body alone 3% tense helped, generic 16%, calibrated fixed 56%, learned 57% (extra recovery 0.41); turned off 0% / 0% / 2% / 6% (+3 more)

### Community 78 - "Two layers of care: evidence and results 2 2"
Cohesion: 0.20
Nodes (11): Henry et al. digital CBT-I, Body track (panic only): name the wave (7) -> stay two minutes longer (25) -> interoceptive exposure, clinical check (50), CBT for insomnia, Interoceptive exposure, Path: Ride the waves, Path: Sleep more deeply, Sleep restriction (full form), Stimulus control (+3 more)

### Community 80 - "First simulation code 2 2"
Cohesion: 0.24
Nodes (7): calibrate(), coverage(), decide(), prediction_sets(), _quantile(), test_decision_rule(), test_prediction_sets_are_never_empty()

### Community 81 - "Cohort pilot and archetype path (19-private-cohort-pilot) 2"
Cohesion: 0.31
Nodes (8): E19 Cohort transfer, Comparison: today -> personal baseline -> cohort answers -> full loop, Control arm: current SOUL readings computed in parallel, never shown, 19 — Private cohort pilot: from today's approach to SOUL-Calibrate, Held-out users never asked (transfer measurement), Limits: synthetic people, signal-only situation recognition, assumed answer error rates, Private cohort pilot, Private cohort transfer

### Community 82 - "Small steps: tracks, rungs and evidence 2"
Cohesion: 0.35
Nodes (9): E55 How much do small steps carry? Rungs 1-2 only vs full programme, 8 weeks; supported if >= half the gain, refuted if well under a third, E56 Ladder vs programmes (2+ problems, randomised): engagement at 90 days >= 15 points higher, 120-day gain not lower, E57 The keystone: fixed wake-up time first improves PHQ-9 and GAD-7, not only ISI, 34. Small steps first, Experiments E55-E58 (what only people can tell us), Rung effect shares 25/35/40% of the programme effect over 2, 3 and 6 weeks of practice, Sensitivity run: 18 settings of rung shares (25/35/40, 15/25/60, 10/20/70) x drop-out (0.03/0.044/0.06) x loss after stopping (25%/60%), Sensitivity results: one problem ladder best 12/18 at 90 d, 18/18 at 120 d and 1 y; 3+ two programmes best 16/18 at 90 d, 12/18 at 120 d; 1 y one-at-a-time 12, ladder 6 (+1 more)

### Community 84 - "Lenses: astrology and personality evidence"
Cohesion: 0.24
Nodes (7): Bridge to people: when distress lasts (10 days in a row of mostly negative readings) the prompt points to a person, never to more time in the app, understanding.NeedGate: watches share of negative readings and swaps of confidently separated negative states; decides only the bridge to a person, The step towards a person is precise: 12-16% of people who need it, about 0.1% of people doing well, The bridge to people when hard days last is always on, whatever the goal or sharing, Bridge to people when hard days last, When hard days last screen, technique: human support

### Community 86 - "Voice-and-body signatures (anchors) 2"
Cohesion: 0.38
Nodes (3): Voice enrollment: three fixed sentences a day; later the same sentence read in a clear state becomes the person's signature, Lexical leakage, Enrollment moment: first week, ~15 s a day, sentence read three times in a normal tone; learns the usual voice and body

### Community 87 - "Question budget and when to ask (10-risks)"
Cohesion: 0.48
Nodes (7): Broken guarantee (personal memory changes probabilities), Life change (situation memory), E22 Coverage after personalization, E23 Life change, H. New problems: coverage 0.855 random / 0.881 adaptive conformal / 0.930 ambiguous; one-tap corrections recover life change 0.649 -> 0.711, Personal memory (Gaussian kernel over stored answers), Gibbs & Candès (2021) Adaptive Conformal Inference Under Distribution Shift (NeurIPS)

### Community 88 - "Care planner code and tests 2"
Cohesion: 0.33
Nodes (4): clusters_of(), overlap(), _planner_order(), _vec()

### Community 89 - "Lenses code: presentation and traditions 3 2"
Cohesion: 0.40
Nodes (5): soulcal command line: pytest (31 tests), bench, demo, run (--birth-date), archetypes, support, channels, haptics, anchors, understanding, lenses, soulcal — the SOUL-Calibrate engine (engine README), Input format: soulcal/schema.py (CSV columns or Reading objects), soulcal understanding command: the understanding layer, people from open ESM data, Astrology reflection layer

### Community 90 - "Two layers of care: evidence and results 3"
Cohesion: 0.33
Nodes (6): Linardon et al. 2024 (World Psychiatry), Linardon et al. (2024) apps meta-analysis of 176 RCTs, Figure 14: Two layers of care, Figure 15: Small steps first, Small steps first (README summary): marathon-like Layer 2, keystone wake-up time, one-year simulation, Two layers of care

### Community 91 - "The boundary: no diagnosis, no gate, the rules"
Cohesion: 0.33
Nodes (5): MDR rule 11 (medical device risk), AI Act Article 50, MDCG 2019-11, EU MDR Rule 11, EU AI Act (emotion recognition high-risk)

### Community 92 - "Care planner code and tests 3"
Cohesion: 0.33
Nodes (3): programme_reach(), _reach(), technique_reach()

### Community 94 - "When the bracelet pulses: evidence"
Cohesion: 0.50
Nodes (4): Miri et al. (2020) PIV: placement, pattern and personalization of an inconspicuous vibrotactile breathing pacer (ACM TOCHI), Paredes et al. (2018) Just Breathe: In-car interventions for guided slow breathing (IMWUT), Section: When to pulse (26-when-to-pulse), Effectiveness and user preferences of two tactile breathing devices in reducing stress (2025, Int. J. Clinical and Health Psychology)

### Community 96 - "Question budget and when to ask (20-recurring-situations) 2"
Cohesion: 1.00
Nodes (3): G. Public data only (Nightlet's constraint): gain +0.36, +0.38, +0.40 as public data differ more from users, Nightlet data constraint (shared model on public data only), Public data shift table (gain +0.359 to +0.395)

## Ambiguous Edges - Review These
- `export_onnx` → `On-phone voice head (197,639 params, 194 KB int8)`  [AMBIGUOUS]
  realvoice/real_results/E69_emotion2vec_base.md · relation: conceptually_related_to
- `fit_generic` → `PyTorch voice head`  [AMBIGUOUS]
  docs/39-voice-channel-in-pytorch.md · relation: implements

## Knowledge Gaps
- **122 isolated node(s):** `E32 pulse experiment`, `Azevedo et al. 2017 (Scientific Reports)`, `Share of readings where Nightlet speaks (SOUL-Calibrate 0.38->0.42)`, `Question budget: light / standard / fast`, `Words vs face/voice disagreement` (+117 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 528 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **13 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `27 — Voice and vibration: what each is for, and how to integrate them` connect `Biofeedback and vibration evidence` to `Speech front end and real-voice check (e31_real_voice)`, `Clinical practice 2`, `Question budget and when to ask (20-recurring-situations)`, `Pulse rhythm code 2`, `Experiment plan, risks and checks`, `Analogous systems: sources 2`, `Voice-and-body signatures (anchors)`, `Biofeedback and vibration evidence (haptics_sim)`, `README: voice, vibration and the loop`, `Lenses code: presentation and traditions 2`, `Active questions and decision rule`, `Clinical practice`, `Problem and evidence`, `Pulse rhythm code`, `Enrollment details`, `Pulse rhythm code 3`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Reading` (e.g. with `ArchetypeModel` and `fit()`) actually correct?**
  _`Reading` has 16 INFERRED edges - model-reasoned connections that need verification._
- **What connects `E32 pulse experiment`, `Azevedo et al. 2017 (Scientific Reports)`, `Share of readings where Nightlet speaks (SOUL-Calibrate 0.38->0.42)` to the rest of the system?**
  _122 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Training at scale and real-voice runs (docs/40)` be split into smaller, more focused modules?**
  _Cohesion score 0.044866004215597714 - nodes in this community are weakly interconnected._
- **Why does `References` connect `Clinical practice` to `Speech front end and real-voice check (e31_real_voice)`, `Lenses: reappraisal and situation memory`, `Understanding layer concept`, `Two layers of care: evidence and results`, `README: voice, vibration and the loop`, `Active questions and decision rule`, `Problem and evidence`, `Ideas from prior work: deviation and audit`, `Enrollment details`, `Small steps: tracks, rungs and evidence`, `Ideas from prior work: deviation and audit 2`, `Biofeedback and vibration evidence`, `Authorship and contributions`, `Cohort pilot and archetype path (25-coarse-to-fine-and-archetypes)`, `Pulse rhythm code 2`, `Clinical practice 2`, `Analogous systems: sources 2`, `Question budget and when to ask (10-risks)`, `Two layers of care: evidence and results 3`, `When the bracelet pulses: evidence`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `export_onnx` and `On-phone voice head (197,639 params, 194 KB int8)`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._
- **What is the exact relationship between `fit_generic` and `PyTorch voice head`?**
  _Edge tagged AMBIGUOUS (relation: implements) - confidence is low._