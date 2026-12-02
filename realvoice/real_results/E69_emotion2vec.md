# E69: the voice channel in PyTorch (emotion2vec)

Real recordings, encoder emotion2vec (emotion2vec/emotion2vec_plus_base)

Speakers: 24, leave one speaker out; test clips never used for training, baseline or answers.

## Reading a clip, and honest probabilities

| Setting | Accuracy | Balanced | Log-loss | Brier | ECE |
| --- | --- | --- | --- | --- | --- |
| E31 sklearn: generic | 0.933 | 0.928 | 0.317 | 0.111 | 0.067 |
| E31 sklearn: + personal baseline | 0.951 | 0.944 | 0.272 | 0.082 | 0.045 |
| PyTorch: generic | 0.939 | 0.939 | 0.231 | 0.101 | 0.081 |
| PyTorch: + personal baseline, uncalibrated | 0.949 | 0.951 | 0.219 | 0.091 | 0.090 |
| PyTorch: + personal baseline | 0.949 | 0.951 | 0.199 | 0.085 | 0.064 |
| E31 sklearn: + 2 answers (refit) | 0.949 | 0.942 | 0.270 | 0.084 | 0.046 |
| PyTorch: + 2 answers (bias adapter) | 0.949 | 0.951 | 0.199 | 0.084 | 0.064 |
| PyTorch: + 2 answers (affine adapter) | 0.947 | 0.951 | 0.200 | 0.087 | 0.065 |
| PyTorch: + 2 answers (lora adapter) | 0.947 | 0.951 | 0.200 | 0.087 | 0.065 |
| PyTorch: + 2 answers (auto adapter) | 0.949 | 0.951 | 0.199 | 0.084 | 0.064 |
| E31 sklearn: + 4 answers (refit) | 0.956 | 0.949 | 0.263 | 0.077 | 0.042 |
| PyTorch: + 4 answers (bias adapter) | 0.949 | 0.951 | 0.199 | 0.084 | 0.064 |
| PyTorch: + 4 answers (affine adapter) | 0.946 | 0.948 | 0.201 | 0.088 | 0.065 |
| PyTorch: + 4 answers (lora adapter) | 0.946 | 0.948 | 0.201 | 0.088 | 0.065 |
| PyTorch: + 4 answers (auto adapter) | 0.949 | 0.951 | 0.199 | 0.084 | 0.064 |
| E31 sklearn: + 8 answers (refit) | 0.951 | 0.944 | 0.246 | 0.078 | 0.042 |
| PyTorch: + 8 answers (bias adapter) | 0.947 | 0.950 | 0.197 | 0.084 | 0.062 |
| PyTorch: + 8 answers (affine adapter) | 0.950 | 0.952 | 0.185 | 0.080 | 0.055 |
| PyTorch: + 8 answers (lora adapter) | 0.950 | 0.952 | 0.185 | 0.080 | 0.055 |
| PyTorch: + 8 answers (auto adapter) | 0.950 | 0.952 | 0.185 | 0.080 | 0.055 |
| E31 sklearn: + 16 answers (refit) | 0.951 | 0.949 | 0.273 | 0.083 | 0.045 |
| PyTorch: + 16 answers (bias adapter) | 0.947 | 0.950 | 0.196 | 0.084 | 0.061 |
| PyTorch: + 16 answers (affine adapter) | 0.949 | 0.950 | 0.179 | 0.079 | 0.057 |
| PyTorch: + 16 answers (lora adapter) | 0.949 | 0.950 | 0.179 | 0.079 | 0.057 |
| PyTorch: + 16 answers (auto adapter) | 0.949 | 0.950 | 0.179 | 0.079 | 0.057 |

## Inside the engine (voice channel only; learns on half the test clips, scored on the other half)

| Voice input | Right when speaking | Speaks | Asks |
| --- | --- | --- | --- |
| E31 sklearn probabilities | 0.951 | 0.91 | 0.05 |
| PyTorch probabilities | 0.970 | 0.88 | 0.06 |
| PyTorch + signature replacing the voice (docs/29 default) | 0.688 | 0.94 | 0.03 |
| PyTorch + signature added at 0.25 (VoiceReader.engine_config) | 0.971 | 0.88 | 0.06 |
| PyTorch + 16 answers (auto adapter) + signature at 0.25 | 0.976 | 0.88 | 0.06 |

## Personal adapters kept (share of speakers where the k-fold guard accepted the adapter)

| Level | 2 answers | 4 answers | 8 answers | 16 answers |
| --- | --- | --- | --- | --- |
| bias | 4% | 4% | 17% | 17% |
| affine | 25% | 25% | 38% | 42% |
| lora | 25% | 25% | 38% | 42% |
| auto | 4% | 4% | 38% | 42% |

## On the phone

* head: 197,639 parameters, 789 KB as TorchScript, 194 KB with int8 weights; 0.04 ms per clip on one CPU thread (input 768, hidden 256)
* training the shared head: 9.2 s per fold on CPU (21 epochs with early stopping); temperature 0.77
* personal fine-tuning, including the k-fold guard: bias 296 ms, affine 450 ms, lora 583 ms, auto 730 ms
* stored per person: 4 numbers (bias), 16 (affine), 1,040 (LoRA rank 4), plus the baseline (two vectors the size of the embedding)
