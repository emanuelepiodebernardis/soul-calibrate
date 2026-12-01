"""One tap, many answers: how the app asks (docs/36).

The app has many open questions about a person at any moment: how they feel now, whether a step happened, whether
they talked to someone, how they slept, whether a check score is above its cut-off, whether a suggestion from the
reading holds. Asking each one separately is what makes apps tiring. This module treats every open question as a
*doubt* with a probability over its answers, and every way of asking as an *ask* that can settle several doubts at
once. Each day it chooses the asks that settle the most doubt per second of the person's time, after the bracelet has
settled what it can for free.

The asks (docs/36, section 2):

* **The mood field.** One tap on a 3 x 3 field of figures: left to right unpleasant to pleasant, bottom to top
  low to high energy, distance from the centre how strong. One tap gives pleasure, activation, intensity and so the
  state, and it teaches the state map. Single-item grids like this measure pleasure and arousal with moderate
  validity (Russell et al. 1989; Killgore 1998); the pictorial version needs no words (Bradley & Lang 1994).
* **Yes, that's it.** When the map is fairly sure, the app shows its guess as a figure ("like this?") and the person
  swipes yes or no. One second; a no turns into the mood field.
* **The evening card.** One card a night, already filled in from what the bracelet saw: the day's figure, the steps
  done (wake-up time, walk, breathing are seen), sleep. The person only corrects what is wrong and adds the few
  things nothing can see (the small valued action, the message to someone). Most nights it is one glance and one tap.
* **The adaptive check.** The validated checks (PHQ-9, GAD-7 every two weeks) are not dropped: they decide care
  (docs/33). But the daily figures already say a lot about the score (a daily two-item mood measure correlates
  r = 0.80 with the PHQ-9 in 547 people: JMIR 2018, 20(6):e10001), so the check asks the items that are still uncertain and stops
  when the decision it feeds is clear (above or below the cut-off), as computerized adaptive tests do (12 items on
  average instead of 389, r = 0.95: Gibbons et al. 2012). The full form stays available and is used at the start and
  whenever the decision is close.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

SECONDS = {"mood_field": 2.5, "confirm": 1.0, "evening_card_glance": 1.5, "evening_card_fix": 2.0, "item": 4.0,
           "word_question": 5.0}
DAILY_SECONDS = 12.0          # the default daily allowance; the person can raise or lower it (docs/23)
CONFIRM_WHEN = 0.7            # show "like this?" when the map is at least this sure
MIN_GAIN_BITS = 0.05         # an ask that settles less than this is not worth the person's time
CHECK_SURE = 0.9              # the adaptive check stops when P(above cut-off) is above this or below 1 - this


# The mood field: 3 x 3 cells, rows from high to low energy, columns from unpleasant to pleasant.
# Each cell: (pleasure, activation, coarse state or None for the centre, a finer word to offer next, docs/25).
FIELD = [
    [(-0.8, 0.8, "tense", "irritated"), (0.0, 0.8, None, "alert"), (0.8, 0.8, "energized", "excited")],
    [(-0.6, 0.0, "tense", "uneasy"), (0.0, 0.0, None, "neutral"), (0.6, 0.0, "energized", "cheerful")],
    [(-0.8, -0.8, "low", "sad"), (0.0, -0.8, "low", "tired"), (0.8, -0.8, "calm", "relaxed")],
]
# The same field drawn in each lens: the picture changes, the coordinates do not, so answers stay comparable.
SKINS = {
    "figures": [["clenched", "wide-eyed", "jumping"], ["fidgeting", "neutral", "smiling"],
                ["slumped", "yawning", "lying back"]],
    "weather": [["storm", "strong wind", "bright sunburst"], ["grey and close", "mixed clouds", "sun"],
                ["rain", "fog", "still evening"]],
    "cards": [["the tower", "the runner", "the sun"], ["the knot", "the blank card", "the dancer"],
              ["the well", "the moon", "the garden"]],
}


def field_cell(row: int, col: int, tap_distance: float = 1.0) -> dict:
    """What one tap says: pleasure, activation, intensity, the state for the state map and a finer word to offer."""
    pl, ac, state, finer = FIELD[row][col]
    return {"pleasure": pl * tap_distance, "activation": ac * tap_distance, "intensity": tap_distance,
            "state": state, "finer": finer}


def entropy(p: np.ndarray) -> float:
    p = np.clip(np.asarray(p, dtype=float), 1e-12, 1)
    return float(-(p * np.log2(p)).sum())


@dataclass
class Doubt:
    """An open question with a probability over its answers. Weight: how much it matters to the person's care."""
    name: str
    p: np.ndarray
    weight: float = 1.0

    def update(self, likelihood: np.ndarray) -> None:
        q = self.p * likelihood
        self.p = q / q.sum()

    @property
    def bits(self) -> float:
        return entropy(self.p)


