"""Tests for the soulcal engine."""

from __future__ import annotations

from datetime import date, datetime, timedelta

import numpy as np

from soulcal import EngineConfig, Profile, Reading, SoulEngine, basic_emotions_to_states, read_csv, write_csv
from soulcal.astro import moon_phase, sun_sign
from soulcal.baseline import PersonalBaseline
from soulcal.patterns import _bh, _fisher_two_sided, find_patterns
from soulcal.run import run_stream
from soulcal.synthetic import generate

T0 = datetime(2026, 9, 7, 19, 0)


def test_basic_emotions_map_to_four_states():
    p = basic_emotions_to_states({"angry": 0.7, "sad": 0.3})
    assert abs(sum(p.values()) - 1) < 1e-9 and p["tense"] > p["low"] > 0


def test_baseline_removes_a_personal_expression_bias():
    b = PersonalBaseline()
    serious = {"calm": 0.1, "energized": 0.1, "tense": 0.7, "low": 0.1}
    for i in range(30):
        b.update(Reading("u", T0 + timedelta(hours=i), face=serious))
    logits = b.channel_logits(Reading("u", T0, face=serious))
    assert np.allclose(logits["face"], 0.0, atol=0.15)   # a usual face says nothing new


def test_missing_channels_are_skipped():
    eng = SoulEngine(Profile("u"))
    d = eng.observe(Reading("u", T0, heart_rate=70))
    assert d.action in ("speak", "ask", "quiet") and abs(sum(d.proba.values()) - 1) < 1e-9


def test_question_budget_is_respected():
    eng = SoulEngine(Profile("u"), EngineConfig(max_questions_per_day=1, thresholds=[0.99] * 4))
    flat = {"calm": 0.3, "energized": 0.3, "tense": 0.2, "low": 0.2}
    actions = [eng.observe(Reading("u", T0 + timedelta(minutes=10 * i), voice=flat)).action for i in range(5)]
    assert actions.count("ask") <= 1


def test_answers_change_the_next_reading_of_the_same_situation():
    eng = SoulEngine(Profile("u"), EngineConfig(thresholds=[0.95] * 4))
    flat = {"calm": 0.3, "energized": 0.2, "tense": 0.3, "low": 0.2}
    before = eng.observe(Reading("u", T0, voice=flat))
    for k in range(4):
        d = eng.observe(Reading("u", T0 + timedelta(days=7 * (k + 1)), voice=flat))
        eng.answer(d.reading_index, "tense")
    after = eng.observe(Reading("u", T0 + timedelta(days=35), voice=flat))
    assert after.proba["tense"] > before.proba["tense"]


def test_save_and_load_keep_the_state(tmp_path):
    readings, truth, _ = generate(days=7, seed=1)
    res = run_stream(readings, truth, Profile("u"), EngineConfig())
    res.engine.save(tmp_path / "s.json")
    eng = SoulEngine.load(tmp_path / "s.json")
    r = readings[-1]
    assert np.isclose(eng.observe(r).proba["calm"], res.engine.observe(r).proba["calm"])


def test_csv_round_trip(tmp_path):
    readings, _, _ = generate(days=2, seed=2)
    write_csv(readings, tmp_path / "r.csv")
    back = read_csv(tmp_path / "r.csv")
    assert len(back) == len(readings) and back[0].timestamp == readings[0].timestamp


def test_full_loop_beats_todays_generic_reading():
    acc = {}
    for name, cfg, learn in (("generic", EngineConfig(personal=False, max_questions_per_day=0), False),
                             ("loop", EngineConfig(), True)):
        last = []
        for sd in range(6):
            readings, truth, _ = generate(days=42, seed=sd)
            res = run_stream(readings, truth, Profile("u"), cfg, learn=learn, seed=sd)
            last.append(np.mean([w["accuracy"] for w in res.weekly[-2:]]))
        acc[name] = np.mean(last)
    assert acc["loop"] > acc["generic"] + 0.1


def test_astro_reference_dates():
    assert sun_sign(date(1990, 5, 17)) == "Taurus" and sun_sign(date(1990, 1, 5)) == "Capricorn"
    assert moon_phase(datetime(2024, 1, 25, 18))[0] == "full moon"      # full moon of 25 January 2024
    assert moon_phase(datetime(2024, 1, 11, 12))[0] == "new moon"       # new moon of 11 January 2024


