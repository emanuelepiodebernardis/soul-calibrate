"""Tests for the checks at the door and the one loop from inputs to outputs (docs/38)."""

from __future__ import annotations

import csv
from datetime import datetime, timedelta

import pytest

from soulcal import ingestion as I
from soulcal.companion import Companion
from soulcal.schema import Profile, Reading, check_reading, clean_reading, read_csv_checked
from soulcal.synthetic import generate

T0 = datetime(2026, 12, 1, 9, 0)


def test_clean_reading_renormalises_and_drops_what_cannot_be_trusted():
    r = Reading("u", T0, text={"calm": 2.0, "tense": 2.0, "bored": 1.0}, voice={"calm": -1, "low": 0.0},
                heart_rate=400.0, hrv_rmssd=float("nan"), skin_temp=33.0, self_report="angry")
    c, problems = clean_reading(r)
    assert c.text == {"calm": 0.5, "energized": 0.0, "tense": 0.5, "low": 0.0}
    assert c.voice is None and c.heart_rate is None and c.hrv_rmssd is None and c.skin_temp == 33.0
    assert c.self_report is None and len(problems) >= 5


def test_a_good_reading_passes_unchanged():
    r = Reading("u", T0, text={"calm": 0.7, "energized": 0.1, "tense": 0.1, "low": 0.1}, heart_rate=64.0)
    assert check_reading(r) == []


def test_reading_needs_a_user_and_a_time():
    with pytest.raises(ValueError):
        clean_reading(Reading("", T0))
    with pytest.raises(ValueError):
        clean_reading(Reading("u", "2026-12-01"))


def test_bad_rows_are_reported_not_fatal(tmp_path):
    p = tmp_path / "in.csv"
    with open(p, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["user_id", "timestamp", "text_calm", "text_tense", "heart_rate", "self_report"])
        w.writerow(["u", "2026-12-01T09:00", "0.8", "0.2", "70", "calm"])
        w.writerow(["u", "not a date", "", "", "", ""])
        w.writerow(["", "2026-12-01T10:00", "", "", "", ""])
        w.writerow(["u", "2026-12-01T11:00", "abc", "1", "999", "fine"])
    rs, problems = read_csv_checked(p)
    assert len(rs) == 2 and rs[1].heart_rate is None and rs[1].self_report is None
    assert any(x.startswith("line 3") for x in problems) and any(x.startswith("line 4") for x in problems)
    assert any(x.startswith("line 5") for x in problems)


def test_chooser_skips_an_ask_that_does_not_fit_and_takes_a_shorter_one():
    doubts = {"a": I.Doubt("a", [0.5, 0.5]), "b": I.Doubt("b", [0.5, 0.5])}
    long_ = I.Ask("long", 30.0, {"a": I.noisy_channel(2, 0.99), "b": I.noisy_channel(2, 0.99)})
    short = I.Ask("short", 2.0, {"a": I.noisy_channel(2, 0.9)})
    assert [a.name for a in I.choose([long_, short], doubts, seconds=10)] == ["short"]


def _run(days=14):
    rs, truth, _ = generate(days=days, seed=3)
    c = Companion(Profile("u"))
    moments = []
    for r, t in zip(rs, truth):
        m = c.observe(r, resting_hr=65)
        moments.append(m)
        if m.action == "ask":
            c.answer(m.index, t)
    return c, rs, moments


def test_every_reading_gets_an_action_and_a_reason_for_the_wrist():
    c, rs, moments = _run()
    assert len(moments) == len(rs)
    for m in moments:
        assert m.action in ("speak", "ask", "quiet")
        assert m.touch is not None and m.touch.reason
        assert (m.text is None) == (m.action == "quiet")
        assert m.offers or m.action != "speak"
        assert not m.offers or m.action != "quiet"          # a quiet moment offers nothing


def test_the_body_is_described_when_the_bracelet_is_worn_and_its_norms_are_the_engines():
    c, rs, moments = _run()
    worn = [m for r, m in zip(rs, moments) if r.heart_rate is not None]
    described = [m for m in worn if m.body]
    assert len(described) >= len(worn) - 2         # all but the first readings, before a normal exists
    assert all(m.body.endswith("How does it feel to you?") for m in described)
    n = c._norms()
    assert abs(n.mean["heart_rate"] - c.engine.baseline.physio["heart_rate"].mean) < 1e-9


