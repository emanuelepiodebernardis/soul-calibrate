# E69: the voice channel in PyTorch (emotion2vec base, the clean control: RAVDESS not seen in pre-training)

Real recordings, encoder emotion2vec (emotion2vec/emotion2vec_base)

Speakers: 24, leave one speaker out; test clips never used for training, baseline or answers.

## Reading a clip, and honest probabilities

| Setting | Accuracy | Balanced | Log-loss | Brier | ECE |
| --- | --- | --- | --- | --- | --- |
| E31 sklearn: generic | 0.737 | 0.701 | 1.199 | 0.438 | 0.210 |
| E31 sklearn: + personal baseline | 0.779 | 0.738 | 0.914 | 0.357 | 0.183 |
| PyTorch: generic | 0.725 | 0.705 | 0.706 | 0.393 | 0.163 |
| PyTorch: + personal baseline, uncalibrated | 0.794 | 0.757 | 0.616 | 0.304 | 0.145 |
| PyTorch: + personal baseline | 0.794 | 0.757 | 0.546 | 0.296 | 0.133 |
| E31 sklearn: + 2 answers (refit) | 0.790 | 0.747 | 0.854 | 0.340 | 0.174 |
| PyTorch: + 2 answers (bias adapter) | 0.797 | 0.760 | 0.545 | 0.295 | 0.136 |
| PyTorch: + 2 answers (affine adapter) | 0.779 | 0.746 | 0.594 | 0.320 | 0.148 |
| PyTorch: + 2 answers (lora adapter) | 0.785 | 0.751 | 0.563 | 0.306 | 0.137 |
| PyTorch: + 2 answers (auto adapter) | 0.797 | 0.760 | 0.545 | 0.295 | 0.136 |
| E31 sklearn: + 4 answers (refit) | 0.792 | 0.747 | 0.823 | 0.333 | 0.171 |
| PyTorch: + 4 answers (bias adapter) | 0.792 | 0.755 | 0.546 | 0.294 | 0.131 |
| PyTorch: + 4 answers (affine adapter) | 0.774 | 0.747 | 0.608 | 0.330 | 0.148 |
| PyTorch: + 4 answers (lora adapter) | 0.779 | 0.750 | 0.580 | 0.317 | 0.142 |
| PyTorch: + 4 answers (auto adapter) | 0.792 | 0.755 | 0.546 | 0.294 | 0.131 |
| E31 sklearn: + 8 answers (refit) | 0.810 | 0.768 | 0.764 | 0.305 | 0.151 |
| PyTorch: + 8 answers (bias adapter) | 0.801 | 0.761 | 0.544 | 0.292 | 0.132 |
| PyTorch: + 8 answers (affine adapter) | 0.797 | 0.759 | 0.553 | 0.294 | 0.132 |
| PyTorch: + 8 answers (lora adapter) | 0.799 | 0.758 | 0.552 | 0.294 | 0.133 |
| PyTorch: + 8 answers (auto adapter) | 0.797 | 0.759 | 0.553 | 0.294 | 0.132 |
| E31 sklearn: + 16 answers (refit) | 0.831 | 0.799 | 0.677 | 0.274 | 0.141 |
| PyTorch: + 16 answers (bias adapter) | 0.804 | 0.763 | 0.541 | 0.290 | 0.139 |
| PyTorch: + 16 answers (affine adapter) | 0.792 | 0.752 | 0.559 | 0.301 | 0.136 |
| PyTorch: + 16 answers (lora adapter) | 0.796 | 0.755 | 0.563 | 0.298 | 0.134 |
| PyTorch: + 16 answers (auto adapter) | 0.803 | 0.758 | 0.560 | 0.295 | 0.133 |

## Inside the engine (voice channel only; learns on half the test clips, scored on the other half)

| Voice input | Right when speaking | Speaks | Asks |
| --- | --- | --- | --- |
| E31 sklearn probabilities | 0.733 | 0.79 | 0.09 |
| PyTorch probabilities | 0.888 | 0.57 | 0.10 |
| PyTorch + signature replacing the voice (docs/29 default) | 0.636 | 0.77 | 0.07 |
| PyTorch + signature added at 0.25 (VoiceReader.engine_config) | 0.864 | 0.58 | 0.10 |
| PyTorch + 16 answers (auto adapter) + signature at 0.25 | 0.867 | 0.60 | 0.10 |

## Personal adapters kept (share of speakers where the k-fold guard accepted the adapter)

| Level | 2 answers | 4 answers | 8 answers | 16 answers |
| --- | --- | --- | --- | --- |
| bias | 12% | 25% | 17% | 21% |
| affine | 21% | 42% | 38% | 25% |
| lora | 21% | 42% | 38% | 29% |
| auto | 12% | 25% | 38% | 33% |

## On the phone

* head: 197,639 parameters, 789 KB as TorchScript, 194 KB with int8 weights; 0.03 ms per clip on one CPU thread (input 768, hidden 256)
* training the shared head: 7.0 s per fold on CPU (42 epochs with early stopping); temperature 1.00
* personal fine-tuning, including the k-fold guard: bias 246 ms, affine 350 ms, lora 470 ms, auto 602 ms
* stored per person: 4 numbers (bias), 16 (affine), 1,040 (LoRA rank 4), plus the baseline (two vectors the size of the embedding)
