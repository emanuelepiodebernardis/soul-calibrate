"""One reading, many ways to see it: the person's goal, lens and sharing (docs/31).

The engine underneath does not change. What the person chooses changes three things around it:

* **goal** (what they want from SOUL): understand themselves, live with less stress, keep an eye on how they
  are, or make the most of challenges. The goal sets how the system is calibrated: how many questions, whether
  the understanding layer and the scaffolded questions are on, what the weekly overview puts first, and whether
  a high-energy tense moment before a challenge is offered as fuel (reappraisal) or met with calm;
* **lens** (how readings and questions are presented): science (signals and numbers), feeling (words, body,
  weather), cards (the tarot as readers know it) or zodiac (elements, modalities, the moon sign); see traditions.py. The question underneath is the
  same, so the answer means the same and teaches the engine the same thing;
* **sharing** (how much they give): readings only, a question every other day, one a day, or open (two a day
  and notes). Less sharing is a valid choice; the reading then learns more slowly, and the person is told so.

The weekly overview is a score and a memory, not a judgement: a hard week, a sad day or an obstacle is shown
as what the week held, next to how the person came back from it.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field

from .engine import EngineConfig
from .traditions import card_for, week_spread

GOALS = {
    "understand": "Understand myself better",
    "steady": "Live with less stress",
    "track": "Keep an eye on how I am",
    "perform": "Make the most of challenges",
}
LENS_NAMES = {"science": "Science", "feeling": "Feeling", "cards": "Cards", "zodiac": "Zodiac"}
SHARING = {  # questions a day, notes read
    "readings": (0.0, False),
    "light": (0.5, False),
    "daily": (1.0, True),
    "open": (2.0, True),
}


@dataclass
class Settings:
    goal: str = "track"
    lens: str = "feeling"
    sharing: str = "daily"
    question_hours: tuple | None = None

    def __post_init__(self):
        for name, v, allowed in (("goal", self.goal, GOALS), ("lens", self.lens, LENS_NAMES),
                                 ("sharing", self.sharing, SHARING)):
            if v not in allowed:
                raise ValueError(f"unknown {name} {v!r}; expected one of {list(allowed)}")


@dataclass
class Plan:
    """What the goal and the sharing level switch on around the engine."""

    scaffold: bool             # ask what it is like (pleasant? energy?) before the name
    layer: str                 # understanding layer: "hard moments" | "weekly only"
    weigh_answers: bool        # weigh answers by how much this person's answers can be trusted
    direction: bool            # ask "is it pushing you or holding you back?" after high energy
    reappraise: bool           # offer a tense, high-energy moment before a challenge as fuel
    weekly_first: list[str] = field(default_factory=list)   # what the weekly overview puts first
    notes: bool = True
    bridge: bool = True        # suggesting a person to talk to when hard days last: always on


def configure(s: Settings) -> tuple[EngineConfig, Plan]:
    """Turn the person's choices into the engine's configuration and the plan around it."""
    q, notes = SHARING[s.sharing]          # the person alone decides how many questions; the goal never adds any
    cfg = EngineConfig(max_questions_per_day=q, question_hours=s.question_hours, ask_wide=s.goal == "understand")
    plan = Plan(
        scaffold=True,                     # what it is like before its name: better answers for everyone (docs/30)
        layer="hard moments" if s.goal in ("understand", "steady") else "weekly only",
        weigh_answers=q > 0,
        direction=s.goal in ("perform", "understand"),
        reappraise=s.goal in ("perform", "steady"),
        weekly_first={"understand": ["range", "recovery"], "steady": ["recovery", "pleasant"],
                      "track": ["pleasant", "energy"], "perform": ["challenges", "push"]}[s.goal],
        notes=notes,
    )
    return cfg, plan


# --------------------------------------------------------------------------- how a state looks in each lens
STATE_LOOK = {
    "science": {"calm": "Calm: low activation, pleasant", "energized": "Energized: high activation, pleasant",
                "tense": "Tense: high activation, unpleasant", "low": "Low: low activation, unpleasant"},
    "feeling": {"calm": "Settled, like a clear sky", "energized": "Bright and moving, like a windy sunny day",
                "tense": "Something pulling tight, like a storm building", "low": "Heavy and slow, like a grey morning"},
    "cards": {"calm": "Temperance", "energized": "The Sun", "tense": "Nine of Wands", "low": "Five of Cups"},
    "zodiac": {"calm": "Earth, grounded", "energized": "Fire, burning bright", "tense": "Air, stirred up",
               "low": "Water, running deep and low"},
}
# the element a feeling is said in, in the zodiac lens (the language of the elements: fire drive and anger,
# air thoughts and worry, water feelings and sadness, earth body, weight and steadiness)
WORD_ELEMENT = {"worried": ("air", "thoughts racing"), "frustrated": ("fire", "burning against something"),
                "overwhelmed": ("earth", "carrying a lot of weight"), "restless": ("air", "gusty, can't settle"),
                "sad": ("water", "running low"), "tired": ("earth", "heavy and slow"),
                "lonely": ("water", "far from the shore"), "flat": ("earth", "still and dry"),
                "content": ("water", "calm and full"), "relaxed": ("earth", "resting"), "settled": ("earth", "rooted"),
                "excited": ("fire", "catching"), "motivated": ("fire", "a steady flame"), "playful": ("air", "a light breeze")}
STATE_ELEMENT = {"calm": "earth", "energized": "fire", "tense": "air", "low": "water"}

# the same three scaffolded questions, said four ways; every answer maps to the same choice underneath
QUESTIONS = {
    "valence": {"science": ("Valence: pleasant or unpleasant?", ["pleasant", "unpleasant"]),
                "feeling": ("Does it feel light or heavy?", ["light", "heavy"]),
                "cards": ("Is there more light or shadow in your card today?", ["light", "shadow"]),
                "zodiac": ("Is your sky clear or cloudy today?", ["clear", "cloudy"])},
    "energy": {"science": ("Activation: high or low?", ["high", "low"]),
               "feeling": ("A lot of energy in you, or little?", ["a lot", "little"]),
               "cards": ("Is the figure on it moving or still?", ["moving", "still"]),
               "zodiac": ("Is your element burning or resting?", ["burning", "resting"])},
    "direction": {"science": ("Effect: is the activation helping you or getting in the way?", ["helping", "in the way"]),
                  "feeling": ("Is it pushing you forward or holding you back?", ["pushing", "holding back"]),
                  "cards": ("Is this card's energy flowing, or blocked?", ["flowing", "blocked"]),
                  "zodiac": ("Is this energy fuel, or smoke?", ["fuel", "smoke"])},
}
CANON = {"valence": ["pleasant", "unpleasant"], "energy": ["a lot", "little"], "direction": ["pushing", "holding back"]}


def question(step: str, lens: str) -> dict:
    """One scaffolded question in the chosen lens; 'not sure' is always allowed."""
    text, opts = QUESTIONS[step][lens]
    return {"step": step, "text": text, "options": opts + ["not sure"]}


def canonical(step: str, lens: str, answer: str) -> str | None:
    """Map an answer given in any lens back to the one the engine learns from (None = not sure)."""
    opts = QUESTIONS[step][lens][1]
    return CANON[step][opts.index(answer)] if answer in opts else None


def present(state: str, proba: float, lens: str, *, body: list[tuple[str, float]] | None = None,
            sign: str | None = None, word: str | None = None, direction: str | None = None) -> str:
    """The same reading said in the chosen lens. The body's signals are always the content."""
    look = STATE_LOOK[lens][state]
    sig = ""
    if body:
        n, v = body[0]
        sig = f"your {n} is {'higher' if v > 0 else 'lower'} than usual"
    if lens == "science":
        return f"{look} (confidence {proba:.0%})" + (f"; {sig}." if sig else ".")
    if lens == "feeling":
        return f"{look}." + (f" In the body: {sig}." if sig else "")
    if lens == "cards":
        c = card_for(state, word, direction)
        name = c["card"] + (", reversed" if c["reversed"] else "")
        return (f"Your card: {name} ({c['element']}): {c['meaning']}. {c['question']}" +
                (f" Drawn from your signals, not by chance: {sig}." if sig else ""))
    el, how = WORD_ELEMENT.get(word or "", (STATE_ELEMENT[state], STATE_LOOK["zodiac"][state].split(", ")[1]))
    lead = f"For a {sign}, " if sign else ""
    return (f"{lead}your feelings today are {el}: {how}. A mirror, not a forecast." +
            (f" What it rests on: {sig}." if sig else ""))