def test_statistics_helpers():
    assert _fisher_two_sided(10, 0, 0, 10) < 0.001 and _fisher_two_sided(5, 5, 5, 5) > 0.99
    q = _bh([0.01, 0.04, 0.03, 0.5])
    assert all(a >= b for a, b in zip(q, [0.01, 0.04, 0.03, 0.5]))


def test_pattern_finder_supports_planted_patterns_and_not_the_moon():
    readings, truth, _ = generate(days=56, seed=3)
    links = find_patterns(readings, truth)
    supported = [lk for lk in links if lk.status == "supported"]
    assert supported, "the planted routine should produce supported links"
    assert not [lk for lk in supported if lk.layer == "reflection"], "no moon effect is planted"


def test_soul_bench_ladder_runs_and_full_loop_beats_generic():
    from soulcal.bench import soul_bench
    readings, truth, _ = generate(days=42, seed=4)
    res = soul_bench(readings, truth)
    assert set(res) >= {"B0 user's own average", "B4 all channels, generic", "B6 full loop"}
    assert res["B6 full loop"]["accuracy_last_weeks"] > res["B4 all channels, generic"]["accuracy_last_weeks"]


def test_no_question_from_body_signals_alone():
    eng = SoulEngine(Profile("u"), EngineConfig(thresholds=[0.99] * 4))
    d = eng.observe(Reading("u", T0, heart_rate=90, hrv_rmssd=20))
    assert d.action != "ask"


def test_user_chosen_hours_and_light_budget():
    flat = {"calm": 0.45, "energized": 0.45, "tense": 0.05, "low": 0.05}   # two plausible states
    eng = SoulEngine(Profile("u"), EngineConfig(thresholds=[0.7] * 4, question_hours=(18, 23)))
    morning = eng.observe(Reading("u", T0.replace(hour=9), voice=flat))
    evening = eng.observe(Reading("u", T0.replace(hour=20), voice=flat))
    assert morning.action != "ask" and evening.action == "ask"
    light = SoulEngine(Profile("u"), EngineConfig(thresholds=[0.7] * 4, max_questions_per_day=0.5))
    asks = [light.observe(Reading("u", T0 + timedelta(days=d), voice=flat)).action == "ask" for d in range(4)]
    assert asks == [False, True, False, True]   # one question every other day


def test_free_note_teaches_like_an_answer():
    eng = SoulEngine(Profile("u"), EngineConfig(thresholds=[0.95] * 4, max_questions_per_day=0))
    flat = {"calm": 0.3, "energized": 0.2, "tense": 0.3, "low": 0.2}
    before = eng.observe(Reading("u", T0, voice=flat))
    for k in range(4):
        d = eng.observe(Reading("u", T0 + timedelta(days=7 * (k + 1)), voice=flat))
        eng.note(d.reading_index, "energized")
    after = eng.observe(Reading("u", T0 + timedelta(days=35), voice=flat))
    assert after.proba["energized"] > before.proba["energized"]


def test_wide_question_offers_the_most_likely_states():
    flat = {"calm": 0.3, "energized": 0.28, "tense": 0.22, "low": 0.2}
    narrow = SoulEngine(Profile("u"), EngineConfig(thresholds=[0.95] * 4))
    wide = SoulEngine(Profile("u"), EngineConfig(thresholds=[0.95] * 4, ask_wide=True))
    assert narrow.observe(Reading("u", T0, voice=flat)).action == "quiet"
    d = wide.observe(Reading("u", T0, voice=flat))
    assert d.action == "ask" and len(d.options) == 3


def test_level_of_detail_shows_main_state_until_fine_is_sure():
    from soulcal.detail import EXAMPLE_PARENT, is_right, level_of_detail
    unsure = {s: 0.0 for s in EXAMPLE_PARENT} | {"calm": 0.45, "content": 0.45, "tired": 0.10}
    d = level_of_detail(unsure, EXAMPLE_PARENT, tau_fine=0.2, tau_coarse=0.2)
    assert (d.level, d.state) == ("coarse", "calm") and is_right(d, "content", EXAMPLE_PARENT)
    sure = {s: 0.0 for s in EXAMPLE_PARENT} | {"content": 0.9, "calm": 0.1}
    assert level_of_detail(sure, EXAMPLE_PARENT).state == "content"
    torn = {s: 0.0 for s in EXAMPLE_PARENT} | {"calm": 0.4, "anxious": 0.35, "tired": 0.25}
    d = level_of_detail(torn, EXAMPLE_PARENT)
    assert d.level == "ask" and set(d.options) == {"calm", "anxious", "tired"}
    assert level_of_detail(torn, EXAMPLE_PARENT, can_ask=False).level == "quiet"


