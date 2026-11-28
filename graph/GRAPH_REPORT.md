# Graph Report - graph-src  (2026-11-28)

## Corpus Check
- 112 files · ~111,771 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .cff 1)

## Summary
- 1574 nodes · 4767 edges · 73 communities (67 shown, 6 thin omitted)
- Extraction: 83% EXTRACTED · 17% INFERRED · 0% AMBIGUOUS · INFERRED: 811 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Voice, vibration and the pulse
- User control and situations
- Lenses: evidence, anxiety or excitement
- Signature checks (code)
- First simulation code
- Engine input and run
- Cohort pilot and archetype path
- Analogous systems
- Recurring situations and question budget
- Understanding results
- Understanding layer concept
- Simulation scripts and question budget results
- README: voice, vibration and the loop
- Risks, traps and cold start
- Problem and evidence
- Symbolic lenses and the reflection guardrails
- Active questions and decision rule
- Engine overview and commands
- Situation memory and fusion code
- Enrollment details
- Clinical practice
- Pulse rhythm code
- Tarot cards per feeling
- Voice-and-body signatures
- Ideas from prior work
- Evaluation: SOUL-Bench
- Engine demo commands
- Engine core code
- Archetype and channel checks (code)
- Cold start and reading audit
- Question budget and when to ask
- Lenses code (presentation)
- Answer reliability
- Enrollment and daily anchor
- Understanding layer code
- Archetype prototype
- Astrology reflection code
- Coarse-to-fine simulation
- Speech front end and real-voice check
- Four lenses, one reading
- Engine fusion code
- Answer loop and personal head
- Open speech models
- Lens session code
- Personal pattern graph and guardrails
- Authorship and contributions
- Analogous systems: sources
- Speech front end checks
- Incongruence and masking
- What precise means, eight states
- Question budget experiments
- People who don't know what they feel
- One reading: signature in the engine
- Cohort pilot and transfer
- Traditions code: cards, elements, mirror
- Personal head and baseline
- Signature code and modes
- Drift and life change
- Conformal speak, ask, quiet
- Real-voice check E31
- Fusion head and channel trust
- Question budget results
- Autonomy, sharing and user controls
- E31 protocol tests
- Four or eight states (code)
- Engine command line
- Pattern graph export
- Selection bias
- Model-agnostic input
- Weekly accuracy
- Accuracy when speaking
- Share of speaking
- soulcal package

## God Nodes (most connected - your core abstractions)
1. `30 · The understanding layer` - 71 edges
2. `SoulEngine` - 62 edges
3. `References` - 62 edges
4. `README: SOUL-Calibrate` - 60 edges
5. `Reading` - 59 edges
6. `22 — The engine: code Nightlet can run on its own data` - 59 edges
7. `05 Active questions` - 52 edges
8. `27 — Voice and vibration: what each is for, and how to integrate them` - 52 edges
9. `29 — Your voice, your body, your signature: one fixed sentence, three uses` - 51 edges
10. `Experiment plan E1-E48 (falsifiable)` - 50 edges

## Surprising Connections (you probably didn't know these)
- `Ladder of results on free voice notes (synthetic, 5 seeds x 40 people, 4 states): generic 0.44 -> baseline 0.68 -> daily anchor 0.74 -> 1/2/4 tagged readings 0.80/0.82/0.83` --semantically_similar_to--> `test_personal_baseline_and_answers_help_when_the_speaker_dominates()`  [INFERRED] [semantically similar]
  docs/29-voice-signatures.md → realvoice/tests/test_protocol.py
- `SupportPolicy` --implements--> `soulcal support command (when to pulse, synthetic)`  [INFERRED]
  engine/soulcal/support.py → docs/22-engine.md
- `Lens pull results (462 real profiles, conservative, one question a day): reading right 0.673 -> 0.645 as is, 0.687 -> 0.651 weighed; answers right 0.87 -> 0.69 (0.68 weighed) at 30% pulled` --semantically_similar_to--> `When a lens pulls the answers: on the 462 real profiles (conservative, one question a day) a share of answers replaced by the symbol's state; reading right 0.673 / 0.666 / 0.658 / 0.645 at 0/10/20/30% pulled, weighed by reliability 0.687 / 0.689 / 0.664 / 0.651 (lens_pull_check)`  [INFERRED] [semantically similar]
  engine/examples/LENSES.md → docs/31-lenses-goals-and-sharing.md
- `First synthetic archetype check: 24 consenting synthetic people of three types (serious face, flat voice, masks with words), 6 weeks, 10 seeds; generic vs pooled vs archetype start` --implemented_by--> `archetypes_demo()`  [INFERRED]
  docs/25-coarse-to-fine-and-archetypes.md → engine/soulcal/__main__.py
