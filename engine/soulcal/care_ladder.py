"""Small steps first: how Layer 2 grows with the person, week by week (docs/34).

A person who flags three problems should not receive three programmes. Like training for a marathon, the app
starts with one small step that already helps, and adds the next one only when the first is becoming a habit and
the person says yes. The same engine serves one problem or many; what changes is the first step and the pace.

**Tracks and rungs.** Each track is one way of helping, in three rungs of growing effort:

| Track | Rung 1 (tiny) | Rung 2 (build) | Rung 3 (the full programme) |
| --- | --- | --- | --- |
| sleep | same wake-up time every day | + wind-down and "awake? get up" | sleep window (CBT-I), with a clinical check |
| move | a 10-minute walk | 20 minutes, five days | 30 minutes, three times a week, a bit faster |
| calm | 2 minutes of slow breathing with the bracelet | 5 minutes, twice a day | daily breathing biofeedback practice |
| activate | one small thing that used to feel good | plan three things for the week | full activity schedule (behavioural activation) |
| worry | Drafts: tonight's worry in a note for tomorrow | 15 minutes of worry time at a set hour | question the worry (cognitive restructuring) |
| connect | one message to someone | one short meeting or call | an exposure ladder for social fears |
| body | name the wave: "it peaks and passes" | stay two minutes longer when it comes | interoceptive exposure, with a clinical check |
| food | three meals at regular times | one swap a day toward fruit, vegetables, fish | a dietitian-guided plan (partner) |

Rung 1 is small but real: graded task assignment starts with simple activities and moves to harder ones
(behavioural activation); walking already reduces depression (Noetel et al. 2024, BMJ: g = 0.62 for walking or
jogging); a regular wake-up time anchors the circadian rhythm that irregular sleep disturbs.

**The first step** is the rung with the most help per unit of effort *for this person*: the sum, over their
flagged problems and their severity, of what the rung does to the processes each problem rests on, divided by
the square root of its effort (dividing by effort itself picked steps too small to matter, in simulation). With several problems a keystone wins by itself: a regular wake-up time or a walk touches sleep, low
mood and worry at once. With one problem the problem's own track usually wins. The person picks from the top two.

**The pace.** A new step (a new track, or the next rung of one) is *offered*, never imposed, when the current steps
are done on at least 3 days in 7 for two weeks running (4 days held people back too long, in simulation). Every step starts at a third of its effort and grows to the full step over three weeks (a programme
starts with its first session, not with all of them). Weekly effort may grow by at most 30% over the average of
the last four weeks (or by 20 minutes while it is still tiny) (the acute:chronic load ratio of sports science, where spikes above about 1.5 raise injury
risk: Gabbett 2016). At most three active steps. A step that has become a habit (about seven weeks of regular practice) leaves the active list: the app stops
prompting it, it frees a place and its effort, and the next rung of that track can be offered later. A step done for long enough becomes a habit (automaticity
plateaus after about 66 days on average: Lally et al. 2010) and stops counting as effort. If a step falls below
2 days in 7 for two weeks, the last step added is paused, without blame. Each step is phrased as an if-then plan
("if I wake up, then I open the curtains"), which doubles follow-through (implementation intentions, d = 0.65:
Gollwitzer & Sheeran 2006). **Enough.** The ladder is not a routine to complete: a step is offered only if it gives at least 40% of the help
per effort of the person's first step. When nothing left passes, the app stops offering and goes back to Layer 1,
keeping the habits. Gates: rungs with a clinical check (sleep window, interoceptive exposure) are only
offered when the clinical partner's rules allow; risk always goes to people.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from . import care

RUNG_SHARE = (0.25, 0.35, 0.40)      # share of a track's full effect delivered by each rung (assumption)
RUNG_WEEKS = (2, 3, 6)               # weeks of regular practice for a rung to give its full effect
ADD_WHEN_DAYS = 3                    # days in 7 ...
ADD_WHEN_WEEKS = 2                   # ... for this many weeks before the next step is offered
PAUSE_WHEN_DAYS = 2                  # below this for two weeks: pause the last step
MAX_RATIO = 1.3                      # weekly effort at most 30% over the four-week average
MAX_ACTIVE = 3
HABIT_DAYS = 22.0
SMALL_STEP = 20                      # at small loads the ceiling is an absolute 20 minutes more
EFFORT_POWER = 0.5                   # help / sqrt(effort): plain help/effort favours steps too small to matter
GRADUATE = 0.9                       # automaticity at which a step becomes a kept habit (about 7 weeks of 5 days)
ESCALATE_TO_TOP = False              # at the review, one rung up on the main problem (a jump costs people)
RAMP_WEEKS = 3                       # every step starts at a third of its effort and grows over three weeks
VALUE_FLOOR = 0.4                    # a step must give at least 40% of the first step's help per effort
MIN_EFFORT = 10                      # any step costs at least the attention it takes                    # automaticity = 1 - exp(-days done / 22): ~95% after 66 days

TRACKS = {
    "sleep": {"targets": {"sleep_disruption": 1.0, "hyperarousal": 0.3, "repetitive_thinking": 0.2},
              "rungs": [("Same wake-up time, every day (within 30 minutes)", 5),
                        ("+ a 30-minute wind-down, and get up if awake for a while", 20),
                        ("Sleep window: time in bed matched to sleep (CBT-I), with a clinical check", 45)],
              "gate": 2, "index": "sleep", "full_effect": care.PROGRAMMES["sleep"]["effect"],
              "source": "Henry et al. (Sleepio); irregular sleep timing and depressive symptoms (2024)"},
    "move": {"targets": {"low_reward": 0.8, "hyperarousal": 0.4, "sleep_disruption": 0.3},
             "rungs": [("A 10-minute walk, any time of day", 25), ("A 20-minute walk, five days a week", 45),
                       ("30 minutes, three times a week, a little faster", 55)],
             "gate": None, "index": "low_mood", "full_effect": 0.45,
             "source": "Noetel et al. 2024, BMJ: walking or jogging g = 0.62 vs active controls (0.45 used, app-led)"},
    "calm": {"targets": {"hyperarousal": 1.0, "repetitive_thinking": 0.2},
             "rungs": [("2 minutes of slow breathing with the bracelet, once a day", 14),
                       ("5 minutes, twice a day", 35), ("Daily breathing biofeedback practice, 10 minutes", 70)],
             "gate": None, "index": "stress", "full_effect": care.PROGRAMMES["stress"]["effect"],
             "source": "Goessl, Curtiss & Hofmann 2017 (HRV biofeedback)"},
    "activate": {"targets": {"low_reward": 1.0, "avoidance": 0.3},
                 "rungs": [("One small thing that used to feel good", 10), ("Plan three things for the week, rate them", 25),
                           ("Full activity schedule (behavioural activation)", 45)],
                 "gate": None, "index": "low_mood", "full_effect": care.PROGRAMMES["activation"]["effect"],
                 "source": "Behavioural activation, graded task assignment; Linardon et al. 2024"},
    "worry": {"targets": {"repetitive_thinking": 1.0, "sleep_disruption": 0.2, "hyperarousal": 0.2},
              "rungs": [("Drafts: put tonight's worry in a note for tomorrow", 10),
                        ("15 minutes of worry time at a set hour", 25), ("Question the worry (cognitive restructuring)", 50)],
              "gate": None, "index": "worry", "full_effect": care.PROGRAMMES["worry"]["effect"],
              "source": "Pauley et al. 2021 (digital, generalised anxiety)"},
    "connect": {"targets": {"avoidance": 1.0, "low_reward": 0.3, "hyperarousal": 0.2},
                "rungs": [("One message to someone", 7), ("One short meeting or call", 25),
                          ("An exposure ladder for social fears", 60)],
                "gate": None, "index": "social_anxiety", "full_effect": care.PROGRAMMES["social"]["effect"],
                "source": "Pauley et al. 2021 (digital, social anxiety)"},
    "body": {"targets": {"hyperarousal": 0.8, "avoidance": 0.8},
             "rungs": [("Name the wave: it peaks and passes", 7), ("Stay two minutes longer when it comes", 25),
                       ("Interoceptive exposure, with a clinical check", 50)],
             "gate": 2, "index": "panic", "full_effect": care.PROGRAMMES["panic"]["effect"], "only_for": ["panic"],
             "source": "Pauley et al. 2021 (digital, panic disorder)"},
    "food": {"targets": {"low_reward": 0.3, "sleep_disruption": 0.2, "hyperarousal": 0.1},
             "rungs": [("Three meals at regular times", 10), ("One swap a day toward fruit, vegetables, fish", 25),
                       ("A dietitian-guided plan (partner)", 40)],
             "gate": None, "index": "low_mood", "full_effect": 0.20,
             "source": "SMILES trial (Jacka et al. 2017; small, dietitian-led); 0.20 used, the weakest evidence here"},
}


def concern_gain(deltas: dict[str, float], concern: str) -> float:
    """How much a set of process improvements helps one concern: weighted by what the concern rests on."""
    w = care.CONCERNS[concern]["processes"]
    return sum(w[p] * deltas.get(p, 0.0) for p in w) / sum(w.values())


def _calibrate() -> dict[str, float]:
    """Scale each track so that all three rungs, done in full, reach its published effect on its index concern."""
    out = {}
    for k, t in TRACKS.items():
        raw = concern_gain(t["targets"], t["index"])
        out[k] = t["full_effect"] / raw
    return out


SCALE = _calibrate()


def rung_deltas(track: str, rung: int) -> dict[str, float]:
    """Process improvements of one rung done in full (in SD units of the process)."""
    t = TRACKS[track]
    return {p: w * SCALE[track] * RUNG_SHARE[rung] for p, w in t["targets"].items()}


def rung_value(track: str, rung: int, severity: dict[str, float]) -> float:
    """Help per unit of effort for this person: severity-weighted gain over their problems, divided by effort."""
    d = rung_deltas(track, rung)
    only = TRACKS[track].get("only_for")
    if only and not any(severity.get(c, 0) > 0 for c in only):
        return 0.0
    help_ = sum(s * concern_gain(d, c) for c, s in severity.items() if s > 0)
    return help_ / max(TRACKS[track]["rungs"][rung][1], MIN_EFFORT) ** EFFORT_POWER


@dataclass
class Step:
    track: str
    rung: int
    since_week: int
    days: list[int] = field(default_factory=list)     # days done in each week since it started

    @property
    def text(self) -> str:
        return TRACKS[self.track]["rungs"][self.rung][0]

    @property
    def effort(self) -> int:
        return TRACKS[self.track]["rungs"][self.rung][1]

    def automaticity(self) -> float:
        import math
        return 1 - math.exp(-sum(self.days) / HABIT_DAYS)

    def load(self) -> float:
        """Effort that still costs something: a step starts at a third of its effort and grows over three weeks;
        a habit costs little."""
        ramp = min(1.0, (len(self.days) + 1) / RAMP_WEEKS)
        return self.effort * ramp * (1 - 0.6 * self.automaticity())


@dataclass
class Ladder:
    severity: dict[str, float]          # concern -> severity (0 = not flagged); from the checks
    allow_gate: bool = False            # the clinical partner's rules allow gated rungs for this person
    steps: list[Step] = field(default_factory=list)
    paused: list[Step] = field(default_factory=list)
    habits: list[Step] = field(default_factory=list)     # steps that became habits: kept, no longer counted
    load_history: list[float] = field(default_factory=list)
    first_value: float | None = None    # help per effort of the first step: the yardstick for "enough"
    deepen_first: bool = False          # climb the main problem's own track to its full programme before widening

    def main_track(self) -> str | None:
        worst = max(self.severity, key=self.severity.get)
        k = [k for k, v in TRACKS.items() if v["index"] == worst]
        return k[0] if k else None

    def candidates(self) -> list[tuple[float, str, int]]:
        out = self._candidates()
        if self.first_value is None and out:
            self.first_value = out[0][0]
        if self.first_value:                                 # enough: steps that would add little are not offered
            out = [c for c in out if c[0] >= VALUE_FLOOR * self.first_value]
        if self.deepen_first:
            m = self.main_track()
            mine = [c for c in out if c[1] == m]
            if mine:
                return mine
        return out

    def _candidates(self) -> list[tuple[float, str, int]]:
        """Next rung of every track, ranked by help per effort (tracks that reach nobody's problem drop out)."""
        level = {}
        for s in self.steps + self.habits:
            level[s.track] = max(level.get(s.track, -1), s.rung)
        for s in self.paused:                                # a paused step comes back at the same rung
            level[s.track] = max(level.get(s.track, -1), s.rung - 1)
        active = {s.track for s in self.steps}
        out = []
        for k, t in TRACKS.items():
            r = level.get(k, -1) + 1
            if r > 2 or (k in active and r == 0):
                continue
            if t["gate"] is not None and r >= t["gate"] and not self.allow_gate:
                continue
            v = rung_value(k, r, self.severity)
            if v > 0:
                out.append((v, k, r))
        return sorted(out, reverse=True)

    def first_choices(self, n: int = 2) -> list[str]:
        return [f"{TRACKS[k]['rungs'][r][0]} ({k})" for _, k, r in self.candidates()[:n]]

    def current_load(self) -> float:
        return sum(s.load() for s in self.steps)

    def chronic(self) -> float:
        h = self.load_history[-4:]
        return max(sum(h) / len(h), 10.0) if h else 10.0

    def ceiling(self) -> float:
        """Most weekly effort the next week may ask: 30% over the four-week average, or 20 minutes more while the
        load is still tiny (a ratio means little at five minutes a week)."""
        c = self.chronic()
        return max(MAX_RATIO * c, c + SMALL_STEP)

    def ready(self) -> bool:
        """The current steps are on their way to habits: offer one more."""
        if not self.steps:
            return True
        return all(len(s.days) >= ADD_WHEN_WEEKS and min(s.days[-ADD_WHEN_WEEKS:]) >= ADD_WHEN_DAYS for s in self.steps)

    def offer(self, week: int) -> tuple[str, int] | None:
        """The step to offer now, if any: ready, under the load ceiling, at most three active."""
        if not self.ready():
            return None
        for v, k, r in self.candidates():
            new_load = self.current_load() + TRACKS[k]["rungs"][r][1] / RAMP_WEEKS
            replaces = [s for s in self.steps if s.track == k]
            if replaces:
                new_load -= sum(s.load() for s in replaces)
            if len(self.steps) - len(replaces) + 1 > MAX_ACTIVE:
                continue
            if self.load_history and new_load > self.ceiling():
                continue
            return k, r
        return None

    def escalate(self, concern: str) -> tuple[str, int] | None:
        """Not on track at the review: offer the main problem's full programme (its track's top allowed rung)."""
        k = [k for k, v in TRACKS.items() if v["index"] == concern]
        if not k:
            return None
        k = k[0]
        top = 2 if TRACKS[k]["gate"] is None or self.allow_gate else TRACKS[k]["gate"] - 1
        have = max([s.rung for s in self.steps + self.habits if s.track == k], default=-1)
        if have >= top:
            return None
        return (k, top if ESCALATE_TO_TOP else have + 1)

    def make_room(self, track: str, rung: int) -> None:
        """Pause the most recent other steps until the full programme fits under the ceiling (they come back later)."""
        need = TRACKS[track]["rungs"][rung][1]
        others = sorted([s for s in self.steps if s.track != track], key=lambda s: s.since_week, reverse=True)
        for s in others:
            load = sum(x.load() for x in self.steps if x.track != track)
            if load + need <= self.ceiling() and len(self.steps) < MAX_ACTIVE:
                break
            self.steps.remove(s)
            self.paused.append(s)

    def accept(self, track: str, rung: int, week: int) -> None:
        """The next rung of a track replaces the one before (it includes it); a new track is added."""
        self.steps = [s for s in self.steps if s.track != track]
        self.habits = [s for s in self.habits if s.track != track]
        self.paused = [s for s in self.paused if s.track != track]
        self.steps.append(Step(track, rung, week))

    def record_week(self, days_done: dict[str, int]) -> None:
        for s in self.steps:
            s.days.append(days_done.get(s.track, 0))
        self.load_history.append(self.current_load())
        for s in list(self.steps):                           # a step that became a habit frees a place
            if s.automaticity() >= GRADUATE:
                self.steps.remove(s)
                self.habits.append(s)
        low = [s for s in self.steps if len(s.days) >= 2 and max(s.days[-2:]) < PAUSE_WHEN_DAYS]
        if low:
            last = max(self.steps, key=lambda s: s.since_week)
            self.steps.remove(last)
            self.paused.append(last)


# What the bracelet already sees (round 15 of the knowledge graph): the ladder sat apart from the engine's own signals.
# Some steps can be confirmed without asking, so the weekly "did it happen?" shrinks to the steps nothing can see.
SEEN_BY_BRACELET = {
    ("sleep", 0): "wake time within 30 minutes of the chosen time",
    ("move", 0): "a walk of 10 minutes or more", ("move", 1): "a walk of 20 minutes or more",
    ("move", 2): "30 minutes of brisker movement",
    ("calm", 0): "a breathing session with the bracelet", ("calm", 1): "two breathing sessions",
    ("calm", 2): "a breathing biofeedback session",
}


def days_seen(step: Step, week: dict) -> int | None:
    """Days in the week the bracelet confirms a step, or None when only the person can say.

    `week` holds per-day signals the app already has: `wake_minutes` (minutes after the chosen wake time, sleep
    tracking), `walk_minutes` and `brisk_minutes` (activity), `breathing_sessions` (Calm now and practice sessions).
    """
    k = (step.track, step.rung)
    if k not in SEEN_BY_BRACELET:
        return None
    if step.track == "sleep":
        return sum(abs(m) <= 30 for m in week.get("wake_minutes", []))
    if step.track == "move":
        if step.rung == 2:
            return sum(m >= 30 for m in week.get("brisk_minutes", []))
        need = 10 if step.rung == 0 else 20
        return sum(m >= need for m in week.get("walk_minutes", []))
    need = 2 if step.rung == 1 else 1
    return sum(n >= need for n in week.get("breathing_sessions", []))


def questions_this_week(ladder: Ladder) -> list[str]:
    """The only questions the ladder asks this week: one per active step the bracelet cannot see."""
    return [f"Did it happen this week: {s.text}?" for s in ladder.steps if (s.track, s.rung) not in SEEN_BY_BRACELET]
