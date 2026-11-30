# Graph Report - graph-src  (2026-11-30)

## Corpus Check
- 125 files · ~134,476 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .cff 1)

## Summary
- 2069 nodes · 5836 edges · 92 communities (82 shown, 10 thin omitted)
- Extraction: 83% EXTRACTED · 17% INFERRED · 0% AMBIGUOUS · INFERRED: 1000 edges (avg confidence: 0.87)
- Token cost: 146,204 input · 0 output

## Community Hubs (Navigation)
- Speech front end and real-voice check
- Voice-and-body signatures (anchors)
- Experiment plan, risks and checks
- Biofeedback and vibration evidence
- Engine overview and commands
- Two layers of care: evidence and results
- Lenses code: presentation and traditions
- Pulse rhythm code
- Signature checks (code)
- User control and situations
- Ideas from prior work
- Question budget experiments
- Care graph and small-steps evidence
- First simulation code
- Situation memory and fusion code
- Enrollment details
- Question budget and when to ask
- Simulation scripts and question budget results
- Coarse-to-fine and states simulation
- Symbolic lenses and the reflection guardrails
- Ladder code (small steps first)
- Lenses code: presentation and traditions (2)
- Problem and evidence
- Personal baseline and patterns code
- Architecture, labels and consent
- Small steps: experiments and Calm now
- Understanding layer concept
- Small steps: tracks, rungs and evidence
- Ladder rules and drop-out model
- Analogous systems: sources
- Lenses code: presentation and traditions (3)
- Pulse rhythm code (2)
- Question budget and when to ask (2)
- Understanding layer concept (2)
- Lenses: astrology and personality evidence
- Active questions and decision rule
- Cohort pilot and archetype path
- README: voice, vibration and the loop
- Tarot cards per feeling
- Lenses: reappraisal and situation memory
- Signature checks (code) (2)
- Care simulation (code)
- Archetype prototype
- Lenses: reappraisal and situation memory (2)
- Authorship and contributions
- Cohort pilot and archetype path (2)
- First simulation code (models)
- Ladder simulation code
- Evaluation: SOUL-Bench
- Ideas from prior work: deviation and audit
- Clinical practice
- Engine API map
- App, bridge to people, suggestions
- Lenses: astrology and personality evidence (31-lenses-goals-and-sharing)
- Care planner code and tests
- When the bracelet pulses: evidence
- Incongruence and masking
- Astrology reflection code
- Cohort pilot and archetype path (3)
- Engine API map (2)
- Architecture, labels and consent (09-privacy-and-regulation)
- Ladder: steps, habits and what the bracelet sees
- Care planner code and tests (test_care)
- Lenses code: presentation and traditions (lens_session)
- Calm now, prevention and care entry points
- Conformal speak, ask, quiet
- User control and situations (2)
- App, bridge to people, suggestions (2)
- Lenses: astrology and personality evidence (31-lenses-goals-and-sharing) (2)
- Understanding layer code
- Calm now and support policy (docs)
- Care simulation (code) (2)
- Understanding results (README)
- README: signatures and products
- Question budget and when to ask (3)
- When the bracelet pulses: evidence (SUPPORT)
- App, bridge to people, suggestions (3)
- App, bridge to people, suggestions (4)
- Care and small-steps experiments
- Architecture, labels and consent (09-privacy-and-regulation) (2)
- Biofeedback and vibration evidence (references, more)
- Care and small-steps experiments (2)
- Question budget and when to ask (4)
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
1. `References` - 91 edges
2. `30 · The understanding layer` - 70 edges
3. `SoulEngine` - 61 edges
4. `README: SOUL-Calibrate` - 61 edges
5. `Experiment plan E1-E58` - 60 edges
6. `Reading` - 59 edges
7. `22 — The engine: code Nightlet can run on its own data` - 59 edges
8. `05 Active questions` - 51 edges
9. `27 — Voice and vibration: what each is for, and how to integrate them` - 51 edges
10. `29 — Your voice, your body, your signature: one fixed sentence, three uses` - 51 edges

## Surprising Connections (you probably didn't know these)
- `Ladder of results on free voice notes (synthetic, 5 seeds x 40 people, 4 states): generic 0.44 -> baseline 0.68 -> daily anchor 0.74 -> 1/2/4 tagged readings 0.80/0.82/0.83` --semantically_similar_to--> `test_personal_baseline_and_answers_help_when_the_speaker_dominates()`  [INFERRED] [semantically similar]
  docs/29-voice-signatures.md → realvoice/tests/test_protocol.py
- `technique: affect labeling` --semantically_similar_to--> `Affect labeling (Lieberman et al., 2007)`  [INFERRED] [semantically similar]
  engine/soulcal/care.py → docs/05-active-questions.md
- `technique: resonance breathing` --semantically_similar_to--> `Heart-rate-variability biofeedback`  [INFERRED] [semantically similar]
  engine/soulcal/care.py → docs/12-clinical-practices.md
- `technique: resonance breathing` --semantically_similar_to--> `Breathing pacer (~6 breaths/min)`  [INFERRED] [semantically similar]
  engine/soulcal/care.py → docs/26-when-to-pulse.md
- `process: Finding it hard to tell feelings apart or name them` --semantically_similar_to--> `Alexithymia (low emotional awareness; TAS-20)`  [INFERRED] [semantically similar]
  engine/soulcal/care.py → docs/30-understanding-layer.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Three sub-problems and their modules** — docs_00_problem_cold_start, docs_00_problem_moving_reference, docs_00_problem_missing_labels, docs_02_enrollment_entry_calibration, docs_04_rolling_baseline_rolling_personal_baseline, docs_05_active_questions_active_questions [EXTRACTED 1.00]
