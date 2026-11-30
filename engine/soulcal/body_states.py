"""What the body can say, and what only the person can (docs/35).

The question: can the bracelet's readings tell how much cortisol or oxytocin is in the body, and so tell directly
whether a moment is stressful or happy, even for people who find it hard to say how they feel?

What the research allows (docs/35, section 1):

* **Cortisol** cannot be read from heart rate, HRV, skin conductance or temperature. Those signals follow the fast
  sympathetic response (seconds to minutes). Cortisol is the slow axis (HPA): it peaks 20 to 30 minutes after a
  stressor, mainly when the stressor is uncontrollable or socially evaluative (Dickerson & Kemeny 2004), and it
  follows a strong daily rhythm. What a wrist can estimate is a *body load*: sustained arousal with poor recovery,
  over tens of minutes and over the night. Saliva samples can anchor that load to cortisol for each person in a
  research sub-study. Sweat cortisol sensors exist but agree only moderately with saliva so far.
* **Oxytocin** cannot be estimated at all. Even measured in blood or saliva, single values are not reliable markers of
  the oxytocin system (Martins et al. 2020), and the assays disagree with each other. Giving oxytocin changes HRV,
  but HRV does not tell oxytocin back. The app never shows an oxytocin value.
* **Emotions have no body fingerprint.** Across 202 studies the autonomic patterns of emotion categories vary a lot
  within each category and overlap across them (Siegel et al. 2018); positive emotions give weak and variable changes
  (Behnke et al. 2022). The body tells *how activated* and *how recovered* someone is. Whether it is pleasant or
  unpleasant (excited or tense, calm or flat) mostly comes from the person and the context.
* **Personal maps work better than one map for everyone.** Stress models fitted to each person beat population
  models in daily life, and accuracy in daily life is far below the lab.

So this module estimates three things from the readings, each against the person's own norms: **activation** (fast),
**recovery** (vagal: HRV up, heart rate down) and **body load** (slow: sustained activation without recovery,
including the night). A state map then turns them into the four states the engine already uses (calm, energized,
tense, low), starting from what most people's bodies do and learning each person's own map from their answers.

**Answers can be pictures.** Instead of words, the person taps the figure that looks like them now. Eight figures
plus a neutral one, two per state, follow the structure of validated pictorial scales: Pick-A-Mood (Desmet et al.
2016: excited and cheerful, irritated and tense, relaxed and calm, bored and sad) and the Self-Assessment Manikin
(Bradley & Lang 1994: its pleasure and arousal ratings correlated about 0.96 with a verbal scale). The figures are
drawn for the app (they are not the copyrighted Pick-A-Mood cartoons) and can be shown in any lens: a plain figure,
a card, a zodiac figure; the coordinates behind them stay the same, so the answers mean the same thing.

**For people who cannot name it.** Once the person's own map has enough answers, the app can say: "your body now looks
like the moments you picked *tense*." It is a mirror, offered as a question, never a verdict. Answers given after
such a hint are not used to teach the map (they would teach it its own guesses).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

from .schema import STATES

NOT_ESTIMATED = {
    "oxytocin": "single blood or saliva values are not reliable markers of the oxytocin system (Martins et al. 2020), "
                "assays disagree (Gan et al. 2023), and no wrist signal is known to track it",
    "cortisol (as a value)": "the wrist sees the fast sympathetic response; cortisol is the slow HPA axis, with a "
                             "20-30 minute lag and a strong daily rhythm. Only a body load is estimated; a value "
                             "needs saliva anchors (research use)",
}

LOAD_MINUTES = 40.0            # time constant of the slow load: cortisol peaks 20-30 minutes after a stressor
NIGHT_WEIGHT = 0.5             # share of the load that comes from the last night (heart rate up, HRV down at night)
MOTION_GATE = 1.0              # above this (z of motion) activation is put down to movement, not to the mind
SHRINK = 8.0                   # answers per state at which the personal map weighs as much as the population one
MIRROR_MIN = 5                 # personal answers per state before the app may say "looks like when you picked X"
MIRROR_CONFIDENCE = 0.6        # ... and only when the map is this sure

# Pictures: figure -> (state, pleasure -1..1, activation -1..1). Two per state, as in pictorial mood scales.
PICTURES = {
    "excited": ("energized", 0.8, 0.9), "cheerful": ("energized", 0.9, 0.5),
    "irritated": ("tense", -0.7, 0.8), "tense": ("tense", -0.6, 0.6),
    "relaxed": ("calm", 0.7, -0.5), "calm": ("calm", 0.5, -0.6),
    "bored": ("low", -0.4, -0.6), "sad": ("low", -0.8, -0.5),
    "neutral": (None, 0.0, 0.0),
}

# What most bodies do in each state (z against the person's own norms): activation, recovery, load.
# Activation separates the energized and tense states from the calm and low ones; recovery and load separate
# tense from energized only in part (Siegel et al. 2018; Behnke et al. 2022) — the point of the personal map.
POPULATION = {
    "calm": (-0.6, 0.6, -0.3),
    "energized": (0.8, 0.1, 0.0),
    "tense": (0.9, -0.5, 0.6),
    "low": (-0.4, -0.3, 0.3),
}
POPULATION_SD = 0.9


@dataclass
class Window:
    """A few minutes of readings. Any field may be missing."""
    minute: float                       # minutes since the start of the record
    heart_rate: float | None = None
    hrv_rmssd: float | None = None
    eda: float | None = None            # skin conductance level, if the device has it
    skin_temp: float | None = None
    motion: float | None = None
    asleep: bool = False


@dataclass
class Norms:
    """The person's own normal values (mean and spread), learned from calm, still moments; the engine's baseline."""
    mean: dict[str, float]
    sd: dict[str, float]

    def z(self, name: str, value: float | None) -> float | None:
        if value is None or name not in self.mean:
            return None
        return (value - self.mean[name]) / max(self.sd.get(name, 1.0), 1e-6)


def axes(w: Window, n: Norms) -> tuple[float, float]:
    """Activation and recovery of one window, against the person's norms, with movement taken out."""
    hr, hrv, eda = n.z("heart_rate", w.heart_rate), n.z("hrv_rmssd", w.hrv_rmssd), n.z("eda", w.eda)
    parts = [v for v in (hr, None if hrv is None else -hrv, eda) if v is not None]
    act = float(np.mean(parts)) if parts else 0.0
    mot = n.z("motion", w.motion)
    if mot is not None and mot > MOTION_GATE:            # a walk is not stress
        act -= min(act, 0.8 * (mot - MOTION_GATE)) if act > 0 else 0.0
    rec_parts = [v for v in (hrv, None if hr is None else -hr) if v is not None]
    rec = float(np.mean(rec_parts)) if rec_parts else 0.0
    return act, rec


