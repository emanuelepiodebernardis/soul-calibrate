"""Tests for small steps first (docs/34)."""

from __future__ import annotations

import pytest

from soulcal import care, care_ladder as L, care_ladder_sim as S


def test_each_track_reaches_its_published_effect():
    for k, t in L.TRACKS.items():
        full = {}
        for r in range(3):
            for p, v in L.rung_deltas(k, r).items():
                full[p] = full.get(p, 0.0) + v
        assert L.concern_gain(full, t["index"]) == pytest.approx(t["full_effect"])
        assert [x[1] for x in t["rungs"]] == sorted(x[1] for x in t["rungs"])   # effort grows rung by rung
        assert t["source"]


def test_one_problem_starts_on_its_own_track_and_many_start_on_sleep():
    first = {c: L.Ladder({c: 1.0}).candidates()[0][1] for c in ("low_mood", "worry", "social_anxiety", "panic")}
    assert first == {"low_mood": "activate", "worry": "worry", "social_anxiety": "connect", "panic": "body"}
    many = L.Ladder({"sleep": 1.0, "low_mood": 1.0, "worry": 1.0})
    assert many.candidates()[0][1:] == ("sleep", 0)
    assert all(r == 0 for _, _, r in many.candidates())   # everyone starts on a first rung


def test_panic_steps_only_for_panic_and_gates_need_the_partner():
    assert all(k != "body" for _, k, _ in L.Ladder({"social_anxiety": 1.0}).candidates())
    lad = L.Ladder({"sleep": 1.0})
    lad.accept("sleep", 1, 1)
    lad.steps[0].days = [7] * 30
    assert ("sleep", 2) not in [c[1:] for c in lad._candidates()]
    lad.allow_gate = True
    assert ("sleep", 2) in [c[1:] for c in lad._candidates()]


def test_the_next_step_waits_for_readiness_and_the_load_ceiling():
    lad = L.Ladder({"sleep": 1.0, "low_mood": 1.0, "worry": 1.0})
    track, rung = lad.offer(1)
    lad.accept(track, rung, 1)
    lad.record_week({track: 2})
    assert lad.offer(2) is None                      # one weak week: not ready
    lad.record_week({track: 5})
    lad.record_week({track: 5})
    nxt = lad.offer(4)
    assert nxt is not None
    new = lad.current_load() + L.TRACKS[nxt[0]]["rungs"][nxt[1]][1] / L.RAMP_WEEKS
    assert new <= lad.ceiling()


def test_never_more_than_three_steps_and_habits_free_a_place():
    lad = L.Ladder({"sleep": 1.0, "low_mood": 1.0, "worry": 1.0, "stress": 1.0}, allow_gate=True)
    for w in range(1, 40):
        o = lad.offer(w)
        if o:
            lad.accept(*o, w)
        assert len(lad.steps) <= L.MAX_ACTIVE
        lad.record_week({s.track: 6 for s in lad.steps})
    assert lad.habits                                 # done regularly, steps became kept habits


def test_a_step_that_lapses_is_paused_without_dropping_the_rest():
    lad = L.Ladder({"sleep": 1.0, "worry": 1.0})
    lad.accept("sleep", 0, 1)
    lad.accept("worry", 0, 3)
    for _ in range(2):
        lad.record_week({"sleep": 6, "worry": 0})
    assert [s.track for s in lad.steps] == ["sleep"] and [s.track for s in lad.paused] == ["worry"]
    assert ("worry", 0) in [c[1:] for c in lad.candidates()]   # it can come back at the same rung


def test_the_ladder_knows_when_it_is_enough():
    lad = L.Ladder({"panic": 1.0}, allow_gate=True)
    offered = set()
    for w in range(1, 120):
        o = lad.offer(w)
        if o:
            lad.accept(*o, w)
            offered.add(o)
        lad.record_week({s.track: 7 for s in lad.steps})
    assert len(offered) < 3 * len(L.TRACKS)            # not every step of every track
    assert not lad.candidates() or all(v < L.VALUE_FLOOR * lad.first_value for v, _, _ in lad._candidates()) \
        or lad.steps


def test_small_steps_keep_more_people_than_everything_at_once():
    t = S.summarise(S.simulate(500, 1, strategies=["all_at_once", "programmes", "ladder"]))
    assert t["ladder"]["3+"]["90 days"]["engaged"] > t["programmes"]["3+"]["90 days"]["engaged"]
    assert t["ladder"]["3+"]["90 days"]["engaged"] > t["all_at_once"]["3+"]["90 days"]["engaged"]
    assert t["ladder"]["1"]["1 year"]["gain_worst"] > t["programmes"]["1"]["1 year"]["gain_worst"]
    assert t["all_at_once"]["3+"]["90 days"]["gain_worst"] < t["programmes"]["3+"]["90 days"]["gain_worst"]


def test_the_review_constants_are_shared_with_docs_33():
    assert care.NOT_ON_TRACK_WEEK == 6 and care.REVIEW_WEEKS == 2


def test_the_bracelet_confirms_what_it_can_see_and_the_person_answers_the_rest():
    lad = L.Ladder({"sleep": 1.0, "low_mood": 1.0})
    lad.accept("sleep", 0, 1)
    lad.accept("activate", 0, 1)
    week = {"wake_minutes": [5, 10, 45, -20, 0, 90, 15]}
    sleep = [s for s in lad.steps if s.track == "sleep"][0]
    act = [s for s in lad.steps if s.track == "activate"][0]
    assert L.days_seen(sleep, week) == 5
    assert L.days_seen(act, week) is None
    assert len(L.questions_this_week(lad)) == 1          # only the step nothing can see