def reappraisal(state: str, high_energy: bool, challenge: str | None, lens: str, plan: Plan) -> str | None:
    """Before a challenge, high-energy tension can be met as fuel (arousal reappraisal: Brooks 2014;
    Yeager et al. 2022). Only from high to high energy: never for low, sad or tired states, never without a
    challenge, never when the plan is off. The feeling is not denied; its direction is offered."""
    if not (plan.reappraise and state == "tense" and high_energy and challenge):
        return None
    lines = {
        "science": f"Before {challenge}: heart rate and energy are up. That is your body mobilising; the same "
                   "signals carry excitement. Try saying 'I am excited'.",
        "feeling": f"Before {challenge}, your body is getting ready: more energy, faster heart. You do not have "
                   "to calm it down; you can use it.",
        "cards": f"Nine of Wands before {challenge}: the guard is up. The same energy, turned forward, is the "
                 "Seven of Wands: courage under pressure. Stand your ground.",
        "zodiac": f"Air stirred up before {challenge}: let it be wind in your sails, not a storm.",
    }
    return lines[lens]


# --------------------------------------------------------------------------- the weekly overview: score and memory
def week_overview(entries: list[dict], plan: Plan, lens: str = "feeling", direction_words: str | None = None) -> dict:
    """Entries: dicts with 'day', 'state', optional 'word' (a finer word), 'situation', 'direction' and 'confirmed'.

    Emodiversity is the evenness of the feelings the week held (Shannon entropy of the words, 0 to 1): a mix of
    feelings, unpleasant ones included, goes with better mental and physical health (Quoidbach et al. 2014), so a
    week with sadness in it can score high. The direction, if any, is the person's own words, never the system's.

    Scores are shares, 0-100, with no good or bad: how much of the week was pleasant, how much had energy, how many
    different feelings the person named, how they came back after hard moments, how many challenges they met with
    energy that pushed. The memory keeps what the week held, in the person's own situations."""
    n = len(entries) or 1
    st = [e["state"] for e in entries]
    pleasant = sum(s in ("calm", "energized") for s in st) / n
    energy = sum(s in ("energized", "tense") for s in st) / n
    words = {e.get("word") or e["state"] for e in entries if e.get("confirmed", True)}
    back, waits, i = 0, [], 0
    while i < len(st):                      # readings from a hard state back to a pleasant one
        if st[i] in ("tense", "low"):
            j = i
            while j < len(st) and st[j] in ("tense", "low"):
                j += 1
            if j < len(st):
                back += 1
                waits.append(j - i)
            i = j
        else:
            i += 1
    challenges = [e for e in entries if e.get("situation") and e["state"] in ("tense", "energized")]
    pushed = [e for e in challenges if e.get("direction") == "pushing"]
    import math
    named = Counter(e.get("word") or e["state"] for e in entries)
    tot = sum(named.values())
    ent = -sum(c / tot * math.log(c / tot) for c in named.values()) if tot else 0.0
    emodiv = round(ent / math.log(len(named)), 2) if len(named) > 1 else 0.0   # Quoidbach et al. 2014
    scores = {
        "pleasant": round(100 * pleasant), "energy": round(100 * energy), "range": len(words), "emodiversity": emodiv,
        "recovery": round(sum(waits) / len(waits), 1) if waits else None,
        "challenges": len(challenges), "push": round(100 * len(pushed) / len(challenges)) if challenges else None,
    }
    held = [(e["day"], e["state"], e["situation"], e.get("direction")) for e in entries if e.get("situation")]
    title = {
        "science": f"{scores['pleasant']}% pleasant, {scores['energy']}% high energy, {scores['range']} feelings named",
        "feeling": ("A mostly bright week" if pleasant >= 0.6 else "A week with weather" if pleasant >= 0.4
                    else "A heavy week") + (", with a lot of wind" if energy >= 0.5 else ", mostly still"),
        "cards": "Your week in three cards: " + "; ".join(f"{c['position']}: {c['card']}" for c in week_spread(entries)),
        "zodiac": "Your week's elements: " + ", ".join(
            f"{el} {k}" for el, k in Counter(WORD_ELEMENT.get(e.get("word") or "", (STATE_ELEMENT[e["state"]],))[0]
                                           for e in entries).most_common(3)) + " readings",
    }[lens]
    first = {k: scores[k] for k in plan.weekly_first if k in scores}
    return {"title": title, "first": first, "scores": scores, "held": held[:5],
            "note": "No week is good or bad here: hard moments are part of what it held, next to how you came back.",
            "direction": (f"Where you said you want to go: {direction_words}." if direction_words else None)}


