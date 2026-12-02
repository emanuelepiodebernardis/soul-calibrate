# E69: the voice channel in PyTorch (mfcc)

Real recordings, encoder mfcc

Speakers: 24, leave one speaker out; test clips never used for training, baseline or answers.

## Reading a clip, and honest probabilities

| Setting | Accuracy | Balanced | Log-loss | Brier | ECE |
| --- | --- | --- | --- | --- | --- |
| E31 sklearn: generic | 0.589 | 0.547 | 1.248 | 0.594 | 0.228 |
| E31 sklearn: + personal baseline | 0.626 | 0.612 | 1.030 | 0.540 | 0.213 |
| PyTorch: generic | 0.554 | 0.534 | 1.084 | 0.595 | 0.201 |
| PyTorch: + personal baseline, uncalibrated | 0.594 | 0.592 | 1.126 | 0.581 | 0.238 |
| PyTorch: + personal baseline | 0.594 | 0.592 | 0.926 | 0.527 | 0.180 |
| E31 sklearn: + 2 answers (refit) | 0.631 | 0.613 | 1.007 | 0.528 | 0.217 |
| PyTorch: + 2 answers (bias adapter) | 0.590 | 0.586 | 0.925 | 0.527 | 0.179 |
| PyTorch: + 2 answers (affine adapter) | 0.578 | 0.563 | 0.964 | 0.551 | 0.173 |
| PyTorch: + 2 answers (lora adapter) | 0.588 | 0.582 | 0.964 | 0.544 | 0.177 |
| PyTorch: + 2 answers (auto adapter) | 0.590 | 0.586 | 0.925 | 0.527 | 0.179 |
| E31 sklearn: + 4 answers (refit) | 0.640 | 0.625 | 0.982 | 0.516 | 0.207 |
| PyTorch: + 4 answers (bias adapter) | 0.589 | 0.587 | 0.926 | 0.528 | 0.185 |
| PyTorch: + 4 answers (affine adapter) | 0.569 | 0.569 | 0.969 | 0.557 | 0.196 |
| PyTorch: + 4 answers (lora adapter) | 0.562 | 0.562 | 1.004 | 0.568 | 0.209 |
| PyTorch: + 4 answers (auto adapter) | 0.589 | 0.587 | 0.926 | 0.528 | 0.185 |
| E31 sklearn: + 8 answers (refit) | 0.650 | 0.640 | 0.933 | 0.493 | 0.209 |
| PyTorch: + 8 answers (bias adapter) | 0.594 | 0.591 | 0.925 | 0.527 | 0.176 |
| PyTorch: + 8 answers (affine adapter) | 0.589 | 0.587 | 0.938 | 0.536 | 0.188 |
| PyTorch: + 8 answers (lora adapter) | 0.586 | 0.581 | 0.967 | 0.548 | 0.200 |
| PyTorch: + 8 answers (auto adapter) | 0.589 | 0.587 | 0.938 | 0.536 | 0.188 |
| E31 sklearn: + 16 answers (refit) | 0.679 | 0.671 | 0.843 | 0.456 | 0.187 |
| PyTorch: + 16 answers (bias adapter) | 0.596 | 0.594 | 0.926 | 0.527 | 0.177 |
| PyTorch: + 16 answers (affine adapter) | 0.597 | 0.600 | 0.915 | 0.522 | 0.184 |
| PyTorch: + 16 answers (lora adapter) | 0.592 | 0.599 | 0.930 | 0.529 | 0.170 |
| PyTorch: + 16 answers (auto adapter) | 0.593 | 0.606 | 0.921 | 0.526 | 0.174 |

## Inside the engine (voice channel only; learns on half the test clips, scored on the other half)

| Voice input | Right when speaking | Speaks | Asks |
| --- | --- | --- | --- |
| E31 sklearn probabilities | 0.615 | 0.58 | 0.09 |
| PyTorch probabilities | 0.800 | 0.19 | 0.08 |
| PyTorch + signature replacing the voice (docs/29 default) | 0.628 | 0.29 | 0.09 |
| PyTorch + signature added at 0.25 (VoiceReader.engine_config) | 0.676 | 0.31 | 0.09 |
| PyTorch + 16 answers (auto adapter) + signature at 0.25 | 0.688 | 0.32 | 0.09 |

## Personal adapters kept (share of speakers where the k-fold guard accepted the adapter)

| Level | 2 answers | 4 answers | 8 answers | 16 answers |
| --- | --- | --- | --- | --- |
| bias | 38% | 25% | 12% | 21% |
| affine | 42% | 29% | 25% | 38% |
| lora | 29% | 33% | 38% | 25% |
| auto | 38% | 25% | 25% | 50% |

## On the phone

* head: 21,511 parameters, 96 KB as TorchScript, 22 KB with int8 weights; 0.03 ms per clip on one CPU thread (input 80, hidden 256)
* training the shared head: 0.4 s per fold on CPU (300 epochs with early stopping); temperature 2.69
* personal fine-tuning, including the k-fold guard: bias 189 ms, affine 320 ms, lora 396 ms, auto 479 ms
* stored per person: 4 numbers (bias), 16 (affine), 1,040 (LoRA rank 4), plus the baseline (two vectors the size of the embedding)