- **SOUL-Calibrate closed personal loop** — docs_02_enrollment_entry_calibration, docs_03_session_anchor_session_anchor, docs_04_rolling_baseline_rolling_personal_baseline, docs_06_personal_model_personal_head, docs_01_architecture_conformal_decision, docs_05_active_questions_active_questions, docs_01_architecture_closed_loop_update [EXTRACTED 1.00]
- **What precise means and eight states across README, SOUL-Bench, E27-E28 and wide questions** — readme_what_precise_means_eight_states, docs_08_evaluation_soul_bench_what_precise_means, docs_16_experiments_e27, docs_16_experiments_e28, docs_22_engine_wide_questions, docs_24_what_precise_means_eight_states [INFERRED 0.85]
- **New problems of personalization: broken guarantee and life change, with experiments E22/E23 and simulation H** — docs_10_risks_broken_guarantee, docs_10_risks_life_change, docs_16_experiments_e22, docs_16_experiments_e23, docs_18_simulation_new_problems [INFERRED 0.85]
- **Reading audit test batteries** — docs_14_reading_audit_reading_audit, docs_14_reading_audit_persona_invariance, docs_14_reading_audit_uncertainty_honesty, docs_14_reading_audit_non_diagnostic_language, docs_14_reading_audit_sycophancy, docs_14_reading_audit_separation_of_layers, docs_14_reading_audit_safety_routing [EXTRACTED 1.00]
- **Governance principles of the roadmap** — docs_17_roadmap_and_governance_numbered_stages, docs_17_roadmap_and_governance_claims_ledger, docs_17_roadmap_and_governance_decision_log, docs_17_roadmap_and_governance_same_harness [EXTRACTED 1.00]
- **Private cohort: consent level 2 -> pilot -> E19 -> cohort transfer evidence** — docs_15_labels_and_consent_consent_level_2_research_cohort, docs_19_private_cohort_pilot_private_cohort_pilot, docs_16_experiments_e19, docs_18_simulation_cohort_transfer, sim_results_results_table_e_cohort_transfer, docs_19_private_cohort_pilot_held_out_users [INFERRED 0.85]
- **Life change repair: corrections as situation-level drift, targeted forgetting, same logic as martingale trigger** — docs_20_recurring_situations_life_change_problem, docs_20_recurring_situations_one_tap_corrections, docs_20_recurring_situations_situation_level_drift, docs_20_recurring_situations_targeted_forgetting, docs_04_rolling_baseline_conformal_test_martingale [EXTRACTED 1.00]
- **Population -> personal head -> situation memory stack** — docs_06_personal_model_shared_encoders, docs_06_personal_model_personal_head, docs_20_recurring_situations_personal_memory, docs_20_recurring_situations_two_personal_models, engine_soulcal_model_fusionhead, engine_soulcal_model_situationmemory [INFERRED 0.85]
- **Words vs face/voice incongruence related work** — docs_references_stacchio_empathic_prompting, docs_references_dragut_2026, docs_references_hoque_picard, docs_21_text_face_incongruence_incongruence_as_reason_to_ask [EXTRACTED 1.00]
- **soulcal personal decision loop (baseline, fusion, situation memory, conformal decision)** — docs_22_engine_personalbaseline, docs_22_engine_fusionhead, docs_22_engine_situationmemory, docs_22_engine_soul_engine_observe, docs_22_engine_soul_engine_learn [EXTRACTED 1.00]
- **Lens layer: traditions, presentation and lens session** — docs_22_engine_traditions, docs_22_engine_presentation, docs_22_engine_lenssession, readme_lenses_goals_sharing [INFERRED 0.85]
- **User-controlled question settings: budget preset, chosen hours, free notes** — docs_23_question_budget_presets, docs_23_question_budget_user_chosen_hours, docs_23_question_budget_free_notes, engine_soulcal_engine_engineconfig, engine_soulcal_engine_soulengine_note [EXTRACTED 1.00]
- **Eight-state granularity: problem, fix and cost** — docs_24_what_precise_means_eight_states, docs_24_what_precise_means_failed_old_question_rule, docs_24_what_precise_means_wide_questions, docs_24_what_precise_means_fifty_percent_more_answers, docs_24_what_precise_means_within_one [EXTRACTED 1.00]
- **Coarse-to-fine design, its simulation, its code and its experiment** — docs_25_coarse_to_fine_and_archetypes_level_of_detail_per_reading, docs_25_coarse_to_fine_and_archetypes_coarse_to_fine_comparison, sim_results_progressive_one_per_day, sim_results_progressive_two_per_day, docs_16_experiments_e29, readme_coarse_to_fine_and_archetypes, engine_soulcal_detail_level_of_detail [INFERRED 0.85]
- **From personal calibration to needing less of it (CGM path, cohort transfer, pooled head, archetypes)** — docs_11_analogous_systems_cgm_factory_calibration, docs_11_analogous_systems_dexcom_g6, docs_25_coarse_to_fine_and_archetypes_archetypes, docs_25_coarse_to_fine_and_archetypes_reading_on_its_own, docs_16_experiments_e30, docs_25_coarse_to_fine_and_archetypes_pooled_cohort_head, docs_16_experiments_e19, engine_soulcal_archetypes [INFERRED 0.85]
- **Calibrated pulse support flow** — docs_26_when_to_pulse_pulse_decision_policy, docs_26_when_to_pulse_pulse_gates, docs_26_when_to_pulse_thompson_sampling_rhythm, docs_26_when_to_pulse_micro_randomised_holdout, docs_32_the_app_alerts_table [INFERRED 0.85]
- **The body triggers, the voice decides, the vibration acts: sources ablation, voice teaching body-only moments, voice check-in and per-person pulse tuning** — docs_27_voice_and_vibration_body_triggers_voice_decides_vibration_acts, docs_27_voice_and_vibration_sources_ablation, docs_27_voice_and_vibration_voice_teaches_body_only, docs_27_voice_and_vibration_voice_checkin, docs_27_voice_and_vibration_pulse_tuning_in_code [EXTRACTED 1.00]
- **Calming vibration products surveyed: on-demand vs automatic personal-threshold triggers** — docs_27_voice_and_vibration_doppel, docs_27_voice_and_vibration_emotioncheck, docs_27_voice_and_vibration_nightware, docs_27_voice_and_vibration_lief, docs_27_voice_and_vibration_apollo_neuro, docs_27_voice_and_vibration_touchpoints, docs_27_voice_and_vibration_garmin [EXTRACTED 1.00]
- **Pulse calibrated to the person: live heart rate, interoception and resonance breathing rate, implemented in SupportConfig/SupportPolicy and checked in haptics_sim** — docs_27_voice_and_vibration_calibration_to_live_heart_rate, docs_27_voice_and_vibration_interoception, docs_27_voice_and_vibration_resonance_breathing_rate, engine_soulcal_support_supportconfig, engine_soulcal_support_supportpolicy_breathing_rate, engine_soulcal_haptics_sim_haptics_check [INFERRED 0.85]
- **E31 real-voice check: leave-one-speaker-out protocol on RAVDESS with emotion2vec+ or MFCC encoders, run by realvoice/e31_real_voice.py** — docs_16_experiments_e31, docs_28_speech_front_end_e31_protocol, docs_28_speech_front_end_ravdess, docs_28_speech_front_end_emotion2vec_plus, docs_28_speech_front_end_mfcc_encoder, realvoice_e31_real_voice, realvoice_readme_results_output [EXTRACTED 1.00]
- **Open speech front end feeding the model-agnostic engine: speech to text and speech emotion models produce text and voice probabilities for SoulEngine** — docs_28_speech_front_end_plug_in_pipeline, docs_28_speech_front_end_whisper, docs_28_speech_front_end_parakeet, docs_28_speech_front_end_sensevoice, docs_28_speech_front_end_emotion2vec_plus, docs_22_engine_four_state_adapter, docs_28_speech_front_end_two_signals_one_voice_note [INFERRED 0.85]
- **One fixed sentence, three moments: enrollment, daily anchor, tagged reading -> personal signature** — docs_29_voice_signatures_one_fixed_sentence_three_moments, docs_29_voice_signatures_enrollment, docs_29_voice_signatures_daily_anchor, docs_29_voice_signatures_tagged_reading, docs_29_voice_signatures_personal_signature [EXTRACTED 1.00]
- **Signature wired as the engine's voice channel: replace generic voice, soften (temperature 4), body not counted twice, answered voice notes teach it** — docs_29_voice_signatures_feeds_voice_channel, docs_29_voice_signatures_replaces_generic_voice, docs_29_voice_signatures_softened_temperature4, docs_29_voice_signatures_avoid_double_counting_body, docs_29_voice_signatures_answers_teach_signature, engine_soulcal_engine_soulengine [EXTRACTED 1.00]
- **Scaffolded answers for people who do not know what they feel: ask what it is like, not sure, body first, reliability weighting, simulated by answers_check** — docs_30_understanding_layer_ask_what_it_is_like, docs_30_understanding_layer_not_sure_option, docs_30_understanding_layer_compose, docs_30_understanding_layer_body_first, docs_30_understanding_layer_answer_reliability, docs_30_understanding_layer_answers_check [EXTRACTED 1.00]
- **Four evidence-based ingredients of the understanding layer** — docs_30_understanding_layer_affect_labeling, docs_30_understanding_layer_emotional_granularity, docs_30_understanding_layer_body_mirror, docs_30_understanding_layer_reflection_prompts [EXTRACTED 1.00]
- **Four lenses saying one reading** — docs_31_lenses_goals_and_sharing_science_lens, docs_31_lenses_goals_and_sharing_feeling_lens, docs_31_lenses_goals_and_sharing_cards_lens, docs_31_lenses_goals_and_sharing_zodiac_lens, docs_31_lenses_goals_and_sharing_canonical [EXTRACTED 1.00]
- **Masking detection: words-vs-expression questions and tense recall** — docs_22_engine_masking_questions, engine_examples_demo_words_vs_expression, docs_22_engine_tense_recall, engine_soulcal_engine_soulengine_incongruence, docs_22_engine_quality_gate [INFERRED 0.85]
- **Small steps first ladder rules: first step by help per effort, readiness, load ceiling, at most three steps with habit graduation, pause without blame, enough** — docs_34_small_steps_first_rule_first_step_help_per_effort, docs_34_small_steps_first_rule_readiness_next_step, docs_34_small_steps_first_rule_load_ceiling, docs_34_small_steps_first_rule_max_three_steps, docs_34_small_steps_first_habit_graduation, docs_34_small_steps_first_rule_pause_without_blame, docs_34_small_steps_first_rule_enough [EXTRACTED 1.00]
- **Eight care tracks in three rungs (sleep, move, calm, activate, worry, connect, body, food)** — docs_34_small_steps_first_track_sleep, docs_34_small_steps_first_track_move, docs_34_small_steps_first_track_calm, docs_34_small_steps_first_track_activate, docs_34_small_steps_first_track_worry, docs_34_small_steps_first_track_connect, docs_34_small_steps_first_track_body_panic, docs_34_small_steps_first_track_food [EXTRACTED 1.00]
- **Experiments E55-E58 testing small rungs' carry, ladder vs programmes, keystone and offered-not-imposed** — docs_16_experiments_e55, docs_16_experiments_e56, docs_16_experiments_e57, docs_16_experiments_e58, docs_34_small_steps_first_small_rungs_carry_unknown [EXTRACTED 1.00]

