"""Tests for clinically inspired paths open to everyone (docs/37)."""

from __future__ import annotations

from soulcal import care, paths, paths_sim


def test_every_concern_has_an_open_path():
    assert set(paths.TOPICS) == set(care.CONCERNS)
    for v in paths.TOPICS.values():
        assert v["title"] and v["from"]


def test_anyone_can_choose_a_path_without_a_questionnaire():
    p = paths.open_plan(["stress"])
    assert p.paths == ["stress"] and p.first_steps and not p.signpost and not p.route_to_people


def test_reflections_order_but_never_gate():
    # a low score does not remove a path the person chose
    p = paths.open_plan(["sleep", "worry"], {"ISI": 2, "GAD-7": 1})
    assert set(p.paths) == {"sleep", "worry"}


def test_pinned_goes_first():
    assert paths.open_plan(["sleep", "worry", "low_mood"], pinned="low_mood").paths[0] == "low_mood"


def test_high_reflection_signposts_without_stopping_the_path():
    p = paths.open_plan(["low_mood"], {"PHQ-9": 15})
    assert p.signpost and p.paths == ["low_mood"]
    assert "professional" in p.signpost[0]


def test_risk_goes_to_people_first():
    p = paths.open_plan(["low_mood"], risk=True)
    assert p.route_to_people and not p.paths


def test_professional_only_techniques_are_never_offered_in_app():
    assert set(paths.PROFESSIONAL_ONLY) == {k for k, v in care.TECHNIQUES.items() if v.get("gate")}
    for k in paths.PROFESSIONAL_ONLY:
        assert paths.everyday_form(k) is None
    assert all(paths.everyday_form(k) for k in care.TECHNIQUES if k not in paths.PROFESSIONAL_ONLY)


def test_six_weeks_without_change_offers_other_ways():
    assert paths.after_review("sleep", 6, improved=False)
    assert paths.after_review("sleep", 6, improved=True) is None
    assert paths.after_review("sleep", 3, improved=False) is None


def test_open_reaches_more_people_with_a_problem_and_costs_little_to_others():
    t = paths_sim.summarise(paths_sim.simulate(800))
    assert t["open"]["reached_share"] > t["gated"]["reached_share"]
    assert t["open"]["gain_problem_all_1 year"] >= t["gated"]["gain_problem_all_1 year"]
    assert t["open"]["gain_curious_1 year"] >= 0
