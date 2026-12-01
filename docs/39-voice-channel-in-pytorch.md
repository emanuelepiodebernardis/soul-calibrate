# 39. The voice channel in PyTorch

Author: Emanuele De Bernardis · Module: Speech front end · Extends: [[28-speech-front-end]], [[29-voice-signatures]],
[[22-engine]], [[38-one-loop-from-inputs-to-outputs]] · Code: `realvoice/voicehead/`, `realvoice/e69_voicehead.py`,
`SoulEngine.set_signature_population` · Experiments: E69, E70

## 1. What the voice channel has to do

Docs 28 and 29 set the level, and the knowledge graph shows where voice enters the engine: through exactly two
fields of a reading, `Reading.voice` (probabilities over the four states) and `Reading.voice_features` (the point
the person's voice signature reads). Everything after that, from fusion with words, face and body to the decision
to speak, ask or stay quiet, is the engine's. So the voice model has five jobs:

| Job | Why | Where it is checked |
| --- | --- | --- |
| read the four states from a voice note | the input of the voice channel | accuracy, balanced accuracy |
| give **honest** probabilities | the engine speaks when it is sure and asks when it is not (docs/22); an overconfident voice makes it speak wrongly | log-loss, Brier, calibration error, and *right when speaking* inside the engine |
| learn **this person** from a few answers | habits belong to the person, not to the model (docs/28, part D) | k = 2, 4, 8, 16 answers |
| give the signature its space | docs/29: enrollment, anchor, tagged readings | the engine with the signature |
| run on the phone, and keep the person's part small | privacy, and the app's promise | size, milliseconds, numbers stored per person |

Before this document, E31 did the first job with a scikit-learn logistic regression on a frozen emotion2vec+
embedding and the signature with a separate linear discriminant. Nothing produced the two fields the engine reads,
nothing calibrated the probabilities, and the engine had no way to receive the signature's population directions
for a voice model's space. With a 3-dimensional signature it started from zero.

## 2. What was built

`realvoice/voicehead/` (PyTorch; the engine itself stays NumPy):

* **The head** (`model.py`): frozen speech embedding, then standardisation, then either a small network (768 → 256 →
  3) or the linear head, then logits. The 3 numbers are the logits themselves in a fixed orthonormal basis: four
  states have three degrees of freedom, so nothing is lost. The same 3 numbers are the classifier's input and the
  signature's space.
* **The linear head is exactly E31's.** It is trained as a multinomial logistic regression (convex, full batch,
  L-BFGS, the same L2 as scikit-learn's `C = 1`). On the waveform benchmark it reproduces scikit-learn's accuracy to
  the clip (0.8715 and 0.8715). This is the check that the two implementations are at the same level.
* **Choosing the head** (`train.py`): the network and the linear head are both trained on three folds of speakers.
  Each gets its own temperature on the clips it did not see, and the one with the lower calibrated log-loss is kept.
  Then it is retrained on every speaker for the chosen number of epochs. The network has to earn its place: it is
  never preferred just because it is bigger. Below 16 speakers or 128 input numbers it is not tried at all.
* **Temperature**: one number, fitted on out-of-fold clips and bounded (0.5–5). Below 100 held-out clips it is not
  fitted.
* **Personal adapters**: a few numbers per person, trained on the phone from their answers. The shared head is
  never touched.
  * *bias*: 4 numbers;
  * *affine* in the signature space: 16 numbers;
  * *LoRA* with a fixed down-projection: 1,040 numbers.

  *auto* tries only what the number of answers can support (bias from 2 answers, affine from 8, LoRA from 16). An
  adapter is kept only if it lowers the log-loss on answers it did not train on, at the lower end of the
  uncertainty across folds.
* **The reader** (`reader.py`), the object the app calls:
  * `enroll` keeps a running personal baseline, with no labels;
  * `read` returns `voice` and `voice_features`;
  * `answer` and `adapt` personalise;
  * `save` writes the shared head as TorchScript and the person as a small JSON file;
  * `engine_config()` sets how the engine should take this channel (below).
* **The engine** gains `set_signature_population`: the signature in the voice model's space starts from that
  model's population directions instead of from zero.
* **Fine-tuning the speech model itself** (`backbone.py`, E70): it unfreezes the top layers of a wav2vec 2.0,
  HuBERT or WavLM encoder, with layer-wise learning-rate decay, attention pooling and augmentation that keeps the
  feeling. It is done once, on many speakers, never for one person. It is tested here on a small encoder; the real
  run needs recordings and ideally a GPU.

## 3. What the benchmarks show

E69 uses the protocol of E31: leave one speaker out, half of the held-out speaker's clips for the baseline,
enrollment and answers, half for the test. Both heads are scored on the same clips. Here the data are synthetic,
because the recordings and models cannot be downloaded in this workspace. The real run is one command (section 5).

**A. Rich embeddings, many speakers** (768 numbers per clip as emotion2vec+ base, 24 speakers in the RAVDESS
layout, a speaker offset larger than the feeling, flat voices and personal mixing of states; [`E69_synthetic.md`](../realvoice/synthetic_results/E69_synthetic.md)):

| Voice head | Accuracy | Balanced | Log-loss | Calibration error |
| --- | --- | --- | --- | --- |
| E31 scikit-learn, + personal baseline | 0.847 | 0.854 | 0.64 | 0.128 |
| PyTorch, + personal baseline | 0.888 | 0.896 | 0.31 | 0.096 |
| E31 scikit-learn, + 16 answers (whole head refit) | 0.847 | 0.857 | 0.56 | 0.127 |
| PyTorch, + 16 answers (auto adapter on the phone) | 0.889 | 0.893 | 0.30 | 0.096 |

| Inside the engine, voice only | Right when speaking | Speaks | Asks |
| --- | --- | --- | --- |
| E31 sklearn probabilities | 0.82 | 0.81 | 0.10 |
| PyTorch probabilities | 0.94 | 0.72 | 0.10 |
| PyTorch + signature replacing the voice (docs/29 default) | 0.69 | 0.80 | 0.06 |
| PyTorch + signature added at 0.25 (VoiceReader.engine_config) | 0.94 | 0.75 | 0.11 |
| PyTorch + 16 answers (auto adapter) + signature at 0.25 | 0.97 | 0.71 | 0.10 |

**B. From waveforms, few speakers** (synthetic waveforms, 40 MFCCs, 12 speakers; [`E69_synthetic_audio.md`](../realvoice/synthetic_results/E69_synthetic_audio.md)):

| Voice head | Accuracy | Balanced | Log-loss | Calibration error |
| --- | --- | --- | --- | --- |
| E31 scikit-learn, + personal baseline | 0.872 | 0.873 | 0.42 | 0.112 |
| PyTorch, + personal baseline | 0.872 | 0.873 | 0.41 | 0.177 |
| E31 scikit-learn, + 16 answers (whole head refit) | 0.955 | 0.964 | 0.14 | 0.058 |
| PyTorch, + 16 answers (auto adapter on the phone) | 0.917 | 0.921 | 0.29 | 0.137 |

| Inside the engine, voice only | Right when speaking | Speaks | Asks |
| --- | --- | --- | --- |
| E31 sklearn probabilities | 0.90 | 0.78 | 0.11 |
| PyTorch probabilities | 0.91 | 0.53 | 0.15 |
| PyTorch + signature replacing the voice (docs/29 default) | 0.79 | 0.15 | 0.17 |
| PyTorch + signature added at 0.25 (VoiceReader.engine_config) | 0.89 | 0.58 | 0.15 |
| PyTorch + 16 answers (auto adapter) + signature at 0.25 | 0.90 | 0.73 | 0.12 |

What this says:

* **On rich embeddings the PyTorch head is the better voice channel**, and the reason is not only accuracy
  (0.888 against 0.847). Its probabilities are honest: log-loss is halved. Inside the engine that is what matters:
  with the same question rate, the engine is right 94% of the time when it speaks instead of 82%, and 97% with the
  person's answers.
* **On small inputs with few speakers the linear head is the right one, and PyTorch is then E31's head.** It
  reproduces E31's accuracy exactly (0.872) with a slightly better log-loss. Below 16 speakers or 128 input numbers
  the network is not even tried. Choosing between network and linear on 11 speakers was noisy, and an earlier
  version that tried lost 3.5 points.
* **The person's answers help most where the shared head knows least.** On the waveforms, 16 answers lift the
  adapter from 0.872 to 0.917; on the rich embeddings the personal baseline had already done most of the work.
  Re-training the whole head with the person's answers (E31's refit) reaches 0.955 on the waveforms, but only by
  retraining the shared model per person with everyone's data, centrally. The adapters stay on the phone and change
  nothing for anyone else.