- `anchors_demo()` --implements--> `Engine check (4 seeds x 25 people, two voice notes and one question a day, days 22-42): public approach 0.41 (right when speaking 52%), engine without signature 0.57 (61%), + enrollment and anchor 0.67 (74%), + 3 tagged a week 0.75 (81%), default with answered notes 0.81 (88%); added instead of replacing 0.65 (70%); unsoftened 0.71 (75%, speaks 87%)`  [INFERRED]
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
- **Scaffolded answers for people who do not know what they feel: ask what it is like, not sure, body first, reliability weighting, simulated by answers_check** — docs_30_understanding_layer_ask_what_it_is_like, docs_30_understanding_layer_not_sure_option, docs_30_understanding_layer_compose, docs_30_understanding_layer_body_first, docs_30_understanding_layer_answer_reliability, docs_30_understanding_layer_answers_check [EXTRACTED 1.00]
- **Four evidence-based ingredients of the understanding layer** — docs_30_understanding_layer_affect_labeling, docs_30_understanding_layer_emotional_granularity, docs_30_understanding_layer_body_mirror, docs_30_understanding_layer_reflection_prompts [EXTRACTED 1.00]
- **Masking detection: words-vs-expression questions and tense recall** — docs_22_engine_masking_questions, engine_examples_demo_words_vs_expression, docs_22_engine_tense_recall, engine_soulcal_engine_soulengine_incongruence, docs_22_engine_quality_gate [INFERRED 0.85]
- **The lenses join areas the project already had (card by confirmed word, data element, card direction, week spread)** — docs_31_lenses_goals_and_sharing_card_per_confirmed_feeling, docs_30_understanding_layer_learn_over_weeks, docs_31_lenses_goals_and_sharing_data_element, docs_30_understanding_layer_open_esm_data, docs_31_lenses_goals_and_sharing_reversals_where_fit, docs_31_lenses_goals_and_sharing_direction_question, docs_31_lenses_goals_and_sharing_three_card_weekly_spread, docs_31_lenses_goals_and_sharing_weekly_overview [EXTRACTED 1.00]
- **One loop: reading, why it rests on, answers weighed per lens, not me, correction** — docs_31_lenses_goals_and_sharing_lens_session, docs_31_lenses_goals_and_sharing_why_it_rests_on, docs_31_lenses_goals_and_sharing_answers_weighed_per_lens, docs_31_lenses_goals_and_sharing_not_me, docs_22_engine_per_channel_explanation, docs_30_understanding_layer_answer_reliability, docs_22_engine_corrections_code [INFERRED 0.85]
- **Who decides: the person, backed by contestability, reflective interpretability, autonomy, acceptance, emodiversity, ESM feedback, self-attribution** — docs_31_lenses_goals_and_sharing_who_decides, docs_31_lenses_goals_and_sharing_contestability, docs_31_lenses_goals_and_sharing_reflective_interpretability, docs_31_lenses_goals_and_sharing_autonomy_sdt, docs_31_lenses_goals_and_sharing_acceptance_negative_emotions, docs_31_lenses_goals_and_sharing_emodiversity, docs_31_lenses_goals_and_sharing_esm_personalised_feedback, docs_31_lenses_goals_and_sharing_self_attribution [EXTRACTED 1.00]

## Communities (73 total, 6 thin omitted)

### Community 0 - "Voice, vibration and the pulse"
Cohesion: 0.05
Nodes (66): HRV biofeedback (Goessl et al., 2017), Kintsugi case, The medical line: name states, never conditions, soulcal haptics command (tuning the pulse), Breathing pacer: vibration rising and fading at about 6 breaths a minute (HRV biofeedback pace), One line on screen with the pulse; calm voice off by default (people are often not alone), Slow heartbeat rhythm: heartbeat-like vibration at 80% of the person's heart rate at that moment, never faster, Amazon Halo Tone: always-on band microphones analysing tone of voice; criticised for privacy, microphones removed, line discontinued 2023 (always-on listening costs trust) (+58 more)

### Community 1 - "User control and situations"
Cohesion: 0.09
Nodes (27): main(), mean_runs(), aggregate(), fmt(), main(), main(), run(), answer() (+19 more)

### Community 2 - "Lenses: evidence, anxiety or excitement"
Cohesion: 0.06
Nodes (46): AI Act Annex III high-risk emotion recognition, E48 Why and not me (randomised): "this rests on..." raises trust that the reading makes sense, with a lower "not me" rate over time; refuted by no difference in trust or contest rate, Accepting negative emotions predicts better psychological health months later (Ford et al. 2018): the week is described, not graded, Arousal reappraisal: saying 'I am excited' before a stressful task raises excitement and performance vs 'I am calm', with no drop in anxiety (Brooks 2014); high to high arousal, Astrology use surveys: Pew 2024, 30% of US adults consult astrology, tarot or a fortune teller yearly (mostly for fun); Harris Poll 2024, ~a third say astrology helps them understand themselves (31%) or reflect (30%), Birth charts do not predict personality: astrologers cannot match charts to personality tests (Carlson 1985), Contestability: a requirement for AI that affects people (EU AI Act); the answers are the ground truth, Anxiety or excitement: the direction of energy; the same racing heart read as threat or as getting ready (+38 more)

### Community 3 - "Signature checks (code)"
Cohesion: 0.11
Nodes (18): User-chosen question hours (evenings only costs accuracy unless one more question is allowed), The signature inside the engine (4 seeds x 25 people): public approach 0.41/52%, engine without signature 0.57/61%, + enrollment and anchor 0.67/74%, + 3 tagged 0.75/81%, default 0.81/88%; added instead of replacing 0.65/70%; not softened 0.71/75%, engine_check(), _person(), _to_reading(), checkin_check(), EngineConfig, SoulEngine (+10 more)

### Community 4 - "First simulation code"
Cohesion: 0.16
Nodes (27): main(), style(), summarise(), make_population(), _neighbour(), SimConfig, User, _acc() (+19 more)

### Community 5 - "Engine input and run"
Cohesion: 0.09
Nodes (17): Input format: soulcal/schema.py (CSV columns or Reading objects), _bh(), find_patterns(), _fisher_two_sided(), _table(), _time_of_day(), RunResult, basic_emotions_to_states() (+9 more)

### Community 6 - "Cohort pilot and archetype path"
Cohesion: 0.08
Nodes (34): Coarse to fine, cohort learning and archetype prototype (original contribution 13), CGM: from user calibration to factory calibration, Dexcom G6 (first factory-calibrated real-time CGM), E29 Level of detail per reading, E30 Archetypes vs one head pooled over the cohort, Personal incongruence score (Jensen-Shannon divergence vs personal usual distance), Label-free archetype signature from the first 4 days (usual look of each channel, rate of words-expression disagreement), grouped by k-means, Archetypes built from cohort answers (channel weights and priors per group) (+26 more)

### Community 7 - "Analogous systems"
Cohesion: 0.10
Nodes (24): Reading audit of the language layer, 01 Architecture of SOUL-Calibrate, 03 Session anchor (5 seconds), openSMILE eGeMAPS features (88) computed on phone, Integer additive model on bracelet, EU AI Act Article 5(1)(f), 09 Privacy and regulation, Federated learning with differential privacy (Gboard) (+16 more)