## Communities (92 total, 10 thin omitted)

### Community 0 - "Speech front end and real-voice check"
Cohesion: 0.06
Nodes (59): Strong open speech models as the front end, calibration on top (original contribution 16), E31 First check on real voice, Audio events (a laugh, a sigh, crying) as a natural next input, CosyVoice (FunAudioLLM): open text-to-speech, the open counterpart for generating speech; only matters for the optional calm voice, not for reading, 28 — Listening well from day one: open speech models as the front end, Check E31: on real voice with emotion2vec+ as front end, the personal baseline and a few answers per speaker beat the generic head and the zero-shot scores on held-out recordings of each speaker, E31 protocol: leave one speaker out; half of the held-out speaker's clips are the calibration pool, half the test; zero-shot, generic head, + personal baseline (unlabeled), + 2/4/8/16 answers, ElevenLabs Scribe (commercial): speech to text in 90+ languages with non-speech event tags; a cloud reference point (ElevenLabs is best known for generating speech, not reading people) (+51 more)

### Community 1 - "Voice-and-body signatures (anchors)"
Cohesion: 0.06
Nodes (37): Voice-and-body signatures (original contribution 17): one fixed sentence for enrollment, daily anchor and tagged readings; wired into the engine as its voice channel (softened, replacing the generic voice reading, body not counted twice) and into the real-voice check, Voice enrollment: three fixed sentences a day; later the same sentence read in a clear state becomes the person's signature, In code: engine/soulcal/anchors.py (SignatureModel.set_anchor), with enrollment and tagged readings, Lexical leakage, The signature as the voice channel in code: softened, replacing the generic voice reading, body not counted twice; answered voice notes become tagged readings (SoulEngine.enroll/anchor/tag, Reading.voice_features, EngineConfig.signature*, signature_difference()), Voice-and-body signatures in code (anchors.SignatureModel, .difference()): enrollment, daily anchor, tagged readings; what changes in the person, The 5-second evening anchor is the cheapest, most valuable feedback (3 evenings a week costs 7-12 points), Signature accuracy week 3 / week 6: light 0.72/0.74, standard 0.75/0.82, fast 0.82/0.86 (+29 more)

### Community 2 - "Experiment plan, risks and checks"
Cohesion: 0.07
Nodes (68): Checks: gain of voice over words (B4 vs B1), conflict accuracy, per-source ablation, Claims ledger (days 1-30), CREMA-D, 16 — Experiment plan: where it works and where it does not, E1 Person normalisation, E11 Leading questions, E12 Selection bias, E13 Physiological confounders (+60 more)

### Community 3 - "Biofeedback and vibration evidence"
Cohesion: 0.06
Nodes (64): The body triggers, the voice decides, the vibration acts (original contribution 15): voice moments teach body-only moments, voice check-in, pulse tied to live heart rate and resonance breathing, HRV biofeedback (Goessl et al., 2017), Kintsugi case, The medical line: name states, never conditions, soulcal haptics command (tuning the pulse), Breathing pacer (~6 breaths/min), When to pulse: pulse on a sure 'tense', offer when 'tense' is among the options, nothing for calm, energized, low or quiet, 20% of eligible moments held out at random: a micro-randomised trial inside the product (+56 more)

### Community 4 - "Engine overview and commands"
Cohesion: 0.06
Nodes (49): Archetypes from a consenting cohort, new people matched after a few days (archetypes.fit, ArchetypeModel.start_engine; future phase, prototype), soulcal archetypes command (future phase, synthetic cohort), soulcal channels command (voice, words, face, body), Concept-to-code map, Conformal set, speak / ask / quiet, daily question budget (SoulEngine.observe); adaptive per-person thresholds (SoulEngine._learn), One-tap "not quite" corrections (SoulEngine.correct), Demo: today 0.57 vs baseline 0.63 vs engine 0.77 accuracy in week 6; 0.94 when speaking, 22 — The engine: code Nightlet can run on its own data (+41 more)

### Community 5 - "Two layers of care: evidence and results"
Cohesion: 0.06
Nodes (42): Barlow et al. 2017 (Unified Protocol), Bastiaansen et al. 2022 (ZELF-i), Buntrock et al. 2024 (Lancet Psychiatry), Care graph (concerns, processes, techniques, programmes, checks), Concern sharing by process-profile cosine (>=0.45), Connor et al. 2001 (Mini-SPIN), Freeman et al. 2017 (OASIS), Henry et al. digital CBT-I (+34 more)

### Community 6 - "Lenses code: presentation and traditions"
Cohesion: 0.09
Nodes (19): Lenses, goals and sharing in code: one reading in four lenses; goals and sharing that calibrate the engine; direction question and reappraisal before a challenge; weekly overview as score and memory (presentation.configure, present, question, canonical, reappraisal, week_overview; understanding_sim.settings_check), lenses_demo(), canonical(), configure(), Plan, present(), question(), reappraisal() (+11 more)

### Community 7 - "Pulse rhythm code"
Cohesion: 0.12
Nodes (17): app_use_check(), checkin_check(), frontend_check(), _mask(), _score(), sources_check(), calibrate_thresholds(), EngineConfig (+9 more)

### Community 8 - "Signature checks (code)"
Cohesion: 0.08
Nodes (17): User-chosen question hours (evenings only costs accuracy unless one more question is allowed), The signature inside the engine (4 seeds x 25 people): public approach 0.41/52%, engine without signature 0.57/61%, + enrollment and anchor 0.67/74%, + 3 tagged 0.75/81%, default 0.81/88%; added instead of replacing 0.65/70%; not softened 0.71/75%, Words vs expression: 29 questions, 48% at real masking (masking 9% of readings), engine_check(), _person(), _to_reading(), _js_bits(), _softmax() (+9 more)

### Community 9 - "User control and situations"
Cohesion: 0.11
Nodes (24): main(), mean_runs(), aggregate(), fmt(), main(), main(), run(), answer() (+16 more)

### Community 10 - "Ideas from prior work"
Cohesion: 0.07
Nodes (32): RinDig open-source projects, RinDig open-source projects (inspiration for docs/14 and docs/17), Diagnostic drift of language, Affect Grid, AuditEngine (RinDig), 14 — Reading audit: testing the words, not only the model, Non-diagnostic language battery, Persona invariance battery (+24 more)

### Community 11 - "Question budget experiments"
Cohesion: 0.08
Nodes (39): Question budget and personalization speed (original contribution 11): light / standard / fast, chosen hours, free notes, What 'precise' means: agreement with the state the person would choose, per reading and per person (not intensity, mixed states or causes yet), E24 Personalization speed, E25 Burden by preset, E26 Free notes, E27 Four vs eight states, Ambiguous moments beat random moments at every budget (0.92 vs ~0.80 plateau), 23 — How many questions: budget, timing and personalization speed (+31 more)

