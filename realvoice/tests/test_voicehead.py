"""Tests for the PyTorch voice channel (docs/39). Synthetic voices only: no model or data download."""

import sys
from datetime import datetime
from pathlib import Path

import numpy as np
import pytest

torch = pytest.importorskip("torch")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "engine"))

from voicehead import STATES, backbone as B, data as D  # noqa: E402
from voicehead.benchmark import evaluate, metrics, on_the_phone  # noqa: E402
from voicehead.model import PersonalAdapter, VoiceHead  # noqa: E402
from voicehead.reader import VoiceReader  # noqa: E402
from voicehead.train import AdaptConfig, TrainConfig, fit_generic, personalise, speaker_normalise  # noqa: E402

FAST = TrainConfig(max_epochs=60, patience=10, hidden=64, network_from=(0, 0))


@pytest.fixture(scope="module")
def voices():
    return D.embeddings(speakers=8, dim=64, seed=1)


@pytest.fixture(scope="module")
def trained(voices):
    d = voices
    Xn = speaker_normalise(d["X"], d["spk"])
    tr = d["spk"] != "s07"
    head, rep = fit_generic(Xn[tr], d["y"][tr], d["spk"][tr], FAST, d["neutral"][tr])
    return head, rep, Xn, tr


def test_synthetic_voices_have_the_ravdess_layout(voices):
    counts = np.bincount(voices["y"][voices["spk"] == "s00"])
    assert counts.tolist() == [12, 16, 24, 8] and voices["neutral"].sum() == 4 * 8


def test_an_adapter_at_zero_changes_nothing(trained):
    head, _, Xn, _ = trained
    x = torch.as_tensor(Xn[:20])
    for lv in PersonalAdapter.LEVELS:
        a = PersonalAdapter(head, lv)
        assert torch.allclose(head(x), head(x, a), atol=1e-6)
    assert PersonalAdapter(head, "bias").n_params() == 4
    assert PersonalAdapter(head, "affine").n_params() == 16
    assert PersonalAdapter(head, "lora", rank=4).n_params() == 16 + 4 * head.hidden


def test_generic_head_reads_unseen_speakers_and_is_calibrated(trained):
    head, rep, Xn, tr = trained
    y = D.embeddings(speakers=8, dim=64, seed=1)["y"]
    with torch.no_grad():
        P = torch.softmax(head(torch.as_tensor(Xn[~tr])), -1).numpy()
    m = metrics(y[~tr], P)
    assert m["balanced"] > 0.45                       # four states: chance is 0.25
    assert 0.2 < rep["temperature"] < 8 and len(rep["population"]) == 4 and len(rep["population"][0]) == 3


def test_personal_fine_tuning_only_touches_the_adapter_and_can_refuse(trained):
    head, _, Xn, tr = trained
    y = D.embeddings(speakers=8, dim=64, seed=1)["y"]
    before = {k: v.clone() for k, v in head.state_dict().items()}
    a, info = personalise(head, Xn[~tr][:16], y[~tr][:16], AdaptConfig(level="affine"))
    assert all(torch.equal(before[k], v) for k, v in head.state_dict().items())
    assert "gain_nats" in info and (a is None) == (not info["kept"])
    a2, info2 = personalise(head, Xn[~tr][:1], y[~tr][:1])
    assert a2 is None and info2["why"] == "too few answers"


def test_the_reader_gives_the_engine_exactly_its_two_voice_inputs(trained, tmp_path):
    from soulcal.engine import SoulEngine
    from soulcal.schema import Profile, Reading
    head, rep, _, tr = trained
    d = D.embeddings(speakers=8, dim=64, seed=1)
    X = d["X"][~tr]
    r = VoiceReader(head, rep["population"], min_enrollment=3)
    for e in X[d["neutral"][~tr]]:
        r.enroll(e)
    voice, feats = r.read(X[10])
    assert set(voice) == set(STATES) and abs(sum(voice.values()) - 1) < 1e-5 and len(feats) == 3
    for e, k in zip(X[:12], d["y"][~tr][:12]):
        r.answer(e, STATES[k])
    r.adapt()
    eng = SoulEngine(Profile("u"))
    eng.set_signature_population(r.signature_population())
    for e in X[d["neutral"][~tr]]:
        eng.enroll(r.read(e)[1])
    dec = eng.observe(Reading("u", datetime(2026, 12, 1, 9), voice=voice, voice_features=feats))
    assert dec.action in ("speak", "ask", "quiet") and "voice" in dec.contributions
    r.save(tmp_path)
    r2 = VoiceReader.load(tmp_path)
    v2, f2 = r2.read(X[10])
    v1, f1 = r.read(X[10])
    assert np.allclose(list(v1.values()), list(v2.values()), atol=1e-5) and np.allclose(f1, f2, atol=1e-5)
    assert (tmp_path / "head_scripted.pt").exists()