### Community 8 - "Recurring situations and question budget"
Cohesion: 0.12
Nodes (36): Recurring situations (original contribution 8), Ambiguous-moment timing helps when situations recur, Closed questions beat open ones; plausible set narrows 2.4 -> 1.4 states in a week, G. Public data only (Nightlet's constraint): gain +0.36, +0.38, +0.40 as public data differ more from users, Adaptive conformal inference on the person's own answers (partial fix), Calibration week (7 days, max 1 question/day), Closed questions beat open questions (0.863 vs 0.794), Problem 1: 90% conformal guarantee can break after personalization (+28 more)

### Community 9 - "Understanding results"
Cohesion: 0.09
Nodes (31): Answers results: hard quarter right answers 0.75 -> 0.89 (0.82 conservative) with what-it-is-like questions, 0.92 with body first; gap to others 10 points -> 1-3; reading +4-5 points, level with others, Lowest quarter of differentiation: answers right 75% vs 85% for the others, Understanding layer results: tense/low confusion 0.30 -> 0.17 (0.24 conservative), negative affect -10% (-4%) for people who need it; ~4 prompts a week vs ~1 for people doing well, Finding: people with more negative affect tell their negative emotions apart less well (Spearman rho = -0.27, p < 1e-8), 'Needs it': top quarter of negative affect or bottom quarter of differentiation (42% of people; overlap 8%, two different needs), Negative-emotion differentiation (1 minus the mean correlation between negative emotions), Open experience-sampling data: 462 people with 30+ prompts from five studies (archive jmbh/EmotionTimeSeries); person-level summaries only (esm_profiles.json, sim/esm/extract_profiles.py), The reading barely changes (0.68 -> 0.69): better labels help the person more than the model (+23 more)

### Community 10 - "Understanding layer concept"
Cohesion: 0.13
Nodes (32): Naming the feeling (affect labeling) lowers amygdala response and distress, Emotional awareness improves with training (interventions reduce alexithymia, g = -0.52; mindfulness lowers TAS-20 by ~5 points), Interoception, the body as a mirror: heartbeat-synchronised wrist vibration; signature shown back and the heartbeat pulse, Bridge to people: when distress lasts (10 days in a row of mostly negative readings) the prompt points to a person, never to more time in the app, 30 · The understanding layer, understanding.NeedGate: watches share of negative readings and swaps of confidently separated negative states; decides only the bridge to a person, Reflection prompted by context: LLM prompts from phone sensing (MindScape), expressive writing; questions from situation memory and a weekly story, Understanding layer: helps the person understand the reading (put it into words, notice it in the body, see their own patterns, talk to someone when it lasts) (+24 more)

### Community 11 - "Simulation scripts and question budget results"
Cohesion: 0.10
Nodes (13): Figure 13: sharing and goal (sim/results/fig13_sharing.png), Figure 13: sharing and goal (fig13_sharing.png), plot_sharing.py: draws figure 13 from lenses.json, main(), main(), main(), main(), main() (+5 more)

### Community 12 - "README: voice, vibration and the loop"
Cohesion: 0.11
Nodes (30): SOUL (State Observation & Understanding Layer), anchors.SignatureModel module: voice-and-body signatures from one fixed sentence (enrollment, daily anchor, tagged readings); what changes in the person, Astrology reflection layer, Closed personal loop, README: SOUL-Calibrate, Enrollment (3-7 days): fixed sentences, resting physiology, sliders and one word; later the same sentence read in a clear state becomes the voice-and-body signature, Experiment plan E1-E48, each with what would prove it wrong, False-discovery correction and replication (+22 more)

### Community 13 - "Risks, traps and cold start"
Cohesion: 0.19
Nodes (30): Face signal risk, 16 — Experiment plan: where it works and where it does not, E10 Face, E11 Leading questions, E15 Micro-randomised question trial, E16 Micro-randomised haptic pulse, E18 Martingale drift trigger, E28 Answers needed by granularity (+22 more)

### Community 14 - "Problem and evidence"
Cohesion: 0.11
Nodes (27): Barrett et al. 2019 (faces not reliable emotion read-outs), 00 The problem, Fisher, Medaglia & Jeronimus 2018 (group-to-individual generalisability), Koch et al. 2026 in-the-wild smartphone voice study, Audio-language models follow words not voice (LISTEN, VoxParadox), Missing labels, Moving reference (people change over weeks), Physiological confounders (exercise, caffeine, alcohol, cycle, medication) (+19 more)

### Community 15 - "Symbolic lenses and the reflection guardrails"
Cohesion: 0.12
Nodes (25): Cards and stars as people read them, joined to the engine (original contribution 20): Waite-Smith tarot and astrology elements and moon sign; card chosen by the reading, sign beside the data element; one loop: what it rests on, answers weighed per lens, the person sets the direction, Separation of layers battery (astrology vs measured), One loop in code: engine reading said in the lens, why it rests on, answers weighed per lens, "not me" (lens_session.LensSession; SoulEngine.answer(..., weight); understanding_sim.lens_pull_check), Reflection layer (moon phase, moon sign, sun sign; astro.py), Cards and stars in code: Waite-Smith tarot (card per confirmed feeling, reversals only where they fit, three-card weekly spread), elements, modalities, moon sign; the sign beside the data element (traditions.card_for, week_spread, chart, data_element, mirror, population_elements), understanding.AnswerReliability: weighs each answer by how often this person agrees with confident readings (one-person Dawid & Skene), Barnum effect: generic descriptions feel personal to almost everyone, Symbolic lens on prompts (weather, seasons, astrology), chosen by the person (+17 more)

### Community 16 - "Active questions and decision rule"
Cohesion: 0.14
Nodes (26): Active questions, Affect labeling (Lieberman et al., 2007), Class-conditional (per-state) conformal calibration, Conformal prediction set as question options, Clinical skills training: naming emotions (DBT), 05 Active questions, Emotional granularity (Hoemann, Barrett & Quigley, 2021), Just-in-time adaptive intervention (JITAI) framework (+18 more)

### Community 17 - "Engine overview and commands"
Cohesion: 0.13
Nodes (29): Archetypes from a consenting cohort, new people matched after a few days (archetypes.fit, ArchetypeModel.start_engine; future phase, prototype), soulcal archetypes command (future phase, synthetic cohort), soulcal channels command (voice, words, face, body), Concept-to-code map, Conformal set, speak / ask / quiet, daily question budget (SoulEngine.observe); adaptive per-person thresholds (SoulEngine._learn), One-tap "not quite" corrections (SoulEngine.correct), 22 — The engine: code Nightlet can run on its own data, Drift trigger: conformal test martingale (PersonalBaseline._martingale_step) (+21 more)

### Community 18 - "Situation memory and fusion code"
Cohesion: 0.11
Nodes (7): Fusion of face, voice, words and body with missing channels (model.FusionHead); personal head shrunk toward a transparent prior (FusionHead.update), Physiological prior (HR up, HRV down = arousal), learned away per person, context_vector(), feature_vector(), FusionHead, prior_weights(), SituationMemory

### Community 19 - "Enrollment details"
Cohesion: 0.19
Nodes (26): SOUL-Calibrate (original contribution 1): entry calibration, 5-second session anchor, rolling personal baseline, conformal questions, Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin), 02 Enrollment (entry calibration), Ihori et al. 2025 in-context personalization (NTT), Islam & Washington self-supervised personal pre-training, Meta-PerSER (Interspeech 2025), Triantafyllopoulos et al. 2022 speaker enrolment, Baseline per device (+18 more)

