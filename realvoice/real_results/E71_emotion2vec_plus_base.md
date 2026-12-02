# E71: robustness of the voice channel (emotion2vec_plus_base)

RAVDESS speech, 360 clips of 6 held-out actors re-encoded under each condition; heads trained on the clean clips of the other actors. Balanced accuracy (log-loss in brackets).

| Condition | E31 sklearn: generic | E31 sklearn: + personal baseline | PyTorch: generic | PyTorch: + personal baseline | PyTorch: + baseline from clean clips |
| --- | --- | --- | --- | --- | --- |
| clean | 0.987 (0.04) | 1.000 (0.01) | 1.000 (0.08) | 0.995 (0.06) | 0.995 (0.06) |
| noise 20 dB | 0.925 (0.30) | 0.943 (0.21) | 0.915 (0.38) | 0.935 (0.25) | 0.924 (0.36) |
| noise 10 dB | 0.815 (0.66) | 0.785 (0.66) | 0.789 (0.72) | 0.850 (0.48) | 0.819 (0.73) |
| noise 5 dB | 0.649 (1.36) | 0.658 (1.24) | 0.632 (1.12) | 0.748 (0.73) | 0.639 (1.10) |
| 10% slower | 0.892 (0.33) | 0.927 (0.19) | 0.842 (0.45) | 0.914 (0.30) | 0.854 (0.43) |
| 10% faster | 0.882 (0.25) | 0.933 (0.17) | 0.911 (0.23) | 0.934 (0.19) | 0.924 (0.20) |
| first half only | 0.657 (0.85) | 0.688 (1.00) | 0.679 (0.78) | 0.740 (0.72) | 0.680 (0.83) |