def test_archetype_start_and_no_match_far_away():
    import numpy as np
    from soulcal import archetypes as A
    from soulcal.run import run_stream
    from soulcal.schema import Profile
    from soulcal.synthetic import generate
    rng = np.random.default_rng(0)
    cohort = []
    for name, kind in A.TYPES.items():
        for i in range(3):
            p = A._person(kind, f"{name}-{i}", rng)
            r, y, _ = generate(days=14, seed=i, person=p)
            cohort.append((r[:12], run_stream(r, y, Profile(p.user_id), seed=i).engine))
    model = A.fit(cohort, k=3, radius_margin=5.0)   # small cohort: wider radius
    assert sum(a.members for a in model.archetypes) == 9
    r, _, _ = generate(days=4, seed=99, person=A._person(A.TYPES["masks with words"], "new", rng))
    eng, k = model.start_engine(Profile("new"), r)
    assert k is not None and np.allclose(eng.head.W, model.archetypes[k].W)
    far = A.signature(r) + 100 * model.scale
    assert model.match(far)[0] is None


def test_pulse_only_when_sure_of_tension_and_never_while_moving():
    from datetime import datetime
    from soulcal.schema import Decision, Reading
    from soulcal.support import NONE, OFFER, PULSE, SupportConfig, SupportPolicy
    sp = SupportPolicy(SupportConfig(hold_out=0.0))
    ts = datetime(2026, 9, 7, 19, 0)
    still = Reading("u", ts, heart_rate=80.0, motion=0.2)
    tense = Decision(action="speak", state="tense", options=[], proba={})
    s = sp.decide(tense, still, resting_hr=60.0)
    assert s.action == PULSE and s.screen_text and s.voice_text is None
    if s.pattern == "slow_heartbeat":
        assert s.rate_per_minute == 64.0            # 80% of the heart rate right now (80), never faster
    else:
        assert s.rate_per_minute == 6.0             # breathing starts at 6 a minute, then learns the resonance rate
    assert sp.decide(tense, Reading("u", ts.replace(hour=20), heart_rate=80.0, motion=0.2)).reason == "cooldown"
    sp2 = SupportPolicy(SupportConfig(hold_out=0.0))
    assert sp2.decide(tense, Reading("u", ts, heart_rate=120.0, motion=1.6)).action == NONE      # gym
    assert sp2.decide(Decision("speak", "energized", [], {}), still).action == NONE             # excitement
    assert sp2.decide(Decision("ask", None, ["tense", "energized"], {}), still).action == OFFER
    sp2.record_outcome(0, 40.0, 50.0)                                                            # unknown id: ignored


def test_breathing_rate_learns_the_person_resonance():
    from datetime import datetime, timedelta
    from soulcal.schema import Decision, Reading
    from soulcal.support import SupportConfig, SupportPolicy
    sp = SupportPolicy(SupportConfig(hold_out=0.0, cooldown_minutes=0, max_per_day=99), seed=1)
    sp._pattern = lambda: "breathing"
    tense = Decision(action="speak", state="tense", options=[], proba={})
    t0 = datetime(2026, 9, 7, 12, 0)
    for k in range(120):
        s = sp.decide(tense, Reading("u", t0 + timedelta(hours=k), heart_rate=80.0, motion=0.1))
        gain = 10 * (1.0 - abs(s.rate_per_minute - 5.0))          # this person's resonance: 5 a minute
        sp.record_outcome(s.support_id, 0.0, gain)
    assert sp.effect_report()["resonance_rate"] == 5.0


def test_body_only_moment_invites_a_voice_note_once_a_day():
    from datetime import datetime
    from soulcal.schema import Decision, Reading
    from soulcal.support import INVITE, SupportConfig, SupportPolicy
    sp = SupportPolicy(SupportConfig(hold_out=0.0))
    unsure = Decision(action="quiet", state=None, options=[], proba={"tense": 0.4, "energized": 0.4, "calm": 0.1, "low": 0.1})
    body = Reading("u", datetime(2026, 9, 7, 15, 0), heart_rate=82.0, motion=0.2)
    assert sp.decide(unsure, body, resting_hr=65.0).action == INVITE
    assert sp.decide(unsure, Reading("u", datetime(2026, 9, 7, 18, 0), heart_rate=84.0, motion=0.2),
                     resting_hr=65.0).action != INVITE          # at most once a day
    talking = Reading("u", datetime(2026, 9, 8, 15, 0), heart_rate=82.0, motion=0.2,
                      voice={"calm": 0.25, "energized": 0.25, "tense": 0.25, "low": 0.25})
    assert sp.decide(unsure, talking, resting_hr=65.0).action != INVITE   # voice already there


def test_signature_from_tagged_readings_reads_the_person_and_shows_the_difference():
    import numpy as np
    from soulcal.anchors import SignatureModel
    rng = np.random.default_rng(0)
    pop = np.array([[0, 0, 0], [1, 1, 0], [1, 0, 1], [-1, -1, 0]], float)
    base = np.array([10.0, -5.0, 3.0])
    own = {"calm": np.zeros(3), "energized": np.array([0.0, 2.0, 0.0]),          # this person: tension shows in
           "tense": np.array([0.0, 0.0, 2.5]), "low": np.array([-2.0, 0.0, 0.0])}  # feature 3 only
    m = SignatureModel(n_features=3, population=pop, shrink=1.0)
    for _ in range(10):
        m.add_enrollment(base + rng.normal(0, 0.3, 3))
    for s, v in own.items():
        for _ in range(3):
            m.add_tagged(s, base + v + rng.normal(0, 0.3, 3), use_anchor=False)
    p = m.proba(base + own["tense"], use_anchor=False)
    assert max(p, key=p.get) == "tense"
    assert m.difference("tense", ["pitch", "energy", "jitter"])[0][0] == "jitter"
    m.set_anchor(base + np.array([1.0, 1.0, 1.0]))      # today's microphone adds +1 everywhere
    p = m.proba(base + np.array([1.0, 1.0, 1.0]) + own["low"])
    assert max(p, key=p.get) == "low"


def test_modes_ask_little_and_spread_the_sentences():
    from soulcal.anchors import MODES, offer_tagged_today, seconds_per_week
    assert seconds_per_week("light") < seconds_per_week("standard") < seconds_per_week("fast") < 4 * 60
    offers = []
    done = 0
    for day in range(7):
        o = offer_tagged_today("standard", done, 7 - day)
        offers.append(o)
        done += o
    assert done == MODES["standard"]["tagged_per_week"] and not all(offers)


def test_signature_feeds_the_voice_channel_and_is_saved(tmp_path):
    """Enrollment, anchor and tagged sentences go into the engine; a voice note with features is read by the signature."""
    from datetime import datetime, timedelta

    import numpy as np

    from soulcal.anchors import DEFAULT_POPULATION
    from soulcal.engine import EngineConfig, SoulEngine
    from soulcal.schema import Profile, Reading
    rng = np.random.default_rng(0)
    base = rng.normal(0, 3, 9)
    eng = SoulEngine(Profile("u"), EngineConfig())
    for _ in range(6):
        eng.enroll(base + rng.normal(0, 0.3, 9))
    eng.anchor(base)
    for _ in range(3):
        eng.tag("tense", base + DEFAULT_POPULATION[2] + rng.normal(0, 0.3, 9))
    x = base + DEFAULT_POPULATION[2]
    t = datetime(2026, 1, 5, 9)
    with_sig = eng.observe(Reading("u", t, voice_features=list(x), heart_rate=80, hrv_rmssd=35))
    assert max(with_sig.proba, key=with_sig.proba.get) == "tense"
    assert "voice" in with_sig.contributions
    eng.answer(with_sig.reading_index, "tense")                    # an answered voice note also teaches the signature
    assert len(eng.signature.tagged["tense"]) == 4
    eng.save(tmp_path / "u.json")
    back = SoulEngine.load(tmp_path / "u.json")
    assert len(back.signature.neutral) == 6 and len(back.signature.tagged["tense"]) == 4
    off = SoulEngine(Profile("v"), EngineConfig(signature=False))
    plain = off.observe(Reading("v", t + timedelta(hours=1), voice_features=list(x)))
    assert "voice" not in plain.contributions                     # without the signature the features are ignored


def test_signature_in_the_engine_beats_the_generic_voice_reading():
    from soulcal.anchors_sim import engine_check
    r = engine_check(seeds=1, people=12)
    today = r["Our engine without the signature: generic speech model + body, personal baseline, answers"]
    full = r["+ answered voice notes also teach the signature (default)"]
    assert full["accuracy"] > today["accuracy"] + 0.08
    assert full["spoken_correct"] > today["spoken_correct"]
    public = r["Public approach today: generic speech model + population body norms, nothing personal"]
    assert full["accuracy"] > public["accuracy"] + 0.2


def test_need_gate_and_prompts():
    """The understanding layer stays quiet for a person doing well and steps in with distress or swapped labels."""
    from soulcal.understanding import NeedGate, granularity_index, prompt
    g = NeedGate()
    for d in range(14):
        for _ in range(4):
            g.observe(d, "calm")
        g.end_of_day(d)
    assert g.decide(14) == "monitor"
    assert prompt("monitor", "calm") is None
    h = NeedGate()
    for d in range(14):
        for _ in range(4):
            h.observe(d, "tense")
        h.answer(d, "tense", "low", True)
        h.end_of_day(d)
    assert h.decide(14) == "bridge"
    assert abs(granularity_index([("tense", "low"), ("tense", "tense"), ("low", "low"), ("calm", "calm")]) - 2 / 3) < 1e-9
    p = prompt("support", "tense", lens="weather")
    assert p["kind"] == "vocabulary" and p["text"].endswith("?") and p["lens"] == "weather"


def test_understanding_check_on_open_data():
    from soulcal.understanding_sim import understanding_check
    r = understanding_check(seeds=1, people=60)
    res = r["rounds"]["Round 1 (effects as reported)"]
    off, on = res["No understanding layer"], res["Layer at hard moments, for everyone"]
    assert r["people"] > 400
    assert on["need"]["confusion_end"] < off["need"]["confusion_end"]
    assert on["need"]["prompts_per_week"] > on["well"]["prompts_per_week"]
    assert on["well"]["bridge_offered"] <= on["need"]["bridge_offered"]


def test_helping_a_person_who_does_not_know_what_they_feel():
    """Easy questions compose the state; answers that contradict confident readings weigh less."""
    from soulcal.understanding import AnswerReliability, body_first, compose
    assert compose("unpleasant", "a lot") == ["tense"]
    assert compose("unpleasant", "not sure") == ["tense", "low"]
    assert body_first([("heart rate", 12.0)]).startswith("Right now your heart rate is higher")
    r = AnswerReliability()
    assert r.weight("tense", "low", True) > 0.5
    for _ in range(10):
        r.record("tense", "low", True)
    assert r.weight("tense", "low", True) < 0.2 and r.weight("tense", "low", False) == 1.0
    from soulcal.understanding_sim import answers_check, load_profiles
    res = answers_check(seeds=1, profiles=load_profiles()[:80])["rounds"]["Round 1 (effects as reported)"]
    assert res["+ ask what it is like (pleasant? energy?)"]["hard"]["answers_right"] > res["Ask for the name (today)"]["hard"]["answers_right"]


def test_lenses_goals_and_weekly_overview():
    """Same reading in every lens, answers map back to one choice, sharing alone sets the questions."""
    from soulcal.presentation import (LENS_NAMES, Settings, canonical, configure, present, question, reappraisal,
                                      week_overview)
    for lens in LENS_NAMES:
        for step in ("valence", "energy", "direction"):
            q = question(step, lens)
            assert q["options"][-1] == "not sure" and canonical(step, lens, "not sure") is None
            assert canonical(step, lens, q["options"][0]) in ("pleasant", "a lot", "pushing")
        assert "heart rate" in present("tense", 0.7, lens, body=[("heart rate", 10.0)])
    for goal in ("understand", "steady", "track", "perform"):
        assert configure(Settings(goal=goal, sharing="light"))[0].max_questions_per_day == 0.5
        assert configure(Settings(goal=goal, sharing="readings"))[0].max_questions_per_day == 0
    _, perform = configure(Settings(goal="perform"))
    _, track = configure(Settings(goal="track"))
    assert reappraisal("tense", True, "the exam", "feeling", perform)
    assert reappraisal("low", False, "the exam", "feeling", perform) is None      # never from low energy
    assert reappraisal("tense", True, None, "feeling", perform) is None            # never without a challenge
    assert reappraisal("tense", True, "the exam", "feeling", track) is None        # only if the goal asks for it
    week = [{"day": "d1", "state": "tense", "situation": "exam", "direction": "pushing"},
            {"day": "d1", "state": "calm"}, {"day": "d2", "state": "low"}, {"day": "d2", "state": "energized"}]
    w = week_overview(week, perform, "science")
    assert w["scores"]["pleasant"] == 50 and w["scores"]["recovery"] == 1.0 and w["scores"]["push"] == 100
    assert w["held"] == [("d1", "tense", "exam", "pushing")] and "challenges" in w["first"]


def test_cards_and_stars_as_people_read_them():
    """Real tarot cards chosen by the reading; reversals only where the tradition fits; the sign beside the data."""
    from datetime import date, datetime
    from soulcal.traditions import CARDS, card_for, chart, data_element, mirror, week_spread
    assert card_for("tense", "worried")["card"] == "Nine of Swords"
    assert card_for("tense", "worried", "pushing")["card"] == "Seven of Wands"
    assert card_for("energized", "excited", "holding back")["reversed"] is True
    assert card_for("low", "sad", "holding back")["reversed"] is False      # no reversal where it would read as recovery
    assert all(c[0] in ("Wands", "Cups", "Swords", "Pentacles", "Major") for c in CARDS.values())
    sp = week_spread([{"state": "tense", "word": "worried"}, {"state": "calm", "word": "relaxed"},
                      {"state": "tense", "word": "worried"}])
    assert [c["position"] for c in sp] == ["Your week", "What weighed", "What helped you back"]
    ch = chart(date(1999, 11, 5), datetime(1999, 11, 5, 14, 0))
    assert ch["sun"] == "Scorpio" and ch["sun_element"] == "water" and "moon" in ch
    assert "moon" not in chart(date(1999, 11, 5))                         # no time of birth, no moon sign
    m = mirror(ch, data_element(0.3, 0.8, 0.5, 0.5))
    assert m["options"] == ["the sky", "my data", "both", "neither"] and "Your own feelings" in m["text"]


def test_lens_session_joins_engine_and_lens():
    """The lens session reads, explains, asks in the lens, and teaches the engine with per-lens trust."""
    from datetime import datetime, timedelta
    from soulcal.lens_session import LensSession
    from soulcal.presentation import Settings
    from soulcal.schema import Profile, Reading
    ses = LensSession(Profile("u1"), Settings(goal="understand", lens="cards", sharing="open"))
    t0 = datetime(2026, 11, 2, 9)
    views = []
    for i in range(30):
        r = Reading("u1", t0 + timedelta(hours=5 * i), voice={"calm": .3, "energized": .2, "tense": .3, "low": .2},
                    heart_rate=70 + (i % 5), motion=0.3)
        v = ses.read(r)
        views.append(v)
        if v.get("questions"):
            ses.answer(v, {"valence": "shadow", "energy": "moving"})
    assert any(v["text"] and "card" in v["text"].lower() for v in views)
    assert any(v.get("why", "").startswith("This rests on") for v in views)
    assert "cards" in ses.lens_trust()
    v = next(v for v in views if v["text"])
    ses.contest(v, "low")
    assert ses.answer(views[-1] | {"index": views[-1]["index"]}, {"valence": "not sure", "energy": "moving"}) is None


def test_calm_now_button():
    """Calm now starts at once, is never held out, learns what calms on demand apart from automatic pulses,
    and suggests people when pressed often."""
    from datetime import datetime, timedelta
    from soulcal.support import PULSE, SupportConfig, SupportPolicy
    pol = SupportPolicy(SupportConfig(hold_out=1.0, max_per_day=0), seed=1)
    t0 = datetime(2026, 11, 28, 18, 40)
    s1 = pol.calm_now(t0, heart_rate=100)
    assert s1.action == PULSE and not s1.held_out and s1.pattern == "breathing"
    pol.record_outcome(s1.support_id, 30, 31)
    s2 = pol.calm_now(t0, heart_rate=100, pattern="slow_heartbeat")
    assert s2.rate_per_minute == 80.0
    pol.record_outcome(s2.support_id, 30, 40, 100, 85)
    assert pol.arms["slow_heartbeat"].n == 0 and pol.on_demand["slow_heartbeat"].n == 1
    s3 = pol.calm_now(t0 + timedelta(minutes=5), heart_rate=100)
    assert s3.pattern == "slow_heartbeat" and "suggest talking to someone" in s3.reason
