# E70: fine-tuning the top 2 blocks of emotion2vec+ vs the frozen encoder

RAVDESS speech, 1440 clips, 24 actors, 4 folds of held-out actors, 3 epochs. Trainable: 14,374,152 of 93,797,909 encoder parameters (plus the head).

| Route | Accuracy | Balanced | Log-loss | ECE |
| --- | --- | --- | --- | --- |
| frozen encoder + head | 0.942 | 0.936 | 0.262 | 0.073 |
| frozen encoder + personal baseline + head | 0.946 | 0.944 | 0.215 | 0.054 |
| top 2 blocks fine-tuned + head | 0.944 | 0.936 | 0.219 | 0.051 |
| top 2 blocks fine-tuned + personal baseline + head | 0.946 | 0.942 | 0.221 | 0.056 |