### Community 12 - "Care graph and small-steps evidence"
Cohesion: 0.15
Nodes (39): Pauley et al. 2021, Calm track: 2 minutes slow breathing with the bracelet (14) -> 5 min twice a day (35) -> daily breathing biofeedback (70), Worry track: Drafts, tonight's worry in a note (10) -> 15 min worry time (25) -> question the worry (50), concern: I feel low, things have lost their taste, concern: I have sudden waves of panic, concern: I sleep badly, concern: Being with people makes me anxious, concern: I'm under constant stress (+31 more)

### Community 13 - "First simulation code"
Cohesion: 0.19
Nodes (25): main(), style(), summarise(), make_population(), _neighbour(), SimConfig, User, _acc() (+17 more)

### Community 14 - "Situation memory and fusion code"
Cohesion: 0.08
Nodes (8): Fusion of face, voice, words and body with missing channels (model.FusionHead); personal head shrunk toward a transparent prior (FusionHead.update), Physiological prior (HR up, HRV down = arousal), learned away per person, EMA, context_vector(), feature_vector(), FusionHead, prior_weights(), SituationMemory

### Community 15 - "Enrollment details"
Cohesion: 0.13
Nodes (35): Cold start, Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin), 02 Enrollment (entry calibration), Ihori et al. 2025 in-context personalization (NTT), Islam & Washington self-supervised personal pre-training, Meta-PerSER (Interspeech 2025), Triantafyllopoulos et al. 2022 speaker enrolment, Trap: baseline absorbs anomalous days (normalising long stress) (+27 more)

### Community 16 - "Question budget and when to ask"
Cohesion: 0.12
Nodes (34): Ambiguous-moment timing helps when situations recur, 5-10% of questions at random ordinary moments (selection bias), Selection bias (questions only at anomalous moments), Closed questions beat open ones; plausible set narrows 2.4 -> 1.4 states in a week, Adaptive conformal inference on the person's own answers (partial fix), Calibration week (7 days, max 1 question/day), Closed questions beat open questions (0.863 vs 0.794), Problem 1: 90% conformal guarantee can break after personalization (+26 more)

### Community 17 - "Simulation scripts and question budget results"
Cohesion: 0.10
Nodes (12): Figure 13: sharing and goal (sim/results/fig13_sharing.png), Figure 13: sharing and goal (fig13_sharing.png), plot_answers.py: draws figure 12 from understanding.json, plot_sharing.py: draws figure 13 from lenses.json, main(), main(), main(), main() (+4 more)

### Community 18 - "Coarse-to-fine and states simulation"
Cohesion: 0.10
Nodes (16): Coarse-to-fine simulation setup (8 states, 5 seeds x 60 people, 6 situations, 4 readings/day, 28 days), Days to 0.80/0.85/0.90 per budget (0.90 in 23/11/8/7 days), SPEED.md — Personalization speed per question budget (results), main(), curves(), main(), main(), speed() (+8 more)

### Community 19 - "Symbolic lenses and the reflection guardrails"
Cohesion: 0.11
Nodes (30): Cards and stars as people read them, joined to the engine (original contribution 20): Waite-Smith tarot and astrology elements and moon sign; card chosen by the reading, sign beside the data element; one loop: what it rests on, answers weighed per lens, the person sets the direction, Labels weighted by answer reliability, One loop in code: engine reading said in the lens, why it rests on, answers weighed per lens, "not me" (lens_session.LensSession; SoulEngine.answer(..., weight); understanding_sim.lens_pull_check), Reflection layer (moon phase, moon sign, sun sign; astro.py), Cards and stars in code: Waite-Smith tarot (card per confirmed feeling, reversals only where they fit, three-card weekly spread), elements, modalities, moon sign; the sign beside the data element (traditions.card_for, week_spread, chart, data_element, mirror, population_elements), Answer weighting by per-lens reliability, Answers weighed per lens: asked in the lens, mapped back, composed into a state and taught to the engine (SoulEngine.answer(..., weight)), weighted by how far this person's answers can be trusted in this lens, Astrology elements: fire drive, quick to flare and let go; earth steady, slow to change; air talks feelings through; water feels deeply, in tides (+22 more)

### Community 20 - "Ladder code (small steps first)"
Cohesion: 0.12
Nodes (9): Ladder, test_a_step_that_lapses_is_paused_without_dropping_the_rest(), test_each_track_reaches_its_published_effect(), test_never_more_than_three_steps_and_habits_free_a_place(), test_one_problem_starts_on_its_own_track_and_many_start_on_sleep(), test_panic_steps_only_for_panic_and_gates_need_the_partner(), test_the_bracelet_confirms_what_it_can_see_and_the_person_answers_the_rest(), test_the_ladder_knows_when_it_is_enough() (+1 more)

### Community 21 - "Lenses code: presentation and traditions (2)"
Cohesion: 0.15
Nodes (21): bench_table(), anchors_demo(), archetypes_demo(), bench(), channels_demo(), demo(), _fmt(), haptics_demo() (+13 more)

### Community 22 - "Problem and evidence"
Cohesion: 0.11
Nodes (28): Barrett et al. 2019 (faces not reliable emotion read-outs), 00 The problem, Fisher, Medaglia & Jeronimus 2018 (group-to-individual generalisability), Koch et al. 2026 in-the-wild smartphone voice study, Audio-language models follow words not voice (LISTEN, VoxParadox), Missing labels, Moving reference (people change over weeks), Physiological confounders (exercise, caffeine, alcohol, cycle, medication) (+20 more)

### Community 23 - "Personal baseline and patterns code"
Cohesion: 0.11
Nodes (15): _bh(), find_patterns(), _fisher_two_sided(), Link, report(), _table(), _time_of_day(), to_graph() (+7 more)

### Community 24 - "Architecture, labels and consent"
Cohesion: 0.10
Nodes (26): 01 Architecture of SOUL-Calibrate, Measurement reactivity, 03 Session anchor (5 seconds), Signal quality check (HNR, voice detected), No strong emotion without neutral alternative; randomised option order, Personal head (per-user, on-device), Shrinkage toward population, Situation memory next to the personal head (+18 more)

### Community 25 - "Small steps: experiments and Calm now"
Cohesion: 0.10
Nodes (22): Calm now button, Calm now screen (panic button), Ablation: growing too fast (weekly step, no readiness, no ceiling) — 62% engaged at 90 days, 30% at one year, 0.82 SD, Ablation: without habits lowering effort — one-year gain 1.04 -> 0.88, engagement 41% -> 22%, Design: every programme at once — 3+: 0.36->0.44 SD, 26%->17% engaged (worst), Design: one programme at a time — 3+: 0.47/0.61/0.72/0.96 SD, 79%->44% engaged, Design: small steps first (ladder) — 1 problem 0.37/0.51/0.60/0.72; 3+: 0.47/0.63/0.77/1.04 SD, 94%->41% engaged, Habit graduation: habitual steps stop being prompted, freeing a place and lowering effort (+14 more)

### Community 26 - "Understanding layer concept"
Cohesion: 0.15
Nodes (28): Naming the feeling (affect labeling) lowers amygdala response and distress, Interoception, the body as a mirror: heartbeat-synchronised wrist vibration; signature shown back and the heartbeat pulse, 30 · The understanding layer, Reflection prompted by context: LLM prompts from phone sensing (MindScape), expressive writing; questions from situation memory and a weekly story, Understanding layer: helps the person understand the reading (put it into words, notice it in the body, see their own patterns, talk to someone when it lasts), APA (2025) AI and adolescent well-being; health advisory on generative AI chatbots and wellness apps, Bringmann et al. (2013) PLoS ONE (open ESM data), Bringmann et al. (2016) Assessment (open ESM data) (+20 more)