### Community 20 - "Clinical practice"
Cohesion: 0.14
Nodes (20): Prompt as clinical alarm (alarm fatigue), 12 — What clinical practice already knows, HeartSteps trial, 26 — When and how the bracelet should pulse, Pulse gates: bracelet worn, no strong movement, at most 3 a day and 90 minutes apart, only in the user's hours (question budget applied to the wrist), 20% of eligible moments held out at random: a micro-randomised trial inside the product, Pulse as an intervention to calm, not a stress notification ('pulses when you need to come back to yourself'; no outcome guaranteed, so measure per person), Bos et al. (2022) early warning signals in bipolar disorder (+12 more)

### Community 21 - "Pulse rhythm code"
Cohesion: 0.16
Nodes (12): Pulse effect: heart-rate and HRV recovery with a pulse minus the person's recovery without one; optional one-tap 'did it help?', Rhythm chosen per person by Thompson sampling on the measured effect (SupportPolicy), Pulse tuning in support.py: slow heartbeat at 80% of the current heart rate, never above 90%; breathing pacer starts at 6/min and learns resonance rate by Thompson sampling over 4.5-7 on a separate random stream, Decision, _Arm, simulate(), Support, SupportConfig (+4 more)

### Community 22 - "Tarot cards per feeling"
Cohesion: 0.10
Nodes (25): A reflective question on every card, the way some therapists use a daily card as a prompt, Five of Cups (sad; also the low state): "what is still standing behind you?", Five of Pentacles (lonely), Five of Wands (frustrated), Four of Cups (flat), Four of Swords (tired), Knight of Swords (restless), Nine of Cups (content) (+17 more)

### Community 23 - "Voice-and-body signatures"
Cohesion: 0.15
Nodes (6): SignatureModel, modes_check(), _reading(), simulate(), build(), test_signature_from_tagged_readings_reads_the_person_and_shows_the_difference()

### Community 24 - "Ideas from prior work"
Cohesion: 0.11
Nodes (19): RinDig (open-source inspiration), RinDig open-source projects (inspiration for docs/14 and docs/17), Diagnostic drift of language, AuditEngine (RinDig), Non-diagnostic language battery, Persona invariance battery, Safety routing battery, Sycophancy battery (+11 more)

### Community 25 - "Evaluation: SOUL-Bench"
Cohesion: 0.12
Nodes (25): Measurement reactivity, Trap: baseline absorbs anomalous days (normalising long stress), Check: questions/day, answer rate, 'none of these' share, per-state coverage, gain per question, No strong emotion without neutral alternative; randomised option order, Claims ledger, 08 Evaluation: SOUL-Bench, Seven evaluation questions (answers needed, baseline gain, questions saved, voice vs words, coverage, drift, proximal calm), Where it may fail: flat voices, same-answer users, rare states (+17 more)

### Community 26 - "Engine demo commands"
Cohesion: 0.20
Nodes (17): When-to-pulse synthetic check: body alone helps 3% of tense moments (51% of pulses at excitement), generic reading 16%, calibrated decision 56-57% at 86-88% precision; learned rhythm 0.41 vs 0.36, Policy comparison: body alone 3% tense helped, generic 16%, calibrated fixed 56%, learned 57% (extra recovery 0.41); turned off 0% / 0% / 2% / 6%, seconds_per_week(), anchors_check(), bench_table(), anchors_demo(), archetypes_demo(), bench() (+9 more)

### Community 27 - "Engine core code"
Cohesion: 0.19
Nodes (9): PersonalBaseline, _only(), _running_average(), _score(), soul_bench(), factors_for(), Reading, test_baseline_removes_a_personal_expression_bias() (+1 more)

### Community 28 - "Archetype and channel checks (code)"
Cohesion: 0.17
Nodes (12): app_use_check(), frontend_check(), _mask(), _score(), sources_check(), channels_demo(), run_stream(), _person() (+4 more)

### Community 29 - "Cold start and reading audit"
Cohesion: 0.13
Nodes (23): Cold start, Cold start: 10-20 labels for the head; head adds 2-8 points between 5 and 40 answers, Checks: gain of voice over words (B4 vs B1), conflict accuracy, per-source ablation, Cold start, Claims ledger (days 1-30), CREMA-D dataset, E1 Person normalisation vs none, E13 Physiological confounders (+15 more)

