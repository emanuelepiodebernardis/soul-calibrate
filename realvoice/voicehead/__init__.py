"""voicehead: the voice channel in PyTorch (docs/39).

A small network on top of a frozen open speech-emotion model (emotion2vec+, WavLM, wav2vec 2.0) that gives the engine
exactly what it reads from a voice note:

* ``Reading.voice``: probabilities over the four states (calm, energized, tense, low), **calibrated**, because the
  engine's decision to speak, ask or stay quiet trusts them as probabilities;
* ``Reading.voice_features``: a 3-dimensional discriminant projection, the space where the person's voice signature
  lives (docs/29, ``anchors.SignatureModel``), with the population directions of each state;

and that learns **this person** from a handful of answers by fine-tuning a few parameters on the phone (a personal
adapter), never the shared model, and keeps the change only if it helps on answers it did not train on.

Modules: ``model`` (head, temperature, adapters), ``train`` (generic training, calibration, personal fine-tuning),
``reader`` (the object the app calls), ``backbone`` (optional fine-tuning of the top layers of the speech model
itself), ``benchmark`` (E69, the comparison with the scikit-learn head of E31), ``data`` (synthetic voices for tests).
"""

STATES = ["calm", "energized", "tense", "low"]