@dataclass
class BodyLoad:
    """Slow load: activation without recovery, integrated over tens of minutes, plus the last night."""
    tau: float = LOAD_MINUTES
    value: float = 0.0
    night: float = 0.0
    last_minute: float | None = None
    _night_sum: float = 0.0
    _night_n: int = 0

    def update(self, w: Window, act: float, rec: float) -> float:
        dt = 5.0 if self.last_minute is None else max(w.minute - self.last_minute, 0.0)
        self.last_minute = w.minute
        if w.asleep:                                     # the night: heart rate up and HRV down mean poor recovery
            self._night_sum += act - rec
            self._night_n += 1
            self.night = self._night_sum / self._night_n
            return self.current()
        if self._night_n:                                # first waking window: the night is closed
            self._night_sum, self._night_n = 0.0, 0
        a = math.exp(-dt / self.tau)
        self.value = a * self.value + (1 - a) * max(act - 0.5 * rec, -1.0)
        return self.current()

    def current(self) -> float:
        return (1 - NIGHT_WEIGHT) * self.value + NIGHT_WEIGHT * self.night


@dataclass
class CortisolAnchor:
    """Research use only: saliva samples anchor the body load to cortisol for one person.

    Model: log cortisol = daily rhythm + slope * load + personal offset. The rhythm and the population slope come from
    the sub-study; each person's offset and slope are shrunk toward the population until they have enough samples.
    """
    pop_slope: float = 0.35
    prior_n: float = 6.0
    samples: list[tuple[float, float, float]] = field(default_factory=list)   # (hours since waking, load, log cort)

    @staticmethod
    def rhythm(hours_awake: float) -> float:
        """Typical daily shape of log cortisol: high soon after waking, falling over the day."""
        return 0.6 * math.exp(-max(hours_awake - 0.6, 0.0) / 5.0) - 0.2

    def add(self, hours_awake: float, load: float, log_cortisol: float) -> None:
        self.samples.append((hours_awake, load, log_cortisol))

    def fit(self) -> tuple[float, float]:
        if not self.samples:
            return 0.0, self.pop_slope
        h, x, y = (np.array(v) for v in zip(*self.samples))
        r = y - np.array([self.rhythm(t) for t in h])
        n = len(r)
        w = n / (n + self.prior_n)
        if n >= 3 and np.var(x) > 1e-6:
            slope = float(np.cov(x, r, bias=True)[0, 1] / np.var(x))
        else:
            slope = self.pop_slope
        slope = w * slope + (1 - w) * self.pop_slope
        offset = w * float(np.mean(r - slope * x))
        return offset, slope

    def estimate(self, hours_awake: float, load: float) -> float:
        off, slope = self.fit()
        return self.rhythm(hours_awake) + off + slope * load