### Community 30 - "Question budget and when to ask"
Cohesion: 0.18
Nodes (23): Hard daily question budget, Too many questions, Users stop answering (bridge node), Per-state (class-conditional) conformal calibration, Before the interview: synthetic simulation of E1/E2/E3/E4/E9/E19/E20-like experiments, E20 Recurring situations, E3 Simulated active questions, B. Ambiguous vs random question moments (no clear difference) (+15 more)

### Community 31 - "Lenses code (presentation)"
Cohesion: 0.17
Nodes (10): Lenses, goals and sharing in code: one reading in four lenses; goals and sharing that calibrate the engine; direction question and reappraisal before a challenge; weekly overview as score and memory (presentation.configure, present, question, canonical, reappraisal, week_overview; understanding_sim.settings_check), lenses_demo(), configure(), Plan, present(), question(), reappraisal(), Settings (+2 more)

### Community 32 - "Answer reliability"
Cohesion: 0.17
Nodes (10): AnswerReliability, answers_check(), _ar(), lens_pull_check(), load_profiles(), _person_answers(), settings_check(), understanding_check() (+2 more)

### Community 33 - "Enrollment and daily anchor"
Cohesion: 0.20
Nodes (12): Voice enrollment: three fixed sentences a day; later the same sentence read in a clear state becomes the person's signature, Lexical leakage, The 5-second evening anchor is the cheapest, most valuable feedback (3 evenings a week costs 7-12 points), Answered voice notes teach the signature: a voice note the person answers is also stored as a tagged reading (free speech, noisier, no extra effort), Blood pressure: one more body feature if the bracelet measures it; not assumed here, Daily anchor: 5 seconds each evening, sentence read once whatever the mood; removes today's microphone, room and day, 29 — Your voice, your body, your signature: one fixed sentence, three uses, Engine API for signatures: engine.enroll, engine.anchor, engine.tag, Reading(voice_features=...), engine.signature_difference (+4 more)

### Community 34 - "Understanding layer code"
Cohesion: 0.17
Nodes (9): Understanding layer in code: a finer word, the body mirror, a reflective question, a weekly story, a bridge to people; dosed at hard moments; need gate for the bridge (understanding.NeedGate, granularity_index, prompt; understanding_sim.understanding_check on open ESM data), Emotional granularity grows with repeated momentary reporting; measured by granularity_index, The week as a three-card spread drawn from the data: your week, what weighed, what helped you back; advice from the person's own history, never a forecast (week_spread), granularity_index(), NeedGate, prompt(), _person_run(), test_need_gate_and_prompts() (+1 more)

### Community 35 - "Archetype prototype"
Cohesion: 0.17
Nodes (10): First synthetic archetype check: 24 consenting synthetic people of three types (serious face, flat voice, masks with words), 6 weeks, 10 seeds; generic vs pooled vs archetype start, Archetype demo setup: 24 synthetic people (3 types x 8), 4-day label-free signature, 3 archetypes, pooled-head control, up to 1 question a day, 10 seeds, Archetype, ArchetypeModel, fit(), _js(), _kmeans(), _person() (+2 more)

### Community 36 - "Astrology reflection code"
Cohesion: 0.21
Nodes (9): moon_age_days(), moon_longitude(), moon_phase(), moon_sign(), reflection_factors(), sun_sign(), _utc(), chart() (+1 more)

### Community 37 - "Coarse-to-fine simulation"
Cohesion: 0.19
Nodes (9): Coarse-to-fine simulation setup (8 states, 5 seeds x 60 people, 6 situations, 4 readings/day, 28 days), main(), state_from_affect(), coarse_of(), coarse_proba(), evidence_vector(), run(), _threshold() (+1 more)

### Community 38 - "Speech front end and real-voice check"
Cohesion: 0.21
Nodes (12): encode(), encode_emotion2vec(), encode_mfcc(), evaluate(), _head(), load_csv(), main(), _normalise() (+4 more)

### Community 39 - "Four lenses, one reading"
Cohesion: 0.14
Nodes (15): Big Five predicts life outcomes about twice as well as MBTI-style types, Theory of constructed emotion (Barrett): the brain builds an emotion from body signals, context and concepts; the same racing heart can become fear or excitement, Four lenses, one reading: science, feeling, cards, zodiac, Cards lens: Waite-Smith tarot card drawn from the signals, not by chance ('Your card: Nine of Wands (fire): guard up... What are you protecting right now?'); questions light or shadow in the card, figure moving or still, energy flowing or blocked, Feeling lens: words, body and weather images ('something pulling tight, like a storm building'); questions light or heavy, a lot of energy or little, pushing or holding back, Science lens: state with activation, valence and confidence plus the body signal; questions on valence, activation, effect, Zodiac lens: elements and the chart as a mirror, not a forecast ('For a Scorpio, your feelings today are air: stirred up'); questions clear or cloudy sky, element burning or resting, fuel or smoke, Mood Meter: pleasantness-by-energy grid, core of RULER (5,000+ schools) and the Yale How We Feel app (+7 more)

### Community 40 - "Engine fusion code"
Cohesion: 0.13
Nodes (5): Words vs expression: 29 questions, 48% at real masking (masking 9% of readings), EMA, calibrate_thresholds(), _js_bits(), _softmax()

### Community 41 - "Answer loop and personal head"
Cohesion: 0.16
Nodes (16): Signal quality check (HNR, voice detected), Personal head (per-user, on-device), Labels weighted by answer reliability, Shrinkage toward population, Situation memory next to the personal head, GDPR (voice as personal data), User error in labels, Audio quality check gates questions (+8 more)