### Community 27 - "Small steps: tracks, rungs and evidence"
Cohesion: 0.11
Nodes (28): Behavioural activation graded task assignment (simple to harder activities), Baumel et al. 2019 (JMIR): median app retention 3.9% at 15 days, 3.3% at 30 days, Simulated person with low mood: small pleasant thing -> plan three things -> activity schedule -> message -> wake-up time, Simulated person with sleep, low mood and worry: wake-up time -> wind-down -> Drafts -> sleep window -> worry time -> walking, Gabbett 2016: training-load spikes (acute:chronic ratio above ~1.5) raise injury risk, Gollwitzer & Sheeran 2006: if-then plans d = 0.65 across 94 tests, Irregular sleep timing linked to anxiety and depressive symptoms (World J Biol Psychiatry 2024; wearable cohort 2026), Jacka et al. 2017 (SMILES): dietary improvement lowered depression, d = 1.16, dietitian-led (+20 more)

### Community 28 - "Ladder rules and drop-out model"
Cohesion: 0.11
Nodes (19): Contribution 23: Small steps first — eight tracks in three rungs, keystone first step, load ceiling from sports science, pauses without blame, rule for enough, one-year simulation, Karyotaki et al. 2015 dropout predictors, 34. Small steps first: one engine for one problem or many, Drop-out model: one 50-minute programme loses ~30% in 8 weeks; rises with minutes and spikes, falls 40% after 0.15 SD early improvement; gains fade up to 25% unless habits, Karyotaki et al. 2015: ~30% non-completion of internet treatments; motivation and burden predict dropout, python -m soulcal ladder writes LADDER.md and ladder.json; sim/plot_ladder.py draws figure 15, Lutz et al. 2017: early improvement predicts staying and recovering, Rung effect shares 25/35/40% of the programme effect over 2, 3 and 6 weeks of practice (+11 more)

### Community 29 - "Analogous systems: sources"
Cohesion: 0.11
Nodes (28): Fitbit Body Response, BCI cross-subject/cross-session transfer learning, 11 — Analogous systems in other fields, Empatica Embrace wearable seizure detection, Fitbit Body Response (Google), Gboard federated learning with differential privacy, Tazarv et al. (2023) stress detector with ask-when agent, Abdel-Ghaffar et al. (2025) Fitbit Body Response (+20 more)

### Community 30 - "Lenses code: presentation and traditions (3)"
Cohesion: 0.13
Nodes (12): A person who does not know what they feel in code: ask what it is like (pleasant? energy?), body first, weigh answers by reliability (understanding.compose, body_first, AnswerReliability; understanding_sim.answers_check), understanding.compose(): turns the two easy answers (valence, energy) into the state, AnswerReliability, body_first(), compose(), answers_check(), _ar(), lens_pull_check() (+4 more)

### Community 31 - "Pulse rhythm code (2)"
Cohesion: 0.15
Nodes (13): Pulse effect: heart-rate and HRV recovery with a pulse minus the person's recovery without one; optional one-tap 'did it help?', Rhythm chosen per person by Thompson sampling on the measured effect (SupportPolicy), Pulse tuning in support.py: slow heartbeat at 80% of the current heart rate, never above 90%; breathing pacer starts at 6/min and learns resonance rate by Thompson sampling over 4.5-7 on a separate random stream, Decision, _Arm, simulate(), Support, SupportConfig (+5 more)

### Community 32 - "Question budget and when to ask (2)"
Cohesion: 0.15
Nodes (26): Prompt as clinical alarm (alarm fatigue), Hard daily question budget, Alarm fatigue (prompts), Too many questions, Per-state (class-conditional) conformal calibration, Before the interview: synthetic simulation of E1/E2/E3/E4/E9/E19/E20-like experiments, E20 Recurring situations, E3 Simulated active questions (+18 more)

### Community 33 - "Understanding layer concept (2)"
Cohesion: 0.14
Nodes (25): Alexithymia (low emotional awareness; TAS-20), understanding.AnswerReliability: weighs each answer by how often this person agrees with confident readings (one-person Dawid & Skene), answers_check simulation on the 462 real profiles: hard quarter vs others, 3 seeds (python -m soulcal understanding), Answers results: hard quarter right answers 0.75 -> 0.89 (0.82 conservative) with what-it-is-like questions, 0.92 with body first; gap to others 10 points -> 1-3; reading +4-5 points, level with others, Emotional awareness improves with training (interventions reduce alexithymia, g = -0.52; mindfulness lowers TAS-20 by ~5 points), The body comes first: shared bodily maps of emotions; interoceptive awareness predicts alexithymia; skills-based body-awareness training works best, understanding.body_first(): says what the bracelet and voice show before the question, then "where do you feel it?", Lowest quarter of differentiation: answers right 75% vs 85% for the others (+17 more)

### Community 34 - "Lenses: astrology and personality evidence"
Cohesion: 0.09
Nodes (22): Astrology use surveys: Pew 2024, 30% of US adults consult astrology, tarot or a fortune teller yearly (mostly for fun); Harris Poll 2024, ~a third say astrology helps them understand themselves (31%) or reflect (30%), Autonomy as a basic need: technology that supports it supports wellbeing (self-determination theory; Peters, Calvo & Ryan 2018); the person sets the direction with goal, sharing and their own words ("calmer evenings"), Barnum effect, Birth charts do not predict personality: astrologers cannot match charts to personality tests (Carlson 1985), Weekly personalised feedback from experience sampling reduced depressive symptoms in a randomised trial (Kramer et al. 2014): the system shows personal patterns, the person interprets them, Effect size is small: d = 0.23 on performance over 44 effects; combined interventions d = 0.45 (Bosshard & Gomez 2024); one esports replication found nothing, Reflective interpretability in AI mental-health support (Pendse et al. 2025): the person judges whether the reading makes sense, seeing what it rests on, Behnke, Lakens, Petrova et al. (2024) Applying a synergistic mindsets intervention to an esports context (Royal Society Open Science 11) (+14 more)

### Community 35 - "Active questions and decision rule"
Cohesion: 0.16
Nodes (23): Active questions, Affect labeling (Lieberman et al., 2007), Class-conditional (per-state) conformal calibration, Conformal prediction set as question options, Clinical skills training: naming emotions (DBT), 05 Active questions, Emotional granularity (Hoemann, Barrett & Quigley, 2021), Just-in-time adaptive intervention (JITAI) framework (+15 more)

### Community 36 - "Cohort pilot and archetype path"
Cohesion: 0.13
Nodes (21): E19 Cohort transfer, E30 Archetypes, A private cohort helps everyone (0.550 -> 0.590 for users never asked), E. Cohort transfer (0.550 -> 0.590 with 50 users; full loop 0.652), Comparison: today -> personal baseline -> cohort answers -> full loop, Control arm: current SOUL readings computed in parallel, never shown, 19 — Private cohort pilot: from today's approach to SOUL-Calibrate, Held-out users never asked (transfer measurement) (+13 more)

### Community 37 - "README: voice, vibration and the loop"
Cohesion: 0.12
Nodes (24): Voice and body together beat either alone (0.82 vs voice 0.69, body 0.65): the signature is multimodal by design, anchors.SignatureModel module: voice-and-body signatures from one fixed sentence (enrollment, daily anchor, tagged readings); what changes in the person, Astrology reflection layer, Clinical methods for timing and testing (JITAI, MRT, outcome monitoring, HRV biofeedback, alarm fatigue), README: SOUL-Calibrate, Experiment plan E1-E54, each with what would prove it wrong, False-discovery correction and replication, Graph round: two layers of care as their own column; suggest_from_readings closes the reading-to-planner gap (+16 more)

### Community 38 - "Tarot cards per feeling"
Cohesion: 0.09
Nodes (23): A reflective question on every card, the way some therapists use a daily card as a prompt, Five of Cups (sad; also the low state): "what is still standing behind you?", Five of Pentacles (lonely), Five of Wands (frustrated), Four of Cups (flat), Four of Swords (tired), Knight of Swords (restless), Nine of Cups (content) (+15 more)

