"""One loop from what comes in to what goes out (docs/38).

The engine grew as parts: the reading (``engine``, ``lens_session``), the body (``body_states``), the touch
(``support``), light offers and paths (``care``, ``paths``, ``care_ladder``) and asking (``ingestion``). Each was
tested on its own and joined only inside the simulations. ``Companion`` is the one place where they meet, in the
order a day actually runs. It adds no new model; it decides who talks to whom.

**What comes in** (every input is optional except who and when):

=================  ==============================================================  ===========================
input              what it is                                                      goes to
=================  ==============================================================  ===========================
words              text probabilities over the four states (any text model)        reading
voice              speech probabilities and, optionally, prosody features          reading, signature
face               facial-expression probabilities (weakest evidence)              reading
body               heart rate, HRV, skin temperature, motion; asleep or not        reading, body axes, touch
answers            a state, a tapped figure or "not me"                            reading, body map
calm now           the person presses it                                           touch, care suggestions
paths              what the person chose to work on; optional reflections          paths, small steps
risk               a sign of risk from the words model or the person               people first, nothing else
=================  ==============================================================  ===========================

**What goes out**, as :class:`Moment` (at each reading) and :class:`Evening` (once a day):

* a reading said in the person's lens, or an honest question, or silence;
* what the body is doing, in plain words, and "looks like when you picked X" only once it has earned it;
* a touch on the wrist, an offer, an invitation to a voice note, or nothing, always with the reason;
* light offers that fit the moment (name it, breathe, get up if awake at night);
* in the evening: the one card that settles most of today's open questions, paths the readings point to (offered,
  never assigned), and gentle words about professional help when they apply.

Signs of risk stop everything else: no pulse, no path, no question; a person and a service.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from datetime import datetime

from . import body_states as B, care, care_ladder as L, ingestion as I, paths
from .lens_session import LensSession
from .presentation import Settings
from .schema import PHYSIO, Decision, Profile, Reading, clean_reading
from .support import NONE, Support, SupportConfig, SupportPolicy

RISK_MESSAGE = "You don't have to carry this alone. Here is someone you can talk to now."
SUGGEST_DAYS = 14


@dataclass
class Moment:
    index: int                          # the engine's reading index, for answers and "not me"
    action: str                         # speak | ask | quiet | people
    text: str | None                    # what the person reads, in their lens
    why: str | None = None              # what it rests on
    body: str | None = None             # the body in plain words, when the bracelet is worn
    mirror: str | None = None           # "looks like the moments you picked X", once earned
    touch: Support | None = None        # the wrist: pulse, offer, invite or none, with its reason
    offers: list[str] = field(default_factory=list)
    fixed: list[str] = field(default_factory=list)    # what was wrong with the input and how it was handled
    proba: dict[str, float] = field(default_factory=dict)


@dataclass
class Evening:
    card: list[str]                     # the lines of the one evening card ("did it happen?" for unseen steps)
    asks: list[str]                     # what the chooser picked within the day's seconds
    suggestions: list[str]              # paths the readings point to, as titles, to offer
    signpost: list[str]
    route_to_people: bool = False


class Companion:
    """Everything the app does for one person, in the order a day runs."""

    def __init__(self, profile: Profile, settings: Settings | None = None, support: SupportConfig | None = None,
                 seed: int = 0):
        self.session = LensSession(profile, settings or Settings())
        self.engine = self.session.engine
        self.touch = SupportPolicy(support, seed=seed)
        self.body_map = B.StateMap()
        self.load = B.BodyLoad()
        self.views: dict[int, dict] = {}
        self.body_at: dict[int, tuple[float, float, float]] = {}
        self.hinted: set[int] = set()
        self.spoken: list[tuple[str, str]] = []           # (day, state) of readings the app said
        self.calm_now_days: dict[str, int] = {}
        self.night_awake: dict[str, float] = {}
        self.plan: paths.OpenPlan | None = None
        self.ladder: L.Ladder | None = None
        self._t0: datetime | None = None
        self.risk = False

    # ------------------------------------------------------------------------------------------- the body
    def _norms(self) -> B.Norms:
        """The body's norms are the engine's own personal baseline: one notion of 'usual' for the whole app."""
        mean, sd = {}, {}
        for k in PHYSIO:
            e = self.engine.baseline.physio[k]
            if e.n >= 2:
                mean[k], sd[k] = e.mean, math.sqrt(max(e.var, 1e-6))
        return B.Norms(mean, sd)

    def _body(self, r: Reading, asleep: bool) -> tuple[float, float, float] | None:
        if r.heart_rate is None and r.hrv_rmssd is None:
            return None
        norms = self._norms()
        if not ({"heart_rate", "hrv_rmssd"} & set(norms.mean)):
            return None                                   # no normal yet: nothing honest to say about the body
        self._t0 = self._t0 or r.timestamp
        w = B.Window((r.timestamp - self._t0).total_seconds() / 60, r.heart_rate, r.hrv_rmssd, None, r.skin_temp,
                     r.motion, asleep)
        act, rec = B.axes(w, norms)
        return act, rec, self.load.update(w, act, rec)

    # ------------------------------------------------------------------------------------------- a reading
    def observe(self, r: Reading, *, asleep: bool = False, awake_minutes: int = 0, risk: bool = False,
                resting_hr: float | None = None, word: str | None = None) -> Moment:
        r, fixed = clean_reading(r)
        if risk or self.risk:
            self.risk = True
            return Moment(-1, "people", RISK_MESSAGE, touch=Support(NONE, reason="risk: people first"), fixed=fixed)
        if not (r.face or r.voice or r.text or r.physio() or r.self_report):
            return Moment(-1, "quiet", None, touch=Support(NONE, reason="nothing to read"), fixed=fixed)
        x = self._body(r, asleep)
        view = self.session.read(r, word=word)
        idx = view["index"]
        self.views[idx] = view
        if x is not None:
            self.body_at[idx] = x
        day = r.timestamp.date().isoformat()
        state = view.get("state")
        if view["action"] == "speak" and state:
            self.spoken.append((day, state))
        if asleep:
            self.night_awake.setdefault(day, 0.0)
        elif awake_minutes:
            self.night_awake[day] = max(self.night_awake.get(day, 0.0), float(awake_minutes))
        decision = Decision(view["action"], state if view["action"] == "speak" else None, view.get("options", []),
                            view["proba"], reading_index=idx)
        touch = self.touch.decide(decision, r, resting_hr)
        night = r.timestamp.hour >= 23 or r.timestamp.hour < 6
        low_days = len({d for d, s in self.spoken[-30:] if s == "low"})
        offers = []                                       # a quiet moment offers nothing: silence means silence
        if not asleep and (view["action"] != "quiet" or awake_minutes):
            offers = care.layer1_offers(state if view["action"] == "speak" else None, night=night,
                                        awake_minutes=awake_minutes, low_days=low_days)
        mirror = None
        if x is not None and view["action"] != "speak":
            mirror = self.body_map.mirror(x)
            if mirror:
                self.hinted.add(idx)
        return Moment(idx, view["action"], view.get("text"), view.get("why"),
                      B.what_the_body_says(*x) if x is not None and not asleep else None,
                      f"Your body now looks like the moments you picked {mirror}." if mirror else None,
                      touch, offers, fixed, view.get("proba", {}))

    # ------------------------------------------------------------------------------------------- answers
    def answer(self, index: int, state: str) -> None:
        """The person names the state: the reading and the body map learn (the map not from its own hint)."""
        if state not in B.STATES:
            raise ValueError(f"unknown state {state!r}")
        self.engine.answer(index, state)
        if index in self.body_at:
            self.body_map.learn(self.body_at[index], state, after_hint=index in self.hinted)

    def figure(self, index: int, figure: str) -> str | None:
        """A tapped figure: its state, if it has one, is an answer."""
        state, _, _ = B.picture_answer(figure)
        if state:
            self.answer(index, state)
        return state

    def not_me(self, index: int, state: str) -> None:
        view = self.views.get(index)
        if view is None:
            raise KeyError(f"no reading {index} to contest")
        self.session.contest(view, state)
        if index in self.body_at:
            self.body_map.learn(self.body_at[index], state)

    def calm_now(self, when: datetime, heart_rate: float | None = None) -> Support:
        day = when.date().isoformat()
        self.calm_now_days[day] = self.calm_now_days.get(day, 0) + 1
        return self.touch.calm_now(when, heart_rate)

    # ------------------------------------------------------------------------------------------- paths
    def choose_paths(self, chosen: list[str], reflections: dict[str, float] | None = None,
                     pinned: str | None = None) -> paths.OpenPlan:
        """What the person chose to work on; reflections are optional and never gate (docs/37)."""
        self.plan = paths.open_plan(chosen, reflections, pinned, risk=self.risk)
        if not self.plan.route_to_people:
            sev = {c: 0.0 for c in care.CONCERNS}
            sev.update(paths.severity_of(chosen, reflections))
            self.ladder = L.Ladder(sev)
        return self.plan

    def accept_step(self, track: str, rung: int, week: int) -> None:
        if self.ladder is None:
            raise ValueError("choose a path before accepting a step")
        self.ladder.accept(track, rung, week)

    def clear_risk(self) -> None:
        """Only after a person (the person themselves, or someone they reached) says it is safe to go on."""
        self.risk = False

    # ------------------------------------------------------------------------------------------- the evening
    def end_of_day(self, day: str, seconds: float = I.DAILY_SECONDS) -> Evening:
        if self.risk:
            return Evening([], [], [], [RISK_MESSAGE], route_to_people=True)
        doubts = I.ladder_doubts(self.ladder) if self.ladder else {}
        card = I.evening_card(doubts) if doubts else None
        chosen = I.choose([card], doubts, seconds) if card else []
        lines = L.questions_this_week(self.ladder) if (self.ladder and chosen) else []
        days = sorted({d for d, _ in self.spoken} | set(self.night_awake) | set(self.calm_now_days))[-SUGGEST_DAYS:]
        states = [s for d, s in self.spoken if d in days]
        mine = self.plan.paths if self.plan else []
        sugg = care.suggest_from_readings(states, [self.night_awake.get(d, 0.0) for d in days],
                                          [self.calm_now_days.get(d, 0) for d in days], flags=mine)
        sign = list(self.plan.signpost) if self.plan else []
        return Evening(lines, [a.name for a in chosen], [paths.TOPICS[c]["title"] for c in sugg], sign)