### Community 42 - "Open speech models"
Cohesion: 0.21
Nodes (17): Audio events (a laugh, a sigh, crying) as a natural next input, CosyVoice (FunAudioLLM): open text-to-speech, the open counterpart for generating speech; only matters for the optional calm voice, not for reading, ElevenLabs Scribe (commercial): speech to text in 90+ languages with non-speech event tags; a cloud reference point (ElevenLabs is best known for generating speech, not reading people), emotion2vec / emotion2vec+: open speech-emotion foundation model, tested across 10 languages; emotion2vec+ gives emotion scores directly; the how-it-is-said channel plus embeddings for a personal head, Handy (MIT, open source): offline speech-to-text app built on Whisper, Parakeet and others incl. SenseVoice; example of on-device transcription to fork, does not generate speech, Open models that understand speech well (speech to text and speech emotion as the front end), Parakeet (NVIDIA): speech to text, offline, Plug-in pipeline: on-device voice note -> speech to text (Whisper/Parakeet/SenseVoice) -> text emotion model -> text probabilities; speech emotion (emotion2vec+/SenseVoice SER) -> voice probabilities; bracelet HR, HRV, skin temperature, movement -> SoulEngine (+9 more)

### Community 43 - "Lens session code"
Cohesion: 0.18
Nodes (4): LensSession, canonical(), compose(), test_lens_session_joins_engine_and_lens()

### Community 44 - "Personal pattern graph and guardrails"
Cohesion: 0.18
Nodes (16): Engine tests (31), incl. loop beats today and no supported moon pattern when none planted, Four factor layers: context, body, expression, reflection, Guardrail: Fisher exact test + Benjamini-Hochberg FDR 10%, Moon links significant on all data but failed correction and replication (no planted effect), Personal pattern graph (factor -> state links per person), Pattern graph written in project-map format (graph/build_map.py), Guardrail: discovery on first half, replication on second half (same direction), Supported vs exploratory links (exploratory never shown as finding) (+8 more)

### Community 45 - "Authorship and contributions"
Cohesion: 0.17
Nodes (14): Transfer of clinical methods (original contribution 4), Emanuele De Bernardis, Lenses, goals and sharing (original contribution 19): one reading in four lenses (science, feeling, cards, zodiac); goal calibrates what is switched on, sharing alone sets the questions; direction question and reappraisal of high-energy tension before a challenge; weekly overview as score and memory, MIT License, Nightlet SOUL layer proposal (first written 21 November 2026), Strong open speech models as the front end, calibration on top (original contribution 16), Reuse of author's prior research (drift, conformal martingales, integer on-device inference, evidence maps), Private cohort pilot (original contribution 3) (+6 more)

### Community 46 - "Analogous systems: sources"
Cohesion: 0.29
Nodes (15): Fitbit Body Response, BCI cross-subject/cross-session transfer learning, 11 — Analogous systems in other fields, Empatica Embrace wearable seizure detection, Fitbit Body Response (Google), Gboard federated learning with differential privacy, Speaker recognition enrollment, Abdel-Ghaffar et al. (2025) Fitbit Body Response (+7 more)

### Community 47 - "Speech front end checks"
Cohesion: 0.20
Nodes (9): All engine state in a small JSON file on the phone, engine/soulcal Python package (numpy only), 28 — Listening well from day one: open speech models as the front end, E31 protocol: leave one speaker out; half of the held-out speaker's clips are the calibration pool, half the test; zero-shot, generic head, + personal baseline (unlabeled), + 2/4/8/16 answers, D. Synthetic check of stronger front ends (x1.5, x2, x3 clarity, personal habits unchanged; 5 seeds x 20 people, weeks 5-6): generic 0.62/0.74/0.82/0.91, with calibration 0.77/0.85/0.90/0.96, gain +0.16/+0.11/+0.08/+0.05, MFCC encoder (no download) as alternative to emotion2vec+, RAVDESS dataset (24 speakers, 8 emotions mapped to the four states), or any CSV of path, speaker, label, load_ravdess() (+1 more)

### Community 48 - "Incongruence and masking"
Cohesion: 0.20
Nodes (12): Incongruence as a reason to ask (original contribution 9), Masking (words vs face or voice), E21 Words vs expression, Empathic prompting (prompt-level incongruence handling), Learning whether the person masks or has a serious face, Dragut et al. (2026) Evaluating multimodal emotion recognition in proactive conversational agents, Hoque & Picard, Acted vs. natural frustration and delight, Section: Recurring situations and incongruence (20, 21) (+4 more)

### Community 49 - "What precise means, eight states"
Cohesion: 0.23
Nodes (12): What 'precise' means, and eight states (original contribution 12), What 'precise' means: agreement with the state the person would choose, per reading and per person (not intensity, mixed states or causes yet), E27 Four vs eight states, 24 — What "precise" means, and what happens with eight states, Eight states on the valence x arousal circumplex (intermediate states; chance 0.125), Experiments E27-E28 (four vs eight agreement and within-one; answers needed per user), Old question rule (ask only when 2-3 plausible) almost never fires with eight states (1.2 questions, 0.324), Eight states need ~50% more answers and ~twice the time (0.90 in 12 days instead of 8 at 2/day) (+4 more)

### Community 50 - "Question budget experiments"
Cohesion: 0.19
Nodes (14): E24 Personalization speed, E25 Burden by preset, E26 Free notes, 23 — How many questions: budget, timing and personalization speed, Harder engine demo check (week 6: 0.63 none, 0.77 1/day, 0.81 2-3/day), Experiments E24-E26 (presets on real users, answer rate/drop-out, notes vs questions), Failed idea: consensus memory made accuracy worse at every error rate (0.910->0.835, 0.818->0.717, 0.675->0.581), Free notes read on the phone into a state (0.639 at 10%, 0.729 at 25% with no questions; replace questions) (+6 more)

### Community 51 - "People who don't know what they feel"
Cohesion: 0.24
Nodes (13): A person who does not know what they feel in code: ask what it is like (pleasant? energy?), body first, weigh answers by reliability (understanding.compose, body_first, AnswerReliability; understanding_sim.answers_check), Alexithymia (low emotional awareness; TAS-20), answers_check simulation on the 462 real profiles: hard quarter vs others, 3 seeds (python -m soulcal understanding), Ask what it is like, not its name: pleasant or unpleasant first (valence), then a lot of energy or little, with 'not sure' always allowed, The body comes first: shared bodily maps of emotions; interoceptive awareness predicts alexithymia; skills-based body-awareness training works best, understanding.body_first(): says what the bracelet and voice show before the question, then "where do you feel it?", understanding.compose(): turns the two easy answers (valence, energy) into the state, Emotion knowledge raises differentiation (short emotion-knowledge intervention; online emotion-word training partial effects, 2024) (+5 more)