* **The guard matters.** With the average gain alone, adapters trained on 2 or 8 answers were kept and then made
  things worse. Requiring the gain to hold at the lower end of its uncertainty fixed most of it. Mostly the
  adapters are refused, which is the point: the person keeps the generic reading until their answers clearly say
  otherwise.
* **The signature must not replace a voice head that already knows the person.** Docs 29 designed it to replace a
  *generic* voice reading. On top of the PyTorch head, replacing it dropped *right when speaking* to 0.69 and 0.79.
  Added at a quarter weight it is neutral. `VoiceReader.engine_config()` sets this, and the engine now receives the
  signature's population directions from the voice model.
* **Calibration is not free with few speakers.** On the waveforms the temperature from out-of-fold clips improved
  log-loss but not the calibration error. With 12 speakers there is little to fit it on, so the real run should
  report both.
* **On the phone**: the network head is 197,639 parameters, about 790 KB (194 KB with int8 weights), and 0.07 ms per
  clip on one CPU thread. The speech encoder is the cost, not the head. Fine-tuning a person's adapter, guard
  included, takes under a second on a laptop CPU.

The numbers come from synthetic voices built to have the real problem's properties. They show that the code does
what it should and where each choice pays off. Only the real run says how much.

## 4. Why not fine-tune the whole speech model for each person

