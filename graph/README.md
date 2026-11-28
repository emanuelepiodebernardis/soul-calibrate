# Knowledge graph of the project

Built with [Graphify](https://pypi.org/project/graphifyy/) from `docs/`, `README.md`, `AUTHORS.md`, the
simulation code and results in `sim/`, and the engine in `engine/soulcal/` with its demo reports.

| File | What it is |
| --- | --- |
| `overview.png` | one picture of the areas and how they connect (in the main README): every area with its two strongest links, plus the strongest overall; rebuilt by `build_overview.py` |
| `map.html` | interactive map: open it in any browser, works offline |
| `GRAPH_REPORT.md` | most connected concepts, surprising links, weakly connected nodes (possible gaps), suggested questions |
| `graph.json` | the graph data (nodes, links, communities) |
| `build_map.py` | rebuilds `map.html` from `graph.json` with a precomputed layout |

At the last build (round 13): 1574 nodes, 4767 links, 73 communities (69 with three or more nodes), from 53 documents
and 50 code files: the docs, the simulation and the `soulcal` engine.

## What the graph found

Built thirteen times while the project grew; each round pointed at the next fix.

| Round | What the graph showed | What was done |
| --- | --- | --- |
| 1 (docs + simulation) | Active questions are the bridge between most areas; 23 isolated nodes (audio quality check, sliders, enrollment studies) | Answer rate became the first metric; E11–E14 added for the weak risks |
| 2 (+ recurring situations, incongruence) | "Situation stability" formed an island; the situation memory and the personal head were two separate clusters; incongruence was linked to the literature but not to fusion | Life-change and coverage experiments (docs/20), the population → head → memory order (docs/06), fusion linked to docs/21; new risks in docs/10 and E22–E23 |
| 3 (+ the engine) | The decision rule (speak / ask / quiet) and the engine are now the backbone, and SOUL-Bench is the bridge between evidence, risks, consent and regulation; 20+ concepts are linked to the code that implements them | SOUL-Bench ladder and quality gate implemented in `engine/soulcal` |
| 4 (+ question budget, eight states, coarse to fine) | The open question of docs/24 (start with the main states?) is answered by docs/25; the glucose-monitor analogy (docs/11) stops being an island and joins cohort transfer (E19) and the private pilot through archetypes; but the level of detail per reading and archetypes existed only in the simulation, linked to the engine by nothing but numpy | `engine/soulcal/detail.py` and a prototype `engine/soulcal/archetypes.py` with its own check |
| 5 (+ detail and archetype code) | Archetypes now connect to the engine, the personal baseline and the incongruence score; the check found that one head pooled over the cohort gives the gain and archetypes add nothing on top, so the pilot plan changed (pooled cohort first). New gaps: everything is still synthetic (E31, a first check on real voice, has no code yet); "when the bracelet should pulse" is in the README but not in code; the fits-no-archetype check is weak (it matched 88% of a type it never saw) | E31 added; the next code is the real-voice experiment |
| 6 (+ when and how the bracelet pulses) | docs/26 becomes one of the most connected documents (37 links), touching 12 areas: the decision rule, the question budget, clinical practice (HRV biofeedback, alarm fatigue, micro-randomised trials), the problem (the body says how much, not which way), fusion and the cohort pilot; HRV biofeedback, on paper since round 1, is now linked to code; 41 communities merge into 27, because the pulse is where the reading, the budget and the evaluation meet. New gaps: the support policy sits next to the engine (they share only the reading); the effect of a pulse is assumed until the cohort measures it (E32); no support is defined for "low" | `engine/soulcal/support.py`, E32 |
| 7 (+ voice and vibration) | docs/27 becomes the fourth most connected document (51 links, 15 areas), joining fusion, situation memory, clinical practice, the pulse and the products that calm with vibration; it answers two open questions: what the voice is for when the bracelet is always on (voice moments teach body-only moments) and how the pulse should be tuned (live heart rate, resonance breathing). The voice check-in existed only in the simulation, so it moved into the support policy (`invite`). New gaps: every effect of the pulse is assumed until E32–E34; whether invitations feel intrusive (E33); real voice (E31) | `SupportPolicy.decide` → `invite`, E33–E34 |
| 8 (+ speech front end) | docs/28 links 11 areas (32 links); E31, open since round 5, now has code (`realvoice/`) linked to the evidence that the speaker dominates the voice, to SOUL-Bench and to the voice channel of the engine. New gaps: the real-voice check runs beside the engine (embeddings and a linear head), not through it; the next step is to feed emotion2vec+ scores into the engine's voice channel on real recordings | `realvoice/e31_real_voice.py`, `channels_sim.frontend_check` |
| 9 (+ voice-and-body signatures) | docs/29 links 12 areas (37 links) and turns the enrollment sentences and the 5-second session anchor, on paper since round 1, into code, joined with tagged readings in one area; voluntary modes connect it to the question budget. New gaps: the signature model sits beside the engine (its probabilities still have to be passed into the voice channel), and the real-voice check (E31) does not yet use signatures: emotion2vec+ features are the natural input | `anchors.SignatureModel`, `anchors.MODES`, E35–E36 |
| 10 (+ one reading: the signature in the engine) | Both round-9 gaps closed: `SoulEngine.enroll`, `anchor` and `tag` and the engine check sit with the signature code, `_use_signature` joins the engine's personal baseline, and docs/29 now has 100 links into 20 areas (from 37 into 12), so the signature is no longer beside the engine but one of its bridges. E31's signature arms tie the real-voice check to the fixed-sentence protocol. Still open: everything is synthetic; with a strong speech model, whether the signature should replace or add to the generic voice reading has to be measured again | `SoulEngine.enroll/anchor/tag`, `Reading.voice_features`, `anchors_sim.engine_check`, E31 signature arms |
| 11 (+ understanding yourself) | docs/30 links 19 areas (196 links). The understanding layer splits into four areas: the concept (from the conversation with Nightlet's founder), its code (`NeedGate`, `prompt`), its results on 462 real people, and a new area for people who do not know what they feel, joined to the evidence on emotional granularity and to the risks of cold start. Answer reliability sits next to SOUL-Bench and the engine core: answers are now weighed by how much each person's answers can be trusted, not taken as truth. Still open: all effects are simulated on real profiles; the reading gains only 4-5 points, so the value is in better answers and in the person, to be measured in E37–E43 | `understanding.py`, `understanding_sim.py`, `AnswerReliability`, `compose`, `body_first`, E37–E43 |
| 12 (+ lenses, goals and sharing) | docs/31 links 15 areas (151 links). Two new areas: the four lenses, joined to the understanding layer, to people who do not know what they feel and to the risks (a lens must never predict); and the evidence on anxiety or excitement (athletes, reappraisal, constructed emotion), joined to the understanding results. The lens code sits with the engine's commands. Still open: no lens has been tried on people; reappraisal effects are small (d = 0.23) and must be measured (E44–E46) | `presentation.py`, `settings_check`, E44–E46 |
| 13 (+ cards and stars as people read them, one loop, who decides) | docs/31 links 25 areas (305 links, from 151 into 15). The symbolic lenses merge with the reflection layer that was there from the start (`astro.py`, "the reflection layer never feeds the reading", the separation battery, the Barnum effect, answer reliability): astrology was already a guarded mirror, now it also says the reading. Sharing merges with the question-budget presets and user controls into one area, autonomy. The tarot cards join the understanding results and the people who do not know what they feel; the lens-session code joins the signature and engine-input code, the traditions code joins the astrology code. Two areas split out of the old ones (cold start and reading audit; drift and life change). Still open: the pull of a symbolic lens on answers, the mirror and the "why" must be measured on people (E47, E48) | `traditions.py`, `lens_session.py`, `SoulEngine.answer(weight)`, `lens_pull_check`, E47–E48 |

Still only on paper (no code yet): the enrollment and anchor screens in the app (their logic is in `anchors.py`), the reading audit batteries, the
private cohort pilot, the measured effect and tuning of the pulse (E32, E34), voice check-ins on real people
(E33), signatures on real people (E35, E36), the understanding layer, the scaffolded questions, the lenses, the mirror and the explanations on real people (E37–E48), the micro-randomised trials, and running the real-voice check (E31,
ready in `realvoice/`). Most need real users or Nightlet's app; E31 only needs public speech data and a GPU.

## Rebuild

```bash
pip install graphifyy networkx
graphify install            # registers the /graphify skill for your coding agent
# in the agent, from the repository root:
/graphify . --update
python graph/build_map.py graphify-out/graph.json graph/map.html
```