### Community 52 - "One reading: signature in the engine"
Cohesion: 0.20
Nodes (9): Demo: today 0.57 vs baseline 0.63 vs engine 0.77 accuracy in week 6; 0.94 when speaking, Engine check (4 seeds x 25 people, two voice notes and one question a day, days 22-42): public approach 0.41 (right when speaking 52%), engine without signature 0.57 (61%), + enrollment and anchor 0.67 (74%), + 3 tagged a week 0.75 (81%), default with answered notes 0.81 (88%); added instead of replacing 0.65 (70%); unsoftened 0.71 (75%, speaks 87%), Engine tests: "the signature feeds the voice channel and is saved", "the signature in the engine beats the generic voice reading", Engine without the signature: generic speech model + body, personal baseline, answers (0.57, right 61% when speaking), The signature wired into SoulEngine as the voice channel (after three neutral readings, a voice note with voice_features is read by the signature), fused with words, face, situation memory and the question budget; decision rule unchanged, Public approach today: generic speech model + population body norms, nothing personal (0.41, right 52% when speaking), The check's generic voice model is weak (raw features); with a strong open model (emotion2vec+) add vs replace must be measured again, and the model's embedding can be the signature's input, The single voice-and-body reading is right about twice as often as the public approach (0.81 vs 0.41) and 88% vs 52% when it speaks (+1 more)

### Community 53 - "Cohort pilot and transfer"
Cohesion: 0.27
Nodes (10): E19 Cohort transfer, A private cohort helps everyone (0.550 -> 0.590 for users never asked), E. Cohort transfer (0.550 -> 0.590 with 50 users; full loop 0.652), Comparison: today -> personal baseline -> cohort answers -> full loop, Control arm: current SOUL readings computed in parallel, never shown, 19 — Private cohort pilot: from today's approach to SOUL-Calibrate, Held-out users never asked (transfer measurement), Limits: synthetic people, signal-only situation recognition, assumed answer error rates (+2 more)

### Community 54 - "Traditions code: cards, elements, mirror"
Cohesion: 0.18
Nodes (7): card_for(), data_element(), mirror(), population_elements(), week_spread(), card(), test_cards_and_stars_as_people_read_them()

### Community 55 - "Personal head and baseline"
Cohesion: 0.23
Nodes (4): PersonalHead, RollingBaseline, test_fixed_baseline_does_not_move(), test_personal_head_falls_back_to_population_without_answers()

### Community 56 - "Signature code and modes"
Cohesion: 0.17
Nodes (9): In code: engine/soulcal/anchors.py (SignatureModel.set_anchor), with enrollment and tagged readings, Signature accuracy week 3 / week 6: light 0.72/0.74, standard 0.75/0.82, fast 0.82/0.86, Voluntary modes: light ~1 min, standard ~1.5 min, fast ~2.5 min a week, Personal voice-and-body signatures from a fixed sentence (synthetic people), Voluntary modes by week (2-6): light 0.73->0.74, standard 0.74->0.82, fast 0.78->0.86; anchor 3 a week 0.65->0.70; time a week light 0.9, standard 1.4, fast 2.5 min, Anchors results: generic 0.44, baseline 0.68, anchor 0.74, tagged 1/2/4 0.80/0.82/0.83; voice only 0.69, body only 0.65, Anchors demo setup: 5 seeds x 40 people, 6 prosodic + 3 body features, enrollment 7 days x 3 neutral readings, tagged readings days 8-21, scored days 22-42, offer_tagged_today() (+1 more)

### Community 57 - "Drift and life change"
Cohesion: 0.24
Nodes (12): Label-free drift trigger (conformal test martingale), Behavioural situation-level drift trigger (repeated corrections), Forgetting: incremental updates without losing the past, Broken guarantee (personal memory changes probabilities), Life change (situation memory), E22 Coverage after personalization, E23 Life change, H. New problems: coverage 0.855 random / 0.881 adaptive conformal / 0.930 ambiguous; one-tap corrections recover life change 0.649 -> 0.711 (+4 more)

### Community 58 - "Conformal speak, ask, quiet"
Cohesion: 0.24
Nodes (7): calibrate(), coverage(), decide(), prediction_sets(), _quantile(), test_decision_rule(), test_prediction_sets_are_never_empty()

### Community 59 - "Real-voice check E31"
Cohesion: 0.36
Nodes (8): Voice-and-body signatures (original contribution 17): one fixed sentence for enrollment, daily anchor and tagged readings; wired into the engine as its voice channel (softened, replacing the generic voice reading, body not counted twice) and into the real-voice check, E31 signature arms on real voice: RAVDESS actors read the same two sentences neutral and in every emotion; neutral clips as enrollment, 1/2/4 clips per state as tagged readings, emotion directions from other speakers; voice only, Not done yet, real data: E31 is written and tested on generated audio, signatures included (RAVDESS actors read the same sentences in every emotion); needs internet to download emotion2vec+ and RAVDESS (realvoice/), realvoice/: E31, the first check on real voice with an open speech-emotion model, realvoice: E31, the first check on real voice, realvoice/tests: the E31 protocol on synthetic features (no download), Output realvoice/results/E31_<encoder>.md: accuracy and balanced accuracy for zero-shot, generic head, + personal baseline, + 2/4/8/16 answers per speaker and the voice signature; leave one speaker out, Voice-signature arms in E31: neutral clips as enrollment, then 1/2/4 tagged clips per state (RAVDESS actors read the same two sentences in every emotion, as in docs/29)