@dataclass
class Ask:
    """A way of asking: its cost in seconds and, for each doubt it informs, P(answer | true value) as a matrix."""
    name: str
    seconds: float
    informs: dict[str, np.ndarray] = field(default_factory=dict)    # doubt -> [answers x values]

    def expected_gain(self, doubts: dict[str, Doubt]) -> float:
        """Weighted expected reduction in uncertainty (bits) over all the doubts this ask touches."""
        gain = 0.0
        for name, lik in self.informs.items():
            d = doubts.get(name)
            if d is None:
                continue
            pa = lik @ d.p                                    # P(answer)
            post = 0.0
            for a in range(lik.shape[0]):
                if pa[a] <= 0:
                    continue
                q = lik[a] * d.p
                post += pa[a] * entropy(q / q.sum())
            gain += d.weight * (d.bits - post)
        return gain

    def value(self, doubts: dict[str, Doubt]) -> float:
        return self.expected_gain(doubts) / self.seconds


def noisy_channel(n: int, accuracy: float) -> np.ndarray:
    """P(answer | truth) for an answer that is right with `accuracy` and otherwise spread over the rest."""
    m = np.full((n, n), (1 - accuracy) / max(n - 1, 1))
    np.fill_diagonal(m, accuracy)
    return m


def choose(asks: list[Ask], doubts: dict[str, Doubt], seconds: float = DAILY_SECONDS) -> list[Ask]:
    """Greedy: the ask with most expected gain per second, then the next, while time is left and it still helps."""
    chosen, left = [], seconds
    pool = list(asks)
    while pool:
        best = max(pool, key=lambda a: a.value(doubts))
        pool.remove(best)
        if best.expected_gain(doubts) < MIN_GAIN_BITS:
            break                        # the best left settles almost nothing: stop asking
        if best.seconds > left:
            continue                     # too long for what is left today; a shorter ask may still fit
        chosen.append(best)
        left -= best.seconds
    return chosen


@dataclass
class AdaptiveCheck:
    """A check (PHQ-9 or GAD-7) asked item by item until the cut-off decision is clear.

    Severity is a grid of total scores 0..max. Daily figures give a prior; each item answer (0-3) updates it through a
    simple item model: an item's expected value is total/9 for PHQ-9 (total/7 for GAD-7), with spread 0.8.
    """
    n_items: int = 9
    cutoff: int = 10
    item_sd: float = 0.8
    prior: np.ndarray | None = None

    def __post_init__(self):
        self.grid = np.arange(0, 3 * self.n_items + 1)
        if self.prior is None:
            self.prior = np.ones(len(self.grid)) / len(self.grid)
        self.post = self.prior / self.prior.sum()
        self.asked: list[int] = []

    def item_likelihood(self, answer: int) -> np.ndarray:
        mean = self.grid / self.n_items
        lik = np.exp(-0.5 * ((answer - mean) / self.item_sd) ** 2)
        return lik / lik.max()

    def answer(self, item: int, value: int) -> None:
        self.asked.append(item)
        q = self.post * self.item_likelihood(value)
        self.post = q / q.sum()

    def p_above(self) -> float:
        return float(self.post[self.grid >= self.cutoff].sum())

    def done(self) -> bool:
        p = self.p_above()
        return len(self.asked) >= self.n_items or p > CHECK_SURE or p < 1 - CHECK_SURE

    def next_item(self) -> int | None:
        if self.done():
            return None
        return next(i for i in range(self.n_items) if i not in self.asked)

    def estimate(self) -> float:
        """Expected total, with the answered items counted as they are."""
        return float((self.grid * self.post).sum())


def prior_from_days(low_day_share: float, n_days: int, n_items: int = 9) -> np.ndarray:
    """What two weeks of daily figures say about the check score: more unpleasant, low-energy days, higher scores.

    A smooth prior centred on 27 * share (PHQ-9) whose width narrows with the number of days answered.
    """
    grid = np.arange(0, 3 * n_items + 1)
    centre = 3 * n_items * min(max(low_day_share, 0.0), 1.0) * 0.85
    width = 3 * n_items * (0.35 / math.sqrt(max(n_days, 1)) + 0.08)
    p = np.exp(-0.5 * ((grid - centre) / width) ** 2)
    return p / p.sum()


def ladder_doubts(ladder, weight: float = 1.0) -> dict[str, Doubt]:
    """The ladder's open questions as doubts (round 16 of the knowledge graph found them asked apart).

    Only the active steps the bracelet cannot see become doubts; their prior is how often the step happened lately.
    """
    from . import care_ladder as L
    out = {}
    for s in ladder.steps:
        if (s.track, s.rung) in L.SEEN_BY_BRACELET:
            continue
        recent = s.days[-2:]
        p_done = (sum(recent) / (7 * len(recent))) if recent else 0.5
        p_done = min(max(p_done, 0.05), 0.95)
        out[f"step:{s.track}"] = Doubt(f"step:{s.track}", np.array([1 - p_done, p_done]), weight)
    return out


def evening_card(doubts: dict[str, Doubt], accuracy: float = 0.95) -> Ask:
    """One card for every yes/no doubt of the day: the person fixes only the lines that are wrong."""
    names = [k for k, d in doubts.items() if len(d.p) == 2]
    return Ask("evening card", SECONDS["evening_card_glance"] + SECONDS["evening_card_fix"] * len(names) / 4,
               {k: noisy_channel(2, accuracy) for k in names})
