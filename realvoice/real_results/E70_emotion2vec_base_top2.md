# E70: fine-tuning the top 2 blocks of emotion2vec base (the clean control) vs the frozen encoder

RAVDESS speech, 1440 clips, 24 actors, 4 folds of held-out actors, 3 epochs. Trainable: 14,374,152 of 93,790,988 encoder parameters (plus the head).

| Route | Accuracy | Balanced | Log-loss | ECE |
| --- | --- | --- | --- | --- |
| frozen encoder + head | 0.703 | 0.674 | 0.758 | 0.043 |
| frozen encoder + personal baseline + head | 0.776 | 0.743 | 0.595 | 0.048 |
| top 2 blocks fine-tuned + head | 0.701 | 0.638 | 0.745 | 0.047 |
| top 2 blocks fine-tuned + personal baseline + head | 0.799 | 0.768 | 0.556 | 0.050 |