### Community 61 - "Question budget results"
Cohesion: 0.29
Nodes (8): Ambiguous moments beat random moments at every budget (0.92 vs ~0.80 plateau), Same total questions over a longer calibration gives the same result (6 questions in 7/14/28 days -> 0.86), Spreading questions over the day and fast-changing states (8 readings a day), A. Budget per day during a 7-day calibration week (random vs ambiguous vs ambiguous-and-not-yet-known), BUDGET.md — How many questions a day? (results), C. State changes more often: 8 readings a day (0.875 / 0.935), D. Fewer questions over a longer calibration (7d/14d/28d ~0.86), B. Spreading questions over the day (1/day 0.829 vs 0.863; 2/day 0.906 vs 0.910)

### Community 62 - "Autonomy, sharing and user controls"
Cohesion: 0.25
Nodes (7): Question budget is a personalization speed, not a ceiling (~10-12 answers to 0.90 at any budget; 23/11/8/7 days at 0.5/1/2/4 a day), Presets Light / Standard / Fast (0.90 in ~3 weeks / ~11 days / ~8 days), Autonomy as a basic need: technology that supports it supports wellbeing (self-determination theory; Peters, Calvo & Ryan 2018); the person sets the direction with goal, sharing and their own words ("calmer evenings"), A few answers matter most: readings only to a question every other day lifts the reading 0.58 -> 0.68; more questions add little (0.71 at two a day), Peters, Calvo & Ryan (2018) Designing for motivation, engagement and wellbeing in digital experience (Frontiers in Psychology 9), How many questions? The user picks the speed (0.90 after ~10-12 answers; light / standard / fast), User controls: speed, hours, free notes instead of questions

### Community 63 - "E31 protocol tests"
Cohesion: 0.36
Nodes (4): _data(), test_personal_baseline_and_answers_help_when_the_speaker_dominates(), test_signature_from_neutral_and_tagged_clips(), test_zero_shot_scores_are_used_when_given()

### Community 64 - "Four or eight states (code)"
Cohesion: 0.36
Nodes (5): A. One calibration week then 5 test days: 4 vs 8 states, old rule vs wide questions, STATES.md — Four states or eight? (results), main(), speed(), week()

### Community 65 - "Engine command line"
Cohesion: 0.33
Nodes (7): The soulcal engine (original contribution 10), soulcal anchors command: voice-and-body signatures, alone and inside the engine, soulcal command line: pytest (31 tests), bench, demo, run (--birth-date), archetypes, support, channels, haptics, anchors, understanding, lenses, soulcal — the SOUL-Calibrate engine (engine README), Voice-and-body signatures API: engine.enroll(x), engine.anchor(x), engine.tag('tense', x), then Reading(..., voice_features=x); the signature becomes the engine's voice channel, soulcal: decision and personalization layer on any face, voice and text emotion model plus bracelet signals (baseline, fusion, conformal speak/ask/quiet, memory, corrections, disagreement, pattern graph), soulcal understanding command: the understanding layer, people from open ESM data

### Community 66 - "Pattern graph export"
Cohesion: 0.38
Nodes (4): Link, report(), to_graph(), write()

### Community 67 - "Selection bias"
Cohesion: 0.67
Nodes (3): 5-10% of questions at random ordinary moments (selection bias), Selection bias (questions only at anomalous moments), E12 Selection bias

## Knowledge Gaps
- **52 isolated node(s):** `soulcal`, `Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin)`, `Rolling baseline recovers after step change (0.581 vs 0.584; fixed 0.541)`, `Baseline per device`, `Persona invariance battery` (+47 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 245 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `30 · The understanding layer` connect `Understanding layer concept` to `Enrollment and daily anchor`, `Understanding layer code`, `Cohort pilot and archetype path`, `Analogous systems`, `Understanding results`, `Personal pattern graph and guardrails`, `Risks, traps and cold start`, `Authorship and contributions`, `Symbolic lenses and the reflection guardrails`, `Active questions and decision rule`, `README: voice, vibration and the loop`, `People who don't know what they feel`, `Clinical practice`, `Cold start and reading audit`?**
  _High betweenness centrality (0.088) - this node is a cross-community bridge._
- **Are the 14 inferred relationships involving `SoulEngine` (e.g. with `soulcal: decision and personalization layer on any face, voice and text emotion model plus bracelet signals (baseline, fusion, conformal speak/ask/quiet, memory, corrections, disagreement, pattern graph)` and `ArchetypeModel`) actually correct?**
  _`SoulEngine` has 14 INFERRED edges - model-reasoned connections that need verification._
- **What connects `soulcal`, `Valence/arousal sliders (Russell's Affect Grid, Self-Assessment Manikin)`, `Rolling baseline recovers after step change (0.581 vs 0.584; fixed 0.541)` to the rest of the system?**
  _52 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Voice, vibration and the pulse` be split into smaller, more focused modules?**
  _Cohesion score 0.05157894736842105 - nodes in this community are weakly interconnected._
- **Why does `27 — Voice and vibration: what each is for, and how to integrate them` connect `Voice, vibration and the pulse` to `Enrollment and daily anchor`, `Recurring situations and question budget`, `README: voice, vibration and the loop`, `Risks, traps and cold start`, `Authorship and contributions`, `Problem and evidence`, `Speech front end checks`, `Engine overview and commands`, `Analogous systems: sources`, `Clinical practice`, `Pulse rhythm code`, `Archetype and channel checks (code)`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Should `User control and situations` be split into smaller, more focused modules?**
  _Cohesion score 0.09090909090909091 - nodes in this community are weakly interconnected._
- **Why does `SoulEngine` connect `Signature checks (code)` to `Enrollment and daily anchor`, `Engine command line`, `Archetype prototype`, `Engine input and run`, `Engine fusion code`, `Open speech models`, `Lens session code`, `README: voice, vibration and the loop`, `Fusion head and channel trust`, `Symbolic lenses and the reflection guardrails`, `Engine overview and commands`, `Situation memory and fusion code`, `One reading: signature in the engine`, `Pulse rhythm code`, `Voice-and-body signatures`, `Engine core code`, `Archetype and channel checks (code)`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._