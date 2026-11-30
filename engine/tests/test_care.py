"""Tests for the two layers of care (docs/33)."""

from __future__ import annotations

from soulcal import care, care_sim


def test_care_graph_is_complete():
    g = care.graph()
    ids = {n["id"] for n in g["nodes"]}
    for c, v in care.CONCERNS.items():
        assert f"measure:{v['measure']}" in ids and f"programme:{v['programme']}" in ids
        assert v["processes"] and all(p in care.PROCESSES for p in v["processes"])
    for k, v in care.PROGRAMMES.items():
        assert v["source"] and 0 < v["effect"] < 1.5
        assert all(t in care.TECHNIQUES for t in v["techniques"])
    for t in care.CORE:                                   # Layer 1 has a light form of every core technique
        assert care.TECHNIQUES[t]["light"]
    assert all(l["source"] in ids and l["target"] in ids for l in g["links"])


def test_sleep_leads_low_mood_and_social_anxiety_is_its_own_track():
    p = care.plan(care.Intake(["sleep", "low_mood", "social_anxiety"], {"ISI": 18, "PHQ-9": 13, "Mini-SPIN": 8}))
    assert p.active == ["sleep", "social"] and p.queue == ["activation"]
    assert ["social_anxiety"] in p.clusters and p.covered["low_mood"] == "sleep"


def test_pinned_concern_goes_first_and_below_cutoff_stays_light():
    p = care.plan(care.Intake(["sleep", "low_mood"], {"ISI": 18, "PHQ-9": 6}, pinned="sleep"))
    assert p.active == ["sleep"] and p.light == ["low_mood"]
    q = care.plan(care.Intake(["sleep", "low_mood"], {"ISI": 18, "PHQ-9": 13}, pinned="low_mood"))
    assert q.active[0] == "activation"


def test_risk_goes_to_people_and_suggestions_are_only_offered():
    r = care.plan(care.Intake(["low_mood"], {"PHQ-9": 20}, risk=True))
    assert r.route_to_people and not r.active
    s = care.plan(care.Intake(["sleep"], {"ISI": 15}, suggested=["worry"]))
    assert "worry" in s.to_offer and all(a != "worry" for a in s.active)


def test_review_steps_down_or_brings_a_person():
    assert care.review("low_mood", 4, 15, 7, 5) == "step_down"
    assert care.review("low_mood", 6, 15, 14, 5) == "person_review"
    assert care.review("low_mood", 2, 15, 14, 5) == "continue"


def test_layer1_offers_are_light():
    o = care.layer1_offers("tense", night=True, awake_minutes=30, wants_to_text=True)
    assert any("Calm now" in x for x in o) and any("Drafts" in x for x in o) and any("Get up" in x for x in o)


def test_simulation_matches_the_literature_it_is_built_on():
    c = care_sim.calibration_check(n=8000)
    assert abs(c["sleep_on_sleep"] - 0.76) < 0.08 and abs(c["sleep_on_low_mood"] - 0.48) < 0.06
    assert abs(c["app_with_symptoms"] - 0.52) < 0.03 and abs(c["app_unselected"] - 0.21) < 0.04


def test_flags_beat_generic_and_layer1_and_reading_helps():
    t = care_sim.summarise(care_sim.simulate(600, 1))
    assert t["layer1"]["gain_worst"] < t["generic"]["gain_worst"] < t["planner"]["gain_worst"]
    assert t["planner_reading"]["gain_worst"] >= t["planner"]["gain_worst"]
    assert t["planner"]["gain_no_problem"] < 0.05          # programmes do little for people without the problem


def test_the_reading_suggests_but_never_adds():
    states = ["low"] * 5 + ["calm"] * 5
    s = care.suggest_from_readings(states, night_awake_minutes=[40, 35, 50, 31, 0], calm_now_per_day=[0, 1],
                                   flags=["sleep"])
    assert s == ["low_mood"]
    p = care.plan(care.Intake(["sleep"], {"ISI": 16}, suggested=s))
    assert p.to_offer == ["low_mood"] and "activation" not in p.active + p.queue