@dataclass
class StateMap:
    """From (activation, recovery, load) to the four states: the population map, moved toward the person's own."""
    shrink: float = SHRINK
    sums: dict[str, np.ndarray] = field(default_factory=lambda: {s: np.zeros(3) for s in STATES})
    counts: dict[str, int] = field(default_factory=lambda: {s: 0 for s in STATES})
    sq: dict[str, np.ndarray] = field(default_factory=lambda: {s: np.zeros(3) for s in STATES})

    def learn(self, x: tuple[float, float, float], state: str, after_hint: bool = False) -> None:
        """An answer teaches the map, unless it came after the app's own hint (it would learn its own guess)."""
        if after_hint or state not in self.sums:
            return
        v = np.asarray(x, dtype=float)
        self.sums[state] += v
        self.sq[state] += v * v
        self.counts[state] += 1

    def centre(self, s: str) -> np.ndarray:
        n = self.counts[s]
        pop = np.asarray(POPULATION[s])
        if n == 0:
            return pop
        own = self.sums[s] / n
        w = n / (n + self.shrink)
        return w * own + (1 - w) * pop

    def spread(self, s: str) -> float:
        n = self.counts[s]
        if n < 3:
            return POPULATION_SD
        own = np.sqrt(np.maximum(self.sq[s] / n - (self.sums[s] / n) ** 2, 0.05)).mean()
        w = n / (n + self.shrink)
        return float(w * own + (1 - w) * POPULATION_SD)

    def proba(self, x: tuple[float, float, float]) -> dict[str, float]:
        v = np.asarray(x, dtype=float)
        logp = {}
        total_answers = sum(self.counts.values())
        for s in STATES:
            sd = self.spread(s)
            prior = (self.counts[s] + 2.0) / (total_answers + 8.0)      # how often this person is in each state
            logp[s] = -0.5 * float(np.sum((v - self.centre(s)) ** 2)) / sd ** 2 - 3 * math.log(sd) + math.log(prior)
        m = max(logp.values())
        e = {s: math.exp(v - m) for s, v in logp.items()}
        z = sum(e.values())
        return {s: e[s] / z for s in STATES}

    def mirror(self, x: tuple[float, float, float]) -> str | None:
        """"Your body now looks like the moments you picked X": only with enough answers of the person's own."""
        p = self.proba(x)
        s = max(p, key=p.get)
        if p[s] < MIRROR_CONFIDENCE or self.counts[s] < MIRROR_MIN:
            return None
        return s


def picture_answer(figure: str) -> tuple[str | None, float, float]:
    """The state and the pleasure/activation coordinates behind a tapped figure."""
    return PICTURES[figure]


def what_the_body_says(act: float, rec: float, load: float) -> str:
    """Plain words for the three axes, with no hormone names and no verdict on pleasant or unpleasant."""
    a = "very activated" if act > 1.0 else "activated" if act > 0.4 else "settled" if act < -0.4 else "steady"
    r = "recovering well" if rec > 0.4 else "not recovering much" if rec < -0.4 else ""
    l = "carrying a load from the last hours or the night" if load > 0.5 else ""
    parts = [p for p in (a, r, l) if p]
    return "Your body looks " + ", ".join(parts) + ". How does it feel to you?"
