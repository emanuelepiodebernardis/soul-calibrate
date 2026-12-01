# E69: the voice channel in PyTorch (synthetic)

Synthetic voices (realvoice/voicehead/data.py): RAVDESS layout, a speaker offset larger than the emotion signal, flat voices and personal mixing of states, a nonlinear map to 768 numbers. Not evidence about real voices.

Speakers: 24, leave one speaker out; test clips never used for training, baseline or answers.

## Reading a clip, and honest probabilities

| Setting | Accuracy | Balanced | Log-loss | Brier | ECE |
| --- | --- | --- | --- | --- | --- |
| E31 sklearn: generic | 0.533 | 0.526 | 3.513 | 0.825 | 0.400 |
| E31 sklearn: + personal baseline | 0.847 | 0.854 | 0.642 | 0.252 | 0.128 |
| PyTorch: generic | 0.535 | 0.549 | 1.110 | 0.603 | 0.231 |
| PyTorch: + personal baseline, uncalibrated | 0.888 | 0.896 | 0.349 | 0.181 | 0.125 |
| PyTorch: + personal baseline | 0.888 | 0.896 | 0.309 | 0.169 | 0.096 |
| E31 sklearn: + 2 answers (refit) | 0.849 | 0.850 | 0.627 | 0.248 | 0.126 |
| PyTorch: + 2 answers (bias adapter) | 0.887 | 0.894 | 0.308 | 0.167 | 0.092 |
| PyTorch: + 2 answers (affine adapter) | 0.883 | 0.890 | 0.319 | 0.173 | 0.099 |
| PyTorch: + 2 answers (lora adapter) | 0.885 | 0.892 | 0.316 | 0.171 | 0.099 |
| PyTorch: + 2 answers (auto adapter) | 0.887 | 0.894 | 0.308 | 0.167 | 0.092 |
| E31 sklearn: + 4 answers (refit) | 0.847 | 0.854 | 0.611 | 0.245 | 0.121 |
| PyTorch: + 4 answers (bias adapter) | 0.883 | 0.891 | 0.314 | 0.171 | 0.092 |
| PyTorch: + 4 answers (affine adapter) | 0.886 | 0.894 | 0.315 | 0.171 | 0.091 |
| PyTorch: + 4 answers (lora adapter) | 0.886 | 0.894 | 0.313 | 0.170 | 0.090 |
| PyTorch: + 4 answers (auto adapter) | 0.883 | 0.891 | 0.314 | 0.171 | 0.092 |
| E31 sklearn: + 8 answers (refit) | 0.840 | 0.848 | 0.588 | 0.240 | 0.127 |
| PyTorch: + 8 answers (bias adapter) | 0.888 | 0.893 | 0.310 | 0.169 | 0.095 |
| PyTorch: + 8 answers (affine adapter) | 0.876 | 0.884 | 0.325 | 0.180 | 0.099 |
| PyTorch: + 8 answers (lora adapter) | 0.878 | 0.886 | 0.322 | 0.179 | 0.097 |
| PyTorch: + 8 answers (auto adapter) | 0.878 | 0.884 | 0.321 | 0.178 | 0.099 |
| E31 sklearn: + 16 answers (refit) | 0.847 | 0.857 | 0.560 | 0.229 | 0.127 |
| PyTorch: + 16 answers (bias adapter) | 0.890 | 0.897 | 0.302 | 0.165 | 0.096 |
| PyTorch: + 16 answers (affine adapter) | 0.883 | 0.891 | 0.317 | 0.174 | 0.096 |
| PyTorch: + 16 answers (lora adapter) | 0.889 | 0.894 | 0.307 | 0.168 | 0.098 |
| PyTorch: + 16 answers (auto adapter) | 0.889 | 0.893 | 0.305 | 0.166 | 0.096 |

## Inside the engine (voice channel only; learns on half the test clips, scored on the other half)

| Voice input | Right when speaking | Speaks | Asks |
| --- | --- | --- | --- |
| E31 sklearn probabilities | 0.824 | 0.81 | 0.10 |
| PyTorch probabilities | 0.943 | 0.72 | 0.10 |
| PyTorch + signature replacing the voice (docs/29 default) | 0.692 | 0.80 | 0.06 |
| PyTorch + signature added at 0.25 (VoiceReader.engine_config) | 0.937 | 0.75 | 0.11 |
| PyTorch + 16 answers (auto adapter) + signature at 0.25 | 0.970 | 0.71 | 0.10 |

## Personal adapters kept (share of speakers where the k-fold guard accepted the adapter)

| Level | 2 answers | 4 answers | 8 answers | 16 answers |
| --- | --- | --- | --- | --- |
| bias | 17% | 17% | 17% | 17% |
| affine | 17% | 25% | 12% | 25% |
| lora | 17% | 25% | 12% | 29% |
| auto | 17% | 17% | 21% | 38% |

## On the phone

* head: 197,639 parameters, 789 KB as TorchScript, 194 KB with int8 weights; 0.07 ms per clip on one CPU thread (input 768, hidden 256)
* training the shared head: 5.5 s per fold on CPU (6 epochs with early stopping); temperature 0.67
* personal fine-tuning, including the k-fold guard: bias 304 ms, affine 430 ms, lora 562 ms, auto 732 ms
* stored per person: 4 numbers (bias), 16 (affine), 1,040 (LoRA rank 4), plus the baseline (two vectors the size of the embedding)