def test_reader_refuses_bad_embeddings(trained):
    head, rep, _, _ = trained
    r = VoiceReader(head, rep["population"])
    with pytest.raises(ValueError):
        r.read(np.zeros(5))
    with pytest.raises(ValueError):
        r.read(np.full(head.in_dim, np.nan))
    with pytest.raises(ValueError):
        r.answer(np.zeros(head.in_dim), "angry")


def test_engine_refuses_a_population_of_the_wrong_shape():
    from soulcal.engine import SoulEngine
    from soulcal.schema import Profile
    eng = SoulEngine(Profile("u"))
    with pytest.raises(ValueError):
        eng.set_signature_population(np.zeros((3, 3)))
    eng.set_signature_population(np.zeros((4, 3)))
    with pytest.raises(ValueError):
        eng.set_signature_population(np.zeros((4, 5)))


def test_benchmark_runs_end_to_end_and_compares_with_e31(voices):
    d = voices
    res = evaluate(d["X"], d["y"], d["spk"], d["neutral"], ks=(4,), levels=("affine", "auto"),
                   train=FAST, max_speakers=2)
    m = res["mean"]
    for k in ("E31 sklearn: + personal baseline", "PyTorch: + personal baseline", "PyTorch: + 4 answers (affine adapter)",
              "engine: PyTorch + signature added at 0.25 (VoiceReader.engine_config)"):
        assert k in m
    assert m["PyTorch: + personal baseline"]["ece"] <= m["PyTorch: + personal baseline, uncalibrated"]["ece"] + 0.05
    phone = on_the_phone(in_dim=64, hidden=64, reps=20)
    assert phone["parameters"] > 0 and phone["ms_per_clip"] < 50


def test_backbone_fine_tuning_unfreezes_only_the_top_layers():
    a = D.audio(speakers=3, clips_per_state=3, seconds=0.5)
    model = B.SpeechClassifier(B.TinyEncoder(dim=32, layers=3), VoiceHead(32, hidden=32))
    groups = B.param_groups(model, B.BackboneConfig(unfreeze_top=1))
    assert len(groups) == 2
    assert not any(p.requires_grad for p in model.encoder.front.parameters())
    assert not any(p.requires_grad for p in model.encoder.layers[0].parameters())
    assert all(p.requires_grad for p in model.encoder.layers[2].parameters())
    out = B.finetune(model, a["wave"], a["y"], B.BackboneConfig(unfreeze_top=1, epochs=2, batch=6),
                     val=(a["wave"][:6], a["y"][:6]))
    assert out["trainable"] < out["total"] and len(out["train_loss"]) == 2
    assert B.embed_all(model, a["wave"][:4]).shape == (4, 32)


def test_auto_level_only_tries_what_the_answers_can_support(trained):
    head, _, Xn, tr = trained
    y = D.embeddings(speakers=8, dim=64, seed=1)["y"]
    _, few = personalise(head, Xn[~tr][:4], y[~tr][:4], AdaptConfig(level="auto"))
    assert set(few["tried"]) == {"bias"}
    _, many = personalise(head, Xn[~tr][:20], y[~tr][:20], AdaptConfig(level="auto"))
    assert set(many["tried"]) == {"bias", "affine", "lora"}
    assert not many["kept"] or many["level"] in many["tried"]


