# E31 on real voice: mfcc

1440 clips, 24 speakers, leave one speaker out, 3 splits. Four states (chance 25%).

| Setting | Accuracy | Balanced accuracy |
| --- | --- | --- |
| generic | 0.564 | 0.521 |
| + personal baseline | 0.611 | 0.586 |
| + 2 answers | 0.620 | 0.592 |
| + 4 answers | 0.625 | 0.599 |
| + 8 answers | 0.636 | 0.613 |
| + 16 answers | 0.667 | 0.649 |
| + signature (neutral sentences) | 0.331 | 0.344 |
| + signature, 1 tagged per state | 0.342 | 0.352 |
| + signature, 2 tagged per state | 0.352 | 0.369 |
| + signature, 4 tagged per state | 0.372 | 0.381 |