### Community 39 - "Lenses: reappraisal and situation memory"
Cohesion: 0.12
Nodes (23): Arousal reappraisal: saying 'I am excited' before a stressful task raises excitement and performance vs 'I am calm', with no drop in anxiety (Brooks 2014); high to high arousal, Direction of energy (pushing vs holding back), Direction question: after high energy, 'is it pushing you forward or holding you back?', Critique (Polman & Borkoles): anxiety cannot by definition be facilitative; met here because the same arousal becomes excitement, not because anxiety is good, Elite and non-elite swimmers report the same anxiety intensity, but elite read it as more helpful (Jones, Hanton & Swain), The feeling is not denied, its direction is offered ('your body is getting ready; you can use it'); the bracelet rhythm can energise instead of calm, Goal: make the most of challenges (direction question, tension as fuel; week shows challenges met, share with energy that pushed), Goal: live with less stress (understanding layer at hard moments, tension before a challenge as fuel; week shows recovery, pleasant) (+15 more)

### Community 40 - "Signature checks (code) (2)"
Cohesion: 0.20
Nodes (8): PersonalBaseline, _only(), _running_average(), _score(), soul_bench(), factors_for(), Reading, test_baseline_removes_a_personal_expression_bias()

### Community 41 - "Care simulation (code)"
Cohesion: 0.20
Nodes (13): simulate(), Assumptions, calibrate_floor(), calibration_check(), _capacity(), _gain(), _planner_order(), _population() (+5 more)

### Community 42 - "Archetype prototype"
Cohesion: 0.16
Nodes (10): First synthetic archetype check: 24 consenting synthetic people of three types (serious face, flat voice, masks with words), 6 weeks, 10 seeds; generic vs pooled vs archetype start, Archetype demo setup: 24 synthetic people (3 types x 8), 4-day label-free signature, 3 archetypes, pooled-head control, up to 1 question a day, 10 seeds, Archetype, ArchetypeModel, fit(), _js(), _kmeans(), _person() (+2 more)

### Community 43 - "Lenses: reappraisal and situation memory (2)"
Cohesion: 0.11
Nodes (17): understanding (NeedGate, granularity_index, prompt, AnswerReliability), understanding_sim, Understanding layer results: tense/low confusion 0.30 -> 0.17 (0.24 conservative), negative affect -10% (-4%) for people who need it; ~4 prompts a week vs ~1 for people doing well, The reading barely changes (0.68 -> 0.69): better labels help the person more than the model, The goal calibrates the system: it decides what is switched on (easy questions, understanding layer, direction question, tension as fuel, what the week shows first), never how many questions, The goal changes what the person learns: with 'understand myself' tense/low confusion falls 0.37 -> 0.27 as sharing grows; with 'keep an eye' it stays 0.37; the reading is about the same, Goal: keep an eye on how I am (understanding layer weekly only; week shows pleasant, energy), Goal: understand myself better (understanding layer at hard moments, direction question; week shows feelings named, recovery) (+9 more)