def test_answers_teach_the_body_map_but_not_from_its_own_hint():
    c, rs, moments = _run()
    assert sum(c.body_map.counts.values()) > 0
    idx = moments[-1].index
    c.hinted.add(idx)
    c.body_at[idx] = (0.0, 0.0, 0.0)
    before = sum(c.body_map.counts.values())
    c.answer(idx, "calm")
    assert sum(c.body_map.counts.values()) == before


def test_paths_feed_small_steps_and_the_evening_asks_only_what_the_bracelet_cannot_see():
    c, rs, _ = _run()
    plan = c.choose_paths(["social_anxiety"])
    assert plan.paths == ["social_anxiety"] and c.ladder is not None
    k, r = c.ladder.offer(1)
    c.accept_step(k, r, 1)
    e = c.end_of_day(rs[-1].timestamp.date().isoformat())
    assert all("Did it happen" in q for q in e.card)
    assert not any(s == "Feel easier with people" for s in e.suggestions)   # never suggest what was chosen


def test_professional_only_rungs_never_reach_the_ladder():
    c = Companion(Profile("u"))
    c.choose_paths(["sleep", "panic"], {"ISI": 27, "PDSS-SR": 28})
    gated = {("sleep", 2), ("body", 2)}
    for _ in range(6):
        cands = {(k, r) for _, k, r in c.ladder.candidates()}
        assert not cands & gated
        o = c.ladder.offer(1)
        if not o:
            break
        c.accept_step(*o, 1)
        c.ladder.record_week({s.track: 7 for s in c.ladder.steps})


def test_risk_stops_everything_until_a_person_clears_it():
    c, rs, _ = _run(3)
    m = c.observe(rs[0], risk=True)
    assert m.action == "people" and m.touch.action == "none"
    assert c.observe(rs[1]).action == "people"
    assert c.choose_paths(["sleep"]).route_to_people
    assert c.end_of_day("2026-12-01").route_to_people
    c.clear_risk()
    assert c.observe(rs[2] if len(rs) > 2 else rs[1]).action in ("speak", "ask", "quiet")


def test_calm_now_presses_point_to_a_path_in_the_evening():
    c = Companion(Profile("u"))
    for d in range(3):
        for k in range(3):
            c.calm_now(T0 + timedelta(days=d, minutes=10 * k), heart_rate=90)
    assert "Ride the waves" in c.end_of_day("2026-12-03").suggestions


def test_bad_input_is_fixed_and_reported_in_the_moment():
    c = Companion(Profile("u"))
    m = c.observe(Reading("u", T0, text={"calm": 3, "tense": 1}, heart_rate=-5))
    assert m.fixed and m.body is None


def test_an_empty_reading_is_not_counted_and_the_body_waits_for_a_normal():
    c = Companion(Profile("u"))
    m = c.observe(Reading("u", T0))
    assert m.action == "quiet" and m.index == -1 and c.engine.n_readings == 0
    first = c.observe(Reading("u", T0 + timedelta(minutes=5), heart_rate=70))
    assert first.body is None                      # no normal yet: nothing honest to say


def test_wrong_choices_fail_with_a_clear_message_even_with_python_O():
    from soulcal import care, paths
    from soulcal.presentation import Settings
    for bad in (lambda: Settings(lens="tea leaves"), lambda: care.Intake(["insomnia"]),
                lambda: care.Intake(["sleep"], pinned="worry"), lambda: paths.open_plan(["sleeep"]),
                lambda: paths.open_plan(["sleep"], pinned="worry"), lambda: paths.open_plan(["sleep"], {"PHQ9": 3})):
        with pytest.raises(ValueError):
            bad()


def test_reflections_out_of_range_are_clamped():
    from soulcal import paths
    assert paths.severity_of(["low_mood"], {"PHQ-9": 99})["low_mood"] == 1.5
