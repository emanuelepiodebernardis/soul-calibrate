"""Tests for saving and restoring the engine: pending questions, state versions, atomic writes, bounded memory."""

from __future__ import annotations

import json
import os
from datetime import datetime, timedelta

import numpy as np
import pytest

from soulcal import EngineConfig, Profile, Reading, SoulEngine
from soulcal.engine import STATE_VERSION
from soulcal.model import SituationMemory
from soulcal.schema import N_STATES, STATES
from soulcal.synthetic import generate

T0 = datetime(2026, 9, 7, 19, 0)


def test_a_question_asked_before_a_restart_is_answered_after_load_and_the_next_decisions_match(tmp_path):
    readings, truth, _ = generate(days=20, seed=4)
    ref, eng = SoulEngine(Profile("u")), SoulEngine(Profile("u"))
    for r, y in zip(readings[:30], truth[:30]):
        for e in (ref, eng):
            d = e.observe(r)
            if d.action == "ask":
                e.answer(d.reading_index, y)
    asked = ref.observe(readings[30])
    assert eng.observe(readings[30]).reading_index == asked.reading_index
    eng.save(tmp_path / "s.json")                       # the app is closed with reading 30 still unanswered
    back = SoulEngine.load(tmp_path / "s.json")
    for e in (ref, back):
        e.answer(asked.reading_index, truth[30])        # must not raise KeyError after the restart
    for r, y in zip(readings[31:61], truth[31:61]):
        dr, db = ref.observe(r), back.observe(r)
        assert dr.action == db.action
        assert np.allclose([dr.proba[s] for s in STATES], [db.proba[s] for s in STATES], rtol=0, atol=1e-12)
        if dr.action == "ask":
            ref.answer(dr.reading_index, y)
            back.answer(db.reading_index, y)


def test_a_version_one_file_without_pending_readings_still_loads(tmp_path):
    readings, _, _ = generate(days=10, seed=5)
    eng = SoulEngine(Profile("u"))
    for r in readings[:20]:
        eng.observe(r)
    eng.save(tmp_path / "s.json")
    d = json.loads((tmp_path / "s.json").read_text(encoding="utf-8"))
    del d["version"], d["pending"]                      # what the previous app version wrote
    (tmp_path / "old.json").write_text(json.dumps(d), encoding="utf-8")
    old = SoulEngine.load(tmp_path / "old.json")
    assert old._pending == {} and old.n_readings == eng.n_readings
    r = readings[20]
    assert np.isclose(old.observe(r).proba["calm"], eng.observe(r).proba["calm"], rtol=0, atol=1e-12)


def test_a_file_from_a_newer_engine_raises_a_clear_value_error(tmp_path):
    eng = SoulEngine(Profile("u"))
    eng.save(tmp_path / "s.json")
    d = json.loads((tmp_path / "s.json").read_text(encoding="utf-8"))
    d["version"] = STATE_VERSION + 1
    (tmp_path / "new.json").write_text(json.dumps(d), encoding="utf-8")
    with pytest.raises(ValueError, match="newer engine"):
        SoulEngine.load(tmp_path / "new.json")


def test_unknown_config_keys_are_ignored_and_missing_ones_keep_their_defaults(tmp_path):
    eng = SoulEngine(Profile("u"), EngineConfig(question_hours=(18, 23)))
    eng.save(tmp_path / "s.json")
    d = json.loads((tmp_path / "s.json").read_text(encoding="utf-8"))
    d["config"]["setting_from_a_future_version"] = 3
    del d["config"]["alpha"]
    (tmp_path / "s2.json").write_text(json.dumps(d), encoding="utf-8")
    back = SoulEngine.load(tmp_path / "s2.json")
    assert back.cfg.alpha == EngineConfig().alpha
    assert back.cfg.question_hours == (18, 23) and isinstance(back.cfg.question_hours, tuple)
    assert not hasattr(back.cfg, "setting_from_a_future_version")


def test_a_failed_save_keeps_the_previous_state_file_and_leaves_no_temporary_file(tmp_path, monkeypatch):
    readings, _, _ = generate(days=3, seed=6)
    eng = SoulEngine(Profile("u"))
    for r in readings[:6]:
        eng.observe(r)
    path = tmp_path / "state.json"
    eng.save(path)
    before = path.read_bytes()
    eng.observe(readings[6])                            # the state has changed since the last good save

    def broken_dumps(*args, **kwargs):
        raise RuntimeError("phone killed mid-save")
    monkeypatch.setattr(json, "dumps", broken_dumps)
    with pytest.raises(RuntimeError):
        eng.save(path)
    monkeypatch.undo()

    def crash_before_rename(src, dst):
        raise OSError("power cut before the rename")
    monkeypatch.setattr(os, "replace", crash_before_rename)
    with pytest.raises(OSError):
        eng.save(path)
    monkeypatch.undo()

    assert path.read_bytes() == before
    assert sorted(p.name for p in tmp_path.iterdir()) == ["state.json"]
    SoulEngine.load(path)                               # and the surviving file still loads


def test_vectorised_evidence_matches_an_item_by_item_reference_on_random_data():
    rng = np.random.default_rng(0)
    m = SituationMemory(bandwidth=0.3)
    assert np.all(m.evidence(rng.random(8)) == 0)       # an empty memory says nothing
    for _ in range(200):
        m.add(rng.random(8), int(rng.integers(0, N_STATES)))
    for _ in range(20):
        k = rng.random(8)
        mass = np.zeros(N_STATES)
        for key, label in zip(m.keys, m.labels):        # the old loop, written out here as the reference
            mass[label] += np.exp(-np.sum((key - k) ** 2) / (2 * m.h ** 2))
        reference = m.llr * (1.0 - np.exp(-mass))
        assert np.allclose(m.evidence(k), reference, rtol=0, atol=1e-12)


def test_memory_cap_drops_the_oldest_answer_and_survives_a_round_trip():
    m = SituationMemory(max_items=3)
    for i in range(5):
        m.add(np.full(2, float(i)), i % N_STATES)
    assert m.labels == [2, 3, 0]
    assert [float(k[0]) for k in m.keys] == [2.0, 3.0, 4.0]
    back = SituationMemory.from_dict(m.to_dict())
    assert back.max_items == 3 and back.labels == m.labels and np.allclose(back.keys, m.keys)
    d = m.to_dict()
    del d["max_items"]                                  # a file written before the cap existed
    assert SituationMemory.from_dict(d).max_items is None
    eng = SoulEngine(Profile("u"), EngineConfig(memory_max_items=2))
    assert eng.memory.max_items == 2


def test_an_unknown_state_in_answer_raises_a_value_error_that_names_the_valid_states():
    eng = SoulEngine(Profile("u"))
    d = eng.observe(Reading("u", T0, voice={"calm": 0.3, "energized": 0.2, "tense": 0.3, "low": 0.2}))
    with pytest.raises(ValueError, match="expected one of") as info:
        eng.answer(d.reading_index, "happy")
    assert all(s in str(info.value) for s in STATES)
    with pytest.raises(ValueError, match="expected one of"):
        eng.answer(999, "happy")                        # the state is checked before the reading is looked up