def test_engine_config_adds_the_signature_at_a_quarter_weight():
    cfg = VoiceReader.engine_config()
    assert cfg.signature_replaces_voice is False and cfg.signature_weight == 0.25
    assert VoiceReader.engine_config(signature_weight=0.5).signature_weight == 0.5


def test_linear_head_is_chosen_when_it_reads_held_out_speakers_better_and_survives_saving(tmp_path):
    librosa = pytest.importorskip("librosa")
    d = D.audio(speakers=6, clips_per_state=6, seconds=0.5, seed=2)
    X = np.stack([np.concatenate([(m := librosa.feature.mfcc(y=w, sr=d["sr"], n_mfcc=20)).mean(1), m.std(1)])
                  for w in d["wave"]]).astype(np.float32)
    Xn = speaker_normalise(X, d["spk"])
    head, rep = fit_generic(Xn, d["y"], d["spk"], TrainConfig(max_epochs=60, patience=10, hidden=64))
    assert set(rep["candidates"]) == {"linear"} and head.linear          # 6 speakers: the linear head, no contest
    head, rep = fit_generic(Xn, d["y"], d["spk"], TrainConfig(max_epochs=60, patience=10, hidden=64, network_from=(0, 0)))
    assert set(rep["candidates"]) == {"network 64", "linear"}
    assert rep["val_loss"] == min(rep["candidates"].values()) or abs(rep["val_loss"] - min(rep["candidates"].values())) < 1e-3
    assert rep["temperature"] == 1.0 or 0.5 <= rep["temperature"] <= 5.0
    r = VoiceReader(head, rep["population"])
    r.save(tmp_path)
    r2 = VoiceReader.load(tmp_path)
    assert r2.head.linear == head.linear and np.allclose(r.read(Xn[0])[1], r2.read(Xn[0])[1], atol=1e-5)


def test_temperature_stays_in_bounds():
    from voicehead.train import fit_temperature
    head = VoiceHead(8, 0)
    X = np.random.default_rng(0).normal(size=(50, 8)).astype(np.float32)
    t = fit_temperature(head, X, np.zeros(50, int))
    assert 0.5 <= t <= 5.0


def test_onnx_export_gives_the_same_numbers_as_pytorch(trained, tmp_path):
    pytest.importorskip("onnx")  # torch.onnx.export needs the onnx package
    ort = pytest.importorskip("onnxruntime")
    head, rep, Xn, tr = trained
    y = D.embeddings(speakers=8, dim=64, seed=1)["y"]
    r = VoiceReader(head, rep["population"])
    r.adapter, _ = personalise(head, Xn[~tr][:16], y[~tr][:16], AdaptConfig(level="affine", min_gain_nats=-1e9))
    p = r.export_onnx(tmp_path / "voice.onnx")
    sess = ort.InferenceSession(str(p))
    x = Xn[~tr][:5].astype(np.float32)
    v, f = sess.run(None, {"embedding": x})
    with torch.no_grad():
        tv = torch.softmax(head(torch.as_tensor(x), r.adapter), -1).numpy()
        tf = head.features(torch.as_tensor(x), r.adapter).numpy()
    assert np.allclose(v, tv, atol=1e-5) and np.allclose(f, tf, atol=1e-5)


def test_the_baseline_follows_a_new_recording_place(trained):
    head, rep, _, _ = trained
    rng = np.random.default_rng(0)
    r = VoiceReader(head, rep["population"], halflife=10)
    for _ in range(40):
        r.enroll(rng.normal(0, 1, head.in_dim))
    for _ in range(40):                                    # moved somewhere noisier: everything shifts by 5
        r.enroll(rng.normal(5, 1, head.in_dim))
    assert abs(r._mean.mean() - 5) < 0.5
    sd = np.sqrt(r._m2 / (r._n - 1))
    assert 0.5 < sd.mean() < 2.0
    forever = VoiceReader(head, rep["population"], halflife=None)
    for _ in range(40):
        forever.enroll(rng.normal(0, 1, head.in_dim))
    for _ in range(40):
        forever.enroll(rng.normal(5, 1, head.in_dim))
    assert abs(forever._mean.mean() - 2.5) < 0.5           # the all-time average stays half way