* **No data:** a person gives tens of answers, not thousands; the encoder has 95 million parameters.
* **Privacy:** fine-tuning the encoder on someone's voice puts their voice into a shared model.
* **Not needed:** what is personal (pitch, habits, masking) is removed by the baseline and learnt by the adapter.

The encoder may still be fine-tuned *once*, on many speakers, if the team has recordings that look like Nightlet's
users (everyday speech rather than actors). E70 measures whether that beats the frozen encoder.

## 5. Run it on real voice

```powershell
pip install -r realvoice/requirements.txt
# RAVDESS speech: Zenodo record 1188976, "Audio_Speech_Actors_01-24.zip", unzipped to data\RAVDESS
python realvoice\e69_voicehead.py --data data\RAVDESS --encoder emotion2vec --out realvoice\results --seeds 3
python realvoice\e69_voicehead.py --data data\RAVDESS --encoder mfcc --out realvoice\results --seeds 3
python realvoice\e69_voicehead.py --data data\RAVDESS --backbone facebook/wav2vec2-base --out realvoice\results
python -m pytest -q realvoice\tests
```

The emotion2vec features are cached by E31's encoder, so E31 and E69 run on the same numbers.

## 6. Experiments

| # | Question | How | Pass | Would prove it wrong |
| --- | --- | --- | --- | --- |
| E69 | Does the PyTorch voice channel beat E31's, inside the engine? | the commands above, RAVDESS and then everyday speech | higher right-when-speaking at the same or lower question rate; lower log-loss | the linear head of E31 is as good on real embeddings |
| E70 | Does fine-tuning the top of the speech model beat the frozen encoder? | `--backbone`, leave speakers out | higher balanced accuracy on unseen speakers, calibrated | the frozen encoder with the head is as good |
