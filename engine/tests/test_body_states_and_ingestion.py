"""Tests for the body states (docs/35) and one tap, many answers (docs/36)."""

from __future__ import annotations

import numpy as np

from soulcal import body_states as B, ingestion as I

NORMS = B.Norms(mean={"heart_rate": 70, "hrv_rmssd": 40, "eda": 2, "motion": 0},
                sd={"heart_rate": 8, "hrv_rmssd": 10, "eda": 1, "motion": 1})


def test_no_hormone_values_are_claimed():
    assert "oxytocin" in B.NOT_ESTIMATED
    text = B.what_the_body_says(1.2, -0.6, 0.8)
    assert "cortisol" not in text.lower() and "oxytocin" not in text.lower()
    assert text.endswith("How does it feel to you?")       # the body says how activated, the person says how it feels


def test_a_walk_is_not_stress():
    still = B.Window(0, heart_rate=86, hrv_rmssd=30, eda=3, motion=0)
    walking = B.Window(0, heart_rate=86, hrv_rmssd=30, eda=3, motion=3)
    assert B.axes(walking, NORMS)[0] < B.axes(still, NORMS)[0]


def test_load_builds_slowly_and_the_night_counts():
    load = B.BodyLoad()
    first = load.update(B.Window(0), 2.0, -1.0)
    for m in range(5, 120, 5):
        v = load.update(B.Window(m), 2.0, -1.0)
    assert 0 < first < v                                    # minutes, not seconds
    night = B.BodyLoad()
    for m in range(0, 30, 5):
        night.update(B.Window(m, asleep=True), 1.5, -1.0)
    assert night.current() > 0


def test_the_personal_map_moves_toward_the_persons_answers_and_ignores_hinted_ones():
    m = B.StateMap()
    own_tense = (0.2, 0.9, -0.2)                            # this person's tension looks unlike most people's
    before = m.proba(own_tense)["tense"]
    for _ in range(20):
        m.learn(own_tense, "tense")
    assert m.proba(own_tense)["tense"] > before
    n = dict(m.counts)
    m.learn(own_tense, "calm", after_hint=True)
    assert m.counts == n


def test_the_mirror_waits_for_enough_answers_of_the_persons_own():
    m = B.StateMap()
    x = (1.0, -0.6, 0.6)
    assert m.mirror(x) is None
    for _ in range(B.MIRROR_MIN + 3):
        m.learn(x, "tense")
    assert m.mirror(x) == "tense"


def test_pictures_cover_the_four_states_twice_and_a_neutral():
    by_state = {}
    for fig, (s, _, _) in B.PICTURES.items():
        by_state.setdefault(s, []).append(fig)
    assert all(len(by_state[s]) == 2 for s in ("calm", "energized", "tense", "low")) and by_state[None] == ["neutral"]


def test_cortisol_anchor_shrinks_to_the_population_with_few_samples():
    a = B.CortisolAnchor()
    assert a.fit() == (0.0, a.pop_slope)
    for h, l in ((1, 0.2), (5, 1.0), (9, -0.5), (3, 0.6)):
        a.add(h, l, B.CortisolAnchor.rhythm(h) + 0.3 + 0.9 * l)
    off, slope = a.fit()
    assert 0 < off < 0.3 and a.pop_slope < slope < 0.9


def test_one_tap_answers_several_things():
    c = I.field_cell(0, 0)
    assert {"pleasure", "activation", "intensity", "state", "finer"} <= set(c)
    assert c["state"] == "tense" and c["pleasure"] < 0 < c["activation"]
    assert all(len(rows) == 3 and all(len(r) == 3 for r in rows) for rows in I.SKINS.values())


def test_the_chooser_prefers_the_ask_that_settles_most_per_second():
    doubts = {"state": I.Doubt("state", np.ones(4) / 4), "contact": I.Doubt("contact", np.array([0.5, 0.5])),
              "step": I.Doubt("step", np.array([0.5, 0.5]))}
    field = I.Ask("mood field", I.SECONDS["mood_field"], {"state": I.noisy_channel(4, 0.8)})
    words = I.Ask("word question", I.SECONDS["word_question"], {"state": I.noisy_channel(4, 0.8)})
    card = I.Ask("evening card", 3.5, {"contact": I.noisy_channel(2, 0.95), "step": I.noisy_channel(2, 0.95)})
    chosen = I.choose([words, field, card], doubts, seconds=6.0)
    assert field in chosen and words not in chosen and card in chosen


def test_the_adaptive_check_stops_early_when_the_answer_is_clear_and_not_when_it_is_close():
    clear = I.AdaptiveCheck(prior=I.prior_from_days(0.05, 14))
    while (i := clear.next_item()) is not None:
        clear.answer(i, 0)
    close = I.AdaptiveCheck(prior=I.prior_from_days(0.4, 14))
    vals = [1, 1, 1, 2, 1, 1, 1, 1, 1]
    while (i := close.next_item()) is not None:
        close.answer(i, vals[i])
    assert len(clear.asked) <= 3 < len(close.asked)
    assert clear.p_above() < 0.1


def test_the_ladder_s_unseen_steps_become_doubts_on_one_evening_card():
    from soulcal import care_ladder as L
    lad = L.Ladder({"sleep": 1.0, "low_mood": 1.0})
    lad.accept("sleep", 0, 1)          # seen by the bracelet
    lad.accept("activate", 0, 1)       # not seen
    lad.record_week({"sleep": 6, "activate": 3})
    d = I.ladder_doubts(lad)
    assert list(d) == ["step:activate"] and 0.3 < d["step:activate"].p[1] < 0.6
    d["contact"] = I.Doubt("contact", np.array([0.5, 0.5]))
    card = I.evening_card(d)
    assert set(card.informs) == {"step:activate", "contact"} and card.expected_gain(d) > 1.0
