# realvoice: E31, the first check on real voice

Does personal calibration still help on top of a strong open speech-emotion model? See
[docs/28](../docs/28-speech-front-end.md).

```bash
pip install -r realvoice/requirements.txt
python -m pytest -q realvoice/tests            # the protocol on synthetic features (no download)
# RAVDESS speech: Zenodo record 1188976, "Audio_Speech_Actors_01-24.zip", unzipped to data/RAVDESS
python realvoice/e31_real_voice.py --data data/RAVDESS --encoder emotion2vec --out realvoice/results
python realvoice/e31_real_voice.py --data data/RAVDESS --encoder mfcc --out realvoice/results
```

On Windows PowerShell the same commands work with `\` in paths. The first emotion2vec run downloads the model
(`iic/emotion2vec_plus_base`, change it with `--model`); features are cached in `realvoice/results/cache`.

Output: `realvoice/results/E31_<encoder>.md` with accuracy and balanced accuracy for zero-shot, generic head,
+ personal baseline, + 2, 4, 8, 16 answers per speaker and the voice signature (neutral clips as enrollment, then
1, 2, 4 tagged clips per state; RAVDESS actors read the same two sentences in every emotion, as in docs/29),
leave one speaker out.

## E69 and E70: the voice channel in PyTorch

`voicehead/` turns a frozen speech embedding into exactly what the engine reads from a voice note: calibrated
probabilities (`Reading.voice`) and the signature-space point (`Reading.voice_features`), and learns the person with a
small adapter kept only if it helps. E69 compares it with the scikit-learn head above on the same folds and inside the
engine; E70 fine-tunes the top layers of a speech encoder. See [docs/39](../docs/39-voice-channel-in-pytorch.md).

```bash
python realvoice/e69_voicehead.py --data data/RAVDESS --encoder emotion2vec --out realvoice/results --seeds 3
python realvoice/e69_voicehead.py --synthetic --out realvoice/results          # no download
python realvoice/e69_voicehead.py --synthetic-audio --out realvoice/results    # waveforms -> MFCC, no download
python realvoice/e69_voicehead.py --data data/RAVDESS --backbone facebook/wav2vec2-base --out realvoice/results
```

## On real voice: results, E70 and E71

`real_results/` holds the reports of the runs on RAVDESS (1,440 clips, 24 actors): E31 and E69 with MFCCs, with
emotion2vec+ base and with the original emotion2vec base (the clean control, which did not see RAVDESS in
pre-training); E70, fine-tuning the top two transformer blocks of each encoder; E71, robustness to noise, speed and
shorter clips. See [docs/39](../docs/39-voice-channel-in-pytorch.md) §4 and [docs/40](../docs/40-training-infrastructure.md).

```bash
python realvoice/e70_finetune_emotion2vec.py --data data/RAVDESS --model path/to/emotion2vec_base --top 2 --folds 4 --epochs 3 --augment
python realvoice/e71_robustness.py --data data/RAVDESS --model path/to/emotion2vec_plus_base
torchrun --nproc_per_node 4 your_training_script.py      # voicehead.trainer.Trainer on several GPUs
```