### Community 44 - "Authorship and contributions"
Cohesion: 0.15
Nodes (7): Emanuele De Bernardis, Lenses, goals and sharing (original contribution 19): one reading in four lenses (science, feeling, cards, zodiac); goal calibrates what is switched on, sharing alone sets the questions; direction question and reappraisal of high-energy tension before a challenge; weekly overview as score and memory, MIT License, Nightlet SOUL layer, What 'precise' means, and eight states (original contribution 12), Simulation of the loop with synthetic users, The understanding layer (original contribution 18): the reflective part of SOUL as a way in rather than a signal (from the conversation with Nightlet's founder); prompts at hard moments to name, feel and see one's states, dosed by moment, bridge to people; checked on 462 real people from five open ESM studies

### Community 45 - "Cohort pilot and archetype path (2)"
Cohesion: 0.19
Nodes (19): CGM: from user calibration to factory calibration, Dexcom G6 (first factory-calibrated real-time CGM), E29 Level of detail per reading, Personal incongruence score (Jensen-Shannon divergence vs personal usual distance), Label-free archetype signature from the first 4 days (usual look of each channel, rate of words-expression disagreement), grouped by k-means, Archetypes built from cohort answers (channel weights and priors per group), Switching questions to coarse slows learning (fine 0.91 vs 0.95 at day 28; drop on switch day), Coarse-to-fine comparison: eight from day one 0.55/0.75 vs per-reading 0.75/0.85 shown at day 3/7; fine 0.95 at day 28 (+11 more)

### Community 46 - "First simulation code (models)"
Cohesion: 0.19
Nodes (6): centered_matrix(), PersonalHead, rolling_transform(), RollingBaseline, test_fixed_baseline_does_not_move(), test_personal_head_falls_back_to_population_without_answers()

### Community 47 - "Ladder simulation code"
Cohesion: 0.18
Nodes (10): Engagement, first_steps(), _gains(), _merge(), _programme(), _run(), _saturate(), sensitivity() (+2 more)

### Community 48 - "Evaluation: SOUL-Bench"
Cohesion: 0.18
Nodes (16): Check: questions/day, answer rate, 'none of these' share, per-state coverage, gain per question, Claims ledger, 08 Evaluation: SOUL-Bench, Seven evaluation questions (answers needed, baseline gain, questions saved, voice vs words, coverage, drift, proximal calm), Where it may fail: flat voices, same-answer users, rare states, Label efficiency: area under the answers -> accuracy curve, Model ladder B0-B6, Split by person and in time (+8 more)

### Community 49 - "Ideas from prior work: deviation and audit"
Cohesion: 0.19
Nodes (8): Calibration vs representation diagnosis, Integer additive model on bracelet, Assist_CLI-V2 repository, 13 — Ideas reused from the author's prior work, efficient-on-device-ai repository, IDS-KAN repository, kan-ids-v2 repository (KAN-IDS drift-adaptation study), sentineledge-core repository

### Community 50 - "Clinical practice"
Cohesion: 0.23
Nodes (11): 12 — What clinical practice already knows, HeartSteps trial, Bos et al. (2022) early warning signals in bipolar disorder, Chromik et al. (2022) alarm fatigue in intensive care, Goessl, Curtiss, Hofmann (2017) HRV biofeedback meta-analysis, Klasnja et al. (2019) HeartSteps micro-randomized trial, Lambert, Whipple, Kleinstäuber (2018) Routine Outcome Monitoring meta-analysis, Ludwig et al. (2025) Early warning signals of bipolar relapse in smartphone data (+3 more)

### Community 51 - "Engine API map"
Cohesion: 0.12
Nodes (17): EngineConfig, model.FusionHead, FusionHead.update, lens_session.LensSession, presentation (configure, present, reappraisal, week_overview), PRESETS, model.SituationMemory, SoulEngine (+9 more)

### Community 52 - "App, bridge to people, suggestions"
Cohesion: 0.15
Nodes (12): Understanding layer in code: a finer word, the body mirror, a reflective question, a weekly story, a bridge to people; dosed at hard moments; need gate for the bridge (understanding.NeedGate, granularity_index, prompt; understanding_sim.understanding_check on open ESM data), Bridge to people: when distress lasts (10 days in a row of mostly negative readings) the prompt points to a person, never to more time in the app, Emotional granularity grows with repeated momentary reporting; measured by granularity_index, understanding.NeedGate: watches share of negative readings and swaps of confidently separated negative states; decides only the bridge to a person, The step towards a person is precise: 12-16% of people who need it, about 0.1% of people doing well, Accepting negative emotions predicts better psychological health months later (Ford et al. 2018): the week is described, not graded, The bridge to people when hard days last is always on, whatever the goal or sharing, Sharing levels (+4 more)

### Community 53 - "Lenses: astrology and personality evidence (31-lenses-goals-and-sharing)"
Cohesion: 0.15
Nodes (14): Ask what it is like, not its name: pleasant or unpleasant first (valence), then a lot of energy or little, with 'not sure' always allowed, Big Five predicts life outcomes about twice as well as MBTI-style types, Theory of constructed emotion (Barrett), Four lenses, one reading: science, feeling, cards, zodiac, Cards lens: Waite-Smith tarot card drawn from the signals, not by chance ('Your card: Nine of Wands (fire): guard up... What are you protecting right now?'); questions light or shadow in the card, figure moving or still, energy flowing or blocked, Feeling lens: words, body and weather images ('something pulling tight, like a storm building'); questions light or heavy, a lot of energy or little, pushing or holding back, Science lens: state with activation, valence and confidence plus the body signal; questions on valence, activation, effect, Zodiac lens: elements and the chart as a mirror, not a forecast ('For a Scorpio, your feelings today are air: stirred up'); questions clear or cloudy sky, element burning or resting, fuel or smoke (+6 more)

### Community 54 - "Care planner code and tests"
Cohesion: 0.20
Nodes (10): above_cutoff(), CarePlan, clusters_of(), leverage(), overlap(), plan(), programme_reach(), _severity() (+2 more)

### Community 55 - "When the bracelet pulses: evidence"
Cohesion: 0.16
Nodes (9): 26 — When and how the bracelet should pulse, Azevedo et al. 2017 (Scientific Reports), E32 pulse experiment, One line on screen with the pulse; calm voice off by default (people are often not alone), Slow heartbeat rhythm (80% of heart rate), Per-person rhythm choice by Thompson sampling, Voice is an input: the person talks to the app; the bracelet does not speak (haptic core and sensor); the calm voice is an optional line of audio from the phone, off by default, After the calm minute (+1 more)

### Community 56 - "Incongruence and masking"
Cohesion: 0.18
Nodes (12): Masking (words vs face or voice), E21 Words vs expression, Empathic prompting (prompt-level incongruence handling), Learning whether the person masks or has a serious face, RinDig AuditEngine, Dragut et al. (2026) Evaluating multimodal emotion recognition in proactive conversational agents, Hoque & Picard, Acted vs. natural frustration and delight, Section: Recurring situations and incongruence (20, 21) (+4 more)

### Community 57 - "Astrology reflection code"
Cohesion: 0.30
Nodes (8): moon_age_days(), moon_longitude(), moon_phase(), moon_sign(), reflection_factors(), sun_sign(), _utc(), test_astro_reference_dates()

### Community 58 - "Cohort pilot and archetype path (3)"
Cohesion: 0.20
Nodes (8): Coarse to fine, cohort learning and archetype prototype (original contribution 13), calibrate_tau(), coarse_proba(), Detail, is_right(), level_of_detail(), _set(), test_level_of_detail_shows_main_state_until_fine_is_sure()

### Community 59 - "Engine API map (2)"
Cohesion: 0.14
Nodes (10): SOUL (State Observation & Understanding Layer), Decision.contributions, baseline.PersonalBaseline, PersonalBaseline._martingale_step, SoulEngine.observe, How it works: readings against the personal baseline, personal model + situation memory, conformal set -> speak / ask / quiet, pulse when sure of tension, offer when maybe tense, invite a 5-second voice note when the body is aroused without voice, Nightlet, Personal head and situation memory (+2 more)

### Community 60 - "Architecture, labels and consent (09-privacy-and-regulation)"
Cohesion: 0.24
Nodes (11): openSMILE eGeMAPS features (88) computed on phone, EU AI Act Article 5(1)(f), 09 Privacy and regulation, Federated learning with differential privacy (Gboard), Privacy: only features, never raw audio, leave the moment of recording, EU AI Act Article 5(1)(f): emotion inference prohibited in schools and workplaces except medical or safety reasons, Covington (2026) AEPD guidance on AI voice transcription, FPF: Red Lines under the EU AI Act (emotion recognition) (+3 more)

### Community 61 - "Ladder: steps, habits and what the bracelet sees"
Cohesion: 0.18
Nodes (6): The bracelet confirms the steps it can see (wake-up time, walks, breathing): 23% of step-weeks, so the weekly question covers only the rest, The connect track is the bridge to people of docs/30: one prompt, one measure (contact within 48 hours, E40), Read through the knowledge graph (round 15): the ladder links mostly to care; three findings, days_seen(), questions_this_week(), Step

### Community 62 - "Care planner code and tests (test_care)"
Cohesion: 0.19
Nodes (9): The first step can come from the reading: irregular wake-ups suggest the fixed wake-up time as a Layer-1 tip, never added without a yes, Intake, suggest_from_readings(), test_care_graph_is_complete(), test_pinned_concern_goes_first_and_below_cutoff_stays_light(), test_risk_goes_to_people_and_suggestions_are_only_offered(), test_simulation_matches_the_literature_it_is_built_on(), test_sleep_leads_low_mood_and_social_anxiety_is_its_own_track() (+1 more)

### Community 64 - "Calm now, prevention and care entry points"
Cohesion: 0.17
Nodes (10): soulcal — the SOUL-Calibrate engine (README), Care API: care.layer1_offers, care.plan(care.Intake), care.suggest_from_readings, care.review, care.graph, python -m soulcal care: care graph, a plan, 12-week simulation, python -m soulcal ladder: first steps, two people's year, one year simulated, SOUL-Calibrate engine (soulcal), Voice-and-body signatures (enroll/anchor/tag), layer1_offers(), review() (+2 more)

### Community 65 - "Conformal speak, ask, quiet"
Cohesion: 0.24
Nodes (7): calibrate(), coverage(), decide(), prediction_sets(), _quantile(), test_decision_rule(), test_prediction_sets_are_never_empty()

### Community 66 - "User control and situations (2)"
Cohesion: 0.33
Nodes (3): Memory, run_person(), test_memory_moves_the_reading_toward_the_answer()

### Community 67 - "App, bridge to people, suggestions (2)"
Cohesion: 0.20
Nodes (10): Synthetic pulse check (python -m soulcal support), 31 · Lenses, goals and sharing, Brooks 2014 (I am excited), canonical() answer mapping, Experiments E44-E48, Goals (understand, less stress, keep an eye, challenges), Yeager, Jamieson et al. Nature 2022, Before a challenge screen (+2 more)

### Community 68 - "Lenses: astrology and personality evidence (31-lenses-goals-and-sharing) (2)"
Cohesion: 0.20
Nodes (10): Astrology elements, modalities and big three, Big Five, Cards (tarot) lens, Feeling lens, Confirmed feeling to tarot card mapping, Lens (way a reading is said), Science lens, Zodiac / Stars lens (+2 more)

### Community 69 - "Understanding layer code"
Cohesion: 0.42
Nodes (3): NeedGate, _person_run(), test_need_gate_and_prompts()

### Community 70 - "Calm now and support policy (docs)"
Cohesion: 0.25
Nodes (8): SupportConfig.heartbeat_ratio / learn_resonance, support.SupportPolicy, SupportPolicy.calm_now, FDA De Novo DEN200033 NightWare, Shaffer, Meehan (2020) resonance frequency assessment, Bracelet pulse support, Calm now button, Tuning the pulse (live heart rate, resonance breathing)

### Community 71 - "Care simulation (code) (2)"
Cohesion: 0.28
Nodes (5): ablation(), sensitivity(), summarise(), care_demo(), test_flags_beat_generic_and_layer1_and_reading_helps()

### Community 72 - "Understanding results (README)"
Cohesion: 0.29
Nodes (8): Personal voice-and-body signatures from a fixed sentence (synthetic people), Anchors demo setup: 5 seeds x 40 people, 6 prosodic + 3 body features, enrollment 7 days x 3 neutral readings, tagged readings days 8-21, scored days 22-42, soulcal anchors command: voice-and-body signatures, alone and inside the engine, soulcal command line: pytest (31 tests), bench, demo, run (--birth-date), archetypes, support, channels, haptics, anchors, understanding, lenses, soulcal — the SOUL-Calibrate engine (engine README), Input format: soulcal/schema.py (CSV columns or Reading objects), soulcal: decision and personalization layer on any face, voice and text emotion model plus bracelet signals (baseline, fusion, conformal speak/ask/quiet, memory, corrections, disagreement, pattern graph), soulcal understanding command: the understanding layer, people from open ESM data

### Community 73 - "README: signatures and products"
Cohesion: 0.29
Nodes (6): Speaker recognition enrollment, anchors.SignatureModel, Amazon Halo Tone (discontinued 2023), Amazon always-listening band, Enrollment, Voice-and-body signature

### Community 74 - "Question budget and when to ask (3)"
Cohesion: 0.48
Nodes (7): Broken guarantee (personal memory changes probabilities), Life change (situation memory), E22 Coverage after personalization, E23 Life change, H. New problems: coverage 0.855 random / 0.881 adaptive conformal / 0.930 ambiguous; one-tap corrections recover life change 0.649 -> 0.711, Personal memory (Gaussian kernel over stored answers), Gibbs & Candès (2021) Adaptive Conformal Inference Under Distribution Shift (NeurIPS)

### Community 75 - "When the bracelet pulses: evidence (SUPPORT)"
Cohesion: 0.40
Nodes (6): When-to-pulse synthetic check: body alone helps 3% of tense moments (51% of pulses at excitement), generic reading 16%, calibrated decision 56-57% at 86-88% precision; learned rhythm 0.41 vs 0.36, When to pulse (synthetic people; the effect of a pulse is an assumption), Policy comparison: body alone 3% tense helped, generic 16%, calibrated fixed 56%, learned 57% (extra recovery 0.41); turned off 0% / 0% / 2% / 6%, Pattern learned per person after 6 weeks: right one for 72% of people (50% by chance), effect error 0.51, Support demo setup: 20 synthetic people x 5 seeds, 6 weeks, assumed effect 1.0 for the suiting pattern vs 0.2, 5% turn-off per false pulse, same gates, 20% held out, support_check()

### Community 76 - "App, bridge to people, suggestions (3)"
Cohesion: 0.33
Nodes (5): Bridge to people when hard days last, 32 · The app: screens, taps and pulses, When hard days last screen, A question, in your lens, technique: human support

### Community 77 - "App, bridge to people, suggestions (4)"
Cohesion: 0.40
Nodes (5): Carlson 1985, Emodiversity, Quoidbach et al. 2014, week_overview() weekly overview, Your week screen

### Community 78 - "Care and small-steps experiments"
Cohesion: 0.33
Nodes (6): Linardon et al. 2024 (World Psychiatry), Linardon et al. (2024) apps meta-analysis of 176 RCTs, Figure 14: Two layers of care, Figure 15: Small steps first, Small steps first (README summary): marathon-like Layer 2, keystone wake-up time, one-year simulation, Two layers of care

### Community 79 - "Architecture, labels and consent (09-privacy-and-regulation) (2)"
Cohesion: 0.50
Nodes (5): AI Act Annex III high-risk emotion recognition, E48 Why and not me (randomised): "this rests on..." raises trust that the reading makes sense, with a lower "not me" rate over time; refuted by no difference in trust or contest rate, Contestability: a requirement for AI that affects people (EU AI Act); the answers are the ground truth, Not me correction, Today screen

### Community 80 - "Biofeedback and vibration evidence (references, more)"
Cohesion: 0.50
Nodes (4): Miri et al. (2020) PIV: placement, pattern and personalization of an inconspicuous vibrotactile breathing pacer (ACM TOCHI), Paredes et al. (2018) Just Breathe: In-car interventions for guided slow breathing (IMWUT), Section: When to pulse (26-when-to-pulse), Effectiveness and user preferences of two tactile breathing devices in reducing stress (2025, Int. J. Clinical and Health Psychology)

### Community 81 - "Care and small-steps experiments (2)"
Cohesion: 0.50
Nodes (4): care_ladder_sim module: one year, ladder vs programmes, ablations and sensitivity, care module: care graph, Layer-1 offers, Layer-2 planner, care_sim module: 12 weeks, six designs of care, engine/soulcal package

### Community 82 - "Question budget and when to ask (4)"
Cohesion: 1.00
Nodes (3): G. Public data only (Nightlet's constraint): gain +0.36, +0.38, +0.40 as public data differ more from users, Nightlet data constraint (shared model on public data only), Public data shift table (gain +0.359 to +0.395)

## Knowledge Gaps
- **113 isolated node(s):** `soulcal`, `Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin)`, `Rolling baseline recovers after step change (0.581 vs 0.584; fixed 0.541)`, `Baseline per device`, `Source reliability table (words, voice, body, face, context)` (+108 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 367 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `References` connect `Analogous systems: sources` to `Speech front end and real-voice check`, `Biofeedback and vibration evidence`, `Two layers of care: evidence and results`, `Ideas from prior work`, `Enrollment details`, `Problem and evidence`, `Understanding layer concept`, `Small steps: tracks, rungs and evidence`, `Understanding layer concept (2)`, `Lenses: astrology and personality evidence`, `Active questions and decision rule`, `Cohort pilot and archetype path`, `Lenses: reappraisal and situation memory`, `Authorship and contributions`, `Clinical practice`, `Engine API map`, `When the bracelet pulses: evidence`, `Incongruence and masking`, `Architecture, labels and consent (09-privacy-and-regulation)`, `Calm now and support policy (docs)`, `README: signatures and products`, `Question budget and when to ask (3)`, `Care and small-steps experiments`, `Biofeedback and vibration evidence (references, more)`?**
  _High betweenness centrality (0.122) - this node is a cross-community bridge._
- **Are the 14 inferred relationships involving `SoulEngine` (e.g. with `soulcal: decision and personalization layer on any face, voice and text emotion model plus bracelet signals (baseline, fusion, conformal speak/ask/quiet, memory, corrections, disagreement, pattern graph)` and `ArchetypeModel`) actually correct?**
  _`SoulEngine` has 14 INFERRED edges - model-reasoned connections that need verification._
- **What connects `soulcal`, `Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin)`, `Rolling baseline recovers after step change (0.581 vs 0.584; fixed 0.541)` to the rest of the system?**
  _113 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Speech front end and real-voice check` be split into smaller, more focused modules?**
  _Cohesion score 0.05693693693693694 - nodes in this community are weakly interconnected._
- **Why does `27 — Voice and vibration: what each is for, and how to integrate them` connect `Biofeedback and vibration evidence` to `Speech front end and real-voice check`, `Voice-and-body signatures (anchors)`, `Experiment plan, risks and checks`, `Engine overview and commands`, `README: voice, vibration and the loop`, `Pulse rhythm code`, `Question budget and when to ask`, `Clinical practice`, `Problem and evidence`, `When the bracelet pulses: evidence`, `Analogous systems: sources`, `Pulse rhythm code (2)`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Should `Voice-and-body signatures (anchors)` be split into smaller, more focused modules?**
  _Cohesion score 0.058018018018018015 - nodes in this community are weakly interconnected._
- **Why does `30 · The understanding layer` connect `Understanding layer concept` to `Voice-and-body signatures (anchors)`, `Experiment plan, risks and checks`, `Understanding layer concept (2)`, `Engine overview and commands`, `Active questions and decision rule`, `README: voice, vibration and the loop`, `Lenses: reappraisal and situation memory (2)`, `Authorship and contributions`, `Cohort pilot and archetype path (2)`, `Symbolic lenses and the reflection guardrails`, `App, bridge to people, suggestions`, `Lenses: astrology and personality evidence (31-lenses-goals-and-sharing)`, `Architecture, labels and consent`, `Architecture, labels and consent (09-privacy-and-regulation)`, `Lenses code: presentation and traditions (3)`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._