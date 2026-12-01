# E69: the voice channel in PyTorch (synthetic_audio)

Synthetic waveforms (realvoice/voicehead/data.py: pitch, loudness and syllable rate per state, a personal pitch and pace per speaker), 40 MFCCs mean and spread, as E31's mfcc encoder. Not evidence about real voices.

Speakers: 12, leave one speaker out; test clips never used for training, baseline or answers.

## Reading a clip, and honest probabilities

| Setting | Accuracy | Balanced | Log-loss | Brier | ECE |
| --- | --- | --- | --- | --- | --- |
| E31 sklearn: generic | 0.771 | 0.760 | 0.780 | 0.365 | 0.184 |
| E31 sklearn: + personal baseline | 0.872 | 0.873 | 0.422 | 0.208 | 0.112 |
| PyTorch: generic | 0.767 | 0.753 | 0.691 | 0.394 | 0.286 |
| PyTorch: + personal baseline, uncalibrated | 0.872 | 0.873 | 0.425 | 0.209 | 0.115 |
| PyTorch: + personal baseline | 0.872 | 0.873 | 0.406 | 0.222 | 0.177 |
| E31 sklearn: + 2 answers (refit) | 0.889 | 0.895 | 0.383 | 0.174 | 0.105 |
| PyTorch: + 2 answers (bias adapter) | 0.872 | 0.873 | 0.406 | 0.221 | 0.176 |
| PyTorch: + 2 answers (affine adapter) | 0.792 | 0.818 | 0.518 | 0.300 | 0.203 |
| PyTorch: + 2 answers (lora adapter) | 0.795 | 0.817 | 0.506 | 0.303 | 0.207 |
| PyTorch: + 2 answers (auto adapter) | 0.872 | 0.873 | 0.406 | 0.221 | 0.176 |
| E31 sklearn: + 4 answers (refit) | 0.896 | 0.904 | 0.381 | 0.168 | 0.099 |
| PyTorch: + 4 answers (bias adapter) | 0.868 | 0.869 | 0.403 | 0.219 | 0.173 |
| PyTorch: + 4 answers (affine adapter) | 0.861 | 0.872 | 0.452 | 0.247 | 0.205 |
| PyTorch: + 4 answers (lora adapter) | 0.861 | 0.872 | 0.454 | 0.244 | 0.199 |
| PyTorch: + 4 answers (auto adapter) | 0.868 | 0.869 | 0.403 | 0.219 | 0.173 |
| E31 sklearn: + 8 answers (refit) | 0.927 | 0.942 | 0.252 | 0.124 | 0.080 |
| PyTorch: + 8 answers (bias adapter) | 0.872 | 0.873 | 0.406 | 0.222 | 0.177 |
| PyTorch: + 8 answers (affine adapter) | 0.816 | 0.833 | 0.502 | 0.281 | 0.193 |
| PyTorch: + 8 answers (lora adapter) | 0.833 | 0.848 | 0.482 | 0.270 | 0.188 |
| PyTorch: + 8 answers (auto adapter) | 0.816 | 0.833 | 0.502 | 0.281 | 0.193 |
| E31 sklearn: + 16 answers (refit) | 0.955 | 0.964 | 0.143 | 0.076 | 0.058 |
| PyTorch: + 16 answers (bias adapter) | 0.865 | 0.866 | 0.406 | 0.222 | 0.181 |
| PyTorch: + 16 answers (affine adapter) | 0.906 | 0.908 | 0.320 | 0.170 | 0.146 |
| PyTorch: + 16 answers (lora adapter) | 0.920 | 0.924 | 0.282 | 0.144 | 0.131 |
| PyTorch: + 16 answers (auto adapter) | 0.917 | 0.921 | 0.286 | 0.146 | 0.137 |

## Inside the engine (voice channel only; learns on half the test clips, scored on the other half)

| Voice input | Right when speaking | Speaks | Asks |
| --- | --- | --- | --- |
| E31 sklearn probabilities | 0.897 | 0.78 | 0.11 |
| PyTorch probabilities | 0.911 | 0.53 | 0.15 |
| PyTorch + signature replacing the voice (docs/29 default) | 0.785 | 0.15 | 0.17 |
| PyTorch + signature added at 0.25 (VoiceReader.engine_config) | 0.887 | 0.58 | 0.15 |
| PyTorch + 16 answers (auto adapter) + signature at 0.25 | 0.896 | 0.73 | 0.12 |

## Personal adapters kept (share of speakers where the k-fold guard accepted the adapter)

| Level | 2 answers | 4 answers | 8 answers | 16 answers |
| --- | --- | --- | --- | --- |
| bias | 8% | 17% | 0% | 33% |
| affine | 42% | 33% | 58% | 67% |
| lora | 33% | 33% | 58% | 67% |
| auto | 8% | 17% | 58% | 92% |

## On the phone

* head: 21,511 parameters, 96 KB as TorchScript, 22 KB with int8 weights; 0.03 ms per clip on one CPU thread (input 80, hidden 256)
* training the shared head: 0.3 s per fold on CPU (300 epochs with early stopping); temperature 2.70
* personal fine-tuning, including the k-fold guard: bias 194 ms, affine 349 ms, lora 439 ms, auto 547 ms
* stored per person: 4 numbers (bias), 16 (affine), 1,040 (LoRA rank 4), plus the baseline (two vectors the size of the embedding)
