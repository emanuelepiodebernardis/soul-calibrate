# 40. Training at scale: the loop, the records, and fine-tuning a speech transformer

Author: Emanuele De Bernardis · Module: Speech front end · Extends: [[39-voice-channel-in-pytorch]] · Code:
`realvoice/voicehead/trainer.py`, `realvoice/e70_finetune_emotion2vec.py` · Experiments: E70, E71

Docs 39 trained a small head on a frozen embedding, in memory, on one CPU. Larger work needs more than that: models
that do not fit a laptop, datasets that do not fit in memory, runs that stop and must resume, and results that can be
traced back to the code and settings that made them. This document adds that layer and uses it to fine-tune a real
speech transformer.

## 1. The training loop (`voicehead/trainer.py`)

| Need | What the loop does | Checked by |
| --- | --- | --- |
| data larger than memory | `EmbeddingDataset` reads a memory-mapped `.npy`; `WaveDataset` reads audio on demand, resamples, crops or pads | `test_wave_dataset_crops_pads_and_augments_reproducibly` |
| augmentation that keeps the feeling | gain, speed (0.9–1.1), background noise at a random SNR (10–30 dB), random crop, reproducible per epoch and clip | same test |
| speed on modern hardware | bfloat16 autocast where the GPU has it, float16 with a gradient scaler where it does not, float32 on CPU | `test_bfloat16_and_gradient_accumulation_run` |
| large effective batches | gradient accumulation, gradient clipping, linear warm-up then cosine decay | same test |
| a better model to keep | exponential moving average of the weights, best checkpoint on validation loss, early stopping | `test_training_learns_and_writes_a_traceable_record` |
| runs that stop | model, optimiser, scheduler, scaler, EMA, epoch and every random state saved atomically; `resume=True` | `test_a_resumed_run_ends_exactly_like_an_uninterrupted_one`: a run stopped halfway and resumed ends with the **same weights** |
| several GPUs or machines | `torchrun --nproc_per_node N`: DistributedDataParallel, a distributed sampler, only rank 0 writes | `test_two_process_ddp_on_cpu_keeps_replicas_identical`: two processes, gloo, identical replicas |
| results that can be traced | `run.json` (configuration and its hash, git commit, library versions, device, precision, parameter counts) and `log.jsonl` (one line per epoch) | first test |

```bash
torchrun --nproc_per_node 4 my_train.py      # the same script, four GPUs
```

## 2. Fine-tuning a speech transformer on a CPU, honestly (E70)

Fine-tuning emotion2vec+ (about 94 million parameters, 8 transformer blocks with ALiBi position bias) end to end
needs a GPU. Without one, the comparison that matters can still be made:

1. **Cache what is frozen.** The convolutional front end and the lower `8 − k` blocks stay frozen, so their output is
   computed once per clip and stored (float16), with the ALiBi bias for each sequence length.
2. **Train the top.** The top `k` blocks, the final norm, an attention pooling and the voice head of docs/39 are
   trained, with layer-wise learning-rate decay (the top block learns fastest), warm-up and cosine decay, gradient
   accumulation, class weights, label smoothing and SpecAugment-style time masking on the cached states.
3. **Leave speakers out.** Folds of RAVDESS actors, each held out once. The frozen route uses the same folds:
   mean-pooled final embedding and the same head, chosen as in docs/39.

With `k = 2` that is 14.4 million trainable parameters of 93.8 million.

**emotion2vec+ base** (4 folds of 6 held-out actors, 3 epochs; [`E70_emotion2vec_top2.md`](../realvoice/real_results/E70_emotion2vec_top2.md)):

| Route | Accuracy | Balanced | Log-loss | Calibration error |
| --- | --- | --- | --- | --- |
| frozen encoder + head | 0.942 | 0.936 | 0.262 | 0.073 |
| frozen encoder + personal baseline + head | 0.946 | 0.944 | 0.215 | 0.054 |
| top 2 blocks fine-tuned + head | 0.944 | 0.936 | 0.219 | 0.051 |
| top 2 blocks fine-tuned + personal baseline + head | 0.946 | 0.942 | 0.221 | 0.056 |

On emotion2vec+, already tuned for emotion and near its ceiling on RAVDESS, fine-tuning the top blocks does not
read better than the frozen encoder. It does make the generic reading more honest (log-loss 0.22 against 0.26),
but the personal baseline on the frozen encoder gets there too (0.215), at no training cost. Here the cheaper
route is the right one.

**The clean control: emotion2vec base**, which never saw RAVDESS ([`E70_emotion2vec_base_top2.md`](../realvoice/real_results/E70_emotion2vec_base_top2.md)):

| Route | Accuracy | Balanced | Log-loss | Calibration error |
| --- | --- | --- | --- | --- |
| frozen encoder + head | 0.703 | 0.674 | 0.758 | 0.043 |
| frozen encoder + personal baseline + head | 0.776 | 0.743 | 0.595 | 0.048 |
| top 2 blocks fine-tuned + head | 0.701 | 0.638 | 0.745 | 0.047 |
| top 2 blocks fine-tuned + personal baseline + head | 0.799 | 0.768 | 0.556 | 0.050 |

Here fine-tuning earns its place, but only together with the person:

* **Fine-tuned top blocks plus the personal baseline is the best route:** 0.768 balanced against 0.743 for the
  frozen encoder with the baseline, and log-loss 0.556 against 0.595.
* **Fine-tuned without the baseline is worse than frozen** (0.638 against 0.674). Trained on 18 actors, the top
  blocks learn those actors' voices as much as their feelings. Once each person's usual voice is removed, what the
  blocks learnt about feeling remains.
* **So the order of work is right:** first the personal baseline (free, private, +7 points), then the shared
  encoder fine-tuned on many speakers (+2.5 points more), then the person's adapter.
* **Fine-tuning the shared encoder needs many speakers and a GPU.** Here it was 18 actors and 3 epochs on a CPU, so
  these are the numbers to beat, not the ceiling.

## 3. What was measured on real voice

E31 and E69 ran on RAVDESS with emotion2vec+ base and with MFCCs; the full tables are in
`realvoice/real_results/`. See docs/39 §3 for what they show.

**A caution about emotion2vec+ and RAVDESS.** emotion2vec+ was fine-tuned on academic emotion data from EmoBox, and
the base model on large pseudo-labelled data derived from it. EmoBox includes RAVDESS. Its absolute scores on RAVDESS
may therefore be optimistic. Every comparison here (scikit-learn against PyTorch, generic against personal, frozen
against fine-tuned) shares the same encoder, so the *differences* hold. As a clean control, the original emotion2vec
base was run too. Its authors report that RAVDESS was not seen in its pre-training and use it to show out-of-domain
generalisation.

## 4. Experiments

| # | Question | How | Pass | Would prove it wrong |
| --- | --- | --- | --- | --- |
| E70 | Does fine-tuning the top blocks of the speech transformer beat the frozen encoder on unseen speakers? | `e70_finetune_emotion2vec.py`, leave actors out | higher balanced accuracy and lower log-loss on held-out actors | the frozen encoder with the head is as good |
| E71 | Does the voice channel hold up when the recording is worse? | `e71_robustness.py`: noise at 20, 10 and 5 dB SNR, faster and slower speech, half-length clips, on held-out actors | accuracy degrades gracefully; calibration still honest | a modest change in recording conditions breaks it |
