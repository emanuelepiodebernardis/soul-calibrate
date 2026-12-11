"""Selective feedback (docs/41): the plausible set on each decision and the two opt-in threshold rules."""

import pytest

from soulcal import feedback_sim as S
from soulcal.engine import ASK, SPEAK, EngineConfig, SoulEngine
from soulcal.schema import STATES, Profile
from soulcal.synthetic import generate


def _until(engine, readings, action):
    """Feed readings until the engine takes ``action``; return that decision and the readings left."""
    for i, r in enumerate(readings):
        d = engine.observe(r)
        if d.action == action:
            return d, readings[i + 1:]
    raise AssertionError(f"the engine never chose to {action}")


def test_every_decision_carries_its_plausible_set_most_likely_first():
    readings, _, _ = generate(days=14, seed=3)
    eng = SoulEngine(Profile("u"))
    for r in readings:
        d = eng.observe(r)
        assert d.plausible and set(d.plausible) <= set(STATES)
        assert [d.proba[s] for s in d.plausible] == sorted((d.proba[s] for s in d.plausible), reverse=True)
        if d.action == SPEAK:
            assert d.plausible == [d.state]
        if d.action == ASK and "plausible states" in d.reason and "offered" not in d.reason:
            assert d.options == d.plausible


def test_by_default_a_spoken_reading_left_alone_does_not_move_the_thresholds():
    readings, _, _ = generate(days=14, seed=3)
    eng = SoulEngine(Profile("u"), EngineConfig(max_questions_per_day=0))
    for r in readings:
        eng.observe(r)
    assert eng.delta == 0.0


def test_silent_weight_narrows_after_an_uncorrected_spoken_reading_but_not_after_a_corrected_one():
    readings, _, _ = generate(days=14, seed=3)
    cfg = EngineConfig(max_questions_per_day=0, aci_silent_weight=0.3)
    eng = SoulEngine(Profile("u"), cfg)
    d, rest = _until(eng, readings, SPEAK)
    before = eng.delta
    eng.observe(rest[0])
    assert eng.delta == pytest.approx(before - cfg.aci_step * 0.3 * cfg.alpha)

    eng = SoulEngine(Profile("u"), cfg)
    d, rest = _until(eng, readings, SPEAK)
    wrong = next(s for s in STATES if s != d.state)
    eng.correct(d.reading_index, wrong)
    after_correction = eng.delta
    assert after_correction == pytest.approx(cfg.aci_step * (1 - cfg.alpha))   # a miss, at the full step
    nxt = eng.observe(rest[0])
    # the corrected reading is not also counted as a silent hit; only the new one can be, at the next reading
    assert eng.delta == pytest.approx(after_correction)
    assert (eng._last_spoken == nxt.reading_index) == (nxt.action == SPEAK)


def test_decaying_step_shrinks_with_the_number_of_answers():
    eng = SoulEngine(Profile("u"), EngineConfig(aci_decay=True))
    assert eng._aci_step() == pytest.approx(0.05)
    eng.n_feedback = 4
    assert eng._aci_step() == pytest.approx(0.025)
    eng.n_feedback = 100
    assert eng._aci_step() == pytest.approx(0.005)
    assert SoulEngine(Profile("u"))._aci_step() == 0.05            # off by default, whatever the count


def test_feedback_count_and_last_spoken_reading_survive_saving(tmp_path):
    readings, _, _ = generate(days=14, seed=3)
    cfg = EngineConfig(max_questions_per_day=0, aci_silent_weight=0.3, aci_decay=True)
    a = SoulEngine(Profile("u"), cfg)
    d, rest = _until(a, readings, SPEAK)
    a.correct(d.reading_index, next(s for s in STATES if s != d.state))
    d, rest = _until(a, rest, SPEAK)
    a.save(tmp_path / "s.json")
    b = SoulEngine.load(tmp_path / "s.json")
    assert (b.n_feedback, b._last_spoken) == (a.n_feedback, a._last_spoken) == (1, d.reading_index)
    for r in rest[:20]:
        assert a.observe(r).proba == b.observe(r).proba
        assert a.delta == b.delta


def test_the_simulation_runs_and_reports_every_rule_and_setting():
    rows = S.one_person(0, EngineConfig(), correct_p=0.3, days=7)
    assert len(rows) == 21 and all(r[0] in ("speak", "ask", "quiet") and 1 <= r[2] <= 4 for r in rows)
    cells = [{"rule": r, "threshold": t, "correction_rate": c,
              "last": {"coverage": 0.9 + 0.01 * i, "speaks": 0.5, "right_when_speaking": 0.9}}
             for i, r in enumerate(S.RULES) for t in S.THRESHOLDS for c in S.CORRECTION_RATES]
    summary = S.summarise(cells)
    assert set(summary) == set(S.RULES)
    assert summary["current"]["worst_under"] == 0.0 and summary["decaying step"]["worst_over"] == pytest.approx(0.02)
    assert S.table(cells).count("\n") == 1 + len(S.RULES) * len(S.THRESHOLDS)
