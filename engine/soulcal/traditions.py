"""The cards and the stars as people already read them, with the person's data as the content (docs/31).

Instead of inventing a symbolic language, the two symbolic lenses use the ones their audience already knows:

* **Tarot**: the Waite-Smith deck (1909), the most used deck in the world, whose original artwork is in the
  public domain in the US and, since 1 January 2022, in the UK and the EU (later editions and their colouring are
  claimed by their publisher, so Nightlet would use the 1909 originals or redraw them). Its structure is kept as
  readers know it: four suits tied to four elements (Wands fire, Cups water, Swords air, Pentacles earth),
  reversals (commonly read as blocked or turned-inward energy, used only where that reading fits), the one-card
  daily pull and the three-card spread. The card is **chosen by the reading, not by chance**: its traditional meaning is the one
  closest to the state and the finer word the person confirmed. The meanings below are common modern readings in
  our own words; each card carries a reflective question, as some therapists now use a daily card as a prompt.
* **Astrology**: elements (fire, earth, air, water), modalities (cardinal, fixed, mutable) and the "big three"
  (sun: identity; moon: emotional nature; rising: how one meets the world). The moon sign, the emotional one, is
  the natural entry point. Nothing is forecast.

The mirror: people who know their sign describe themselves more like it (self-attribution: Pawlik & Buse 1979;
van Rooij 1994, 1999), and birth charts do not predict personality (Carlson 1985). So the sign is never allowed
to define the person: its traits are shown next to the person's **data element**, computed from how their own
feelings move, and the person is asked whether they recognise themselves. Their data has the last word.
"""

from __future__ import annotations

from collections import Counter
from datetime import date, datetime

from .astro import moon_sign, sun_sign

# --------------------------------------------------------------------------- tarot
SUITS = {
    "Wands": ("fire", "energy, drive, passion"),
    "Cups": ("water", "feelings and relationships"),
    "Swords": ("air", "thoughts, worries, words"),
    "Pentacles": ("earth", "the body, work, the material"),
    "Major": ("spirit", "the big themes of a life"),
}

# card -> (suit, upright reading, reversed reading, reflective question)
CARDS = {
    # high energy, unpleasant
    "Nine of Wands": ("Wands", "guard up, holding the line after a long effort", "worn down, defending too much",
                      "What are you protecting right now?"),
    "Nine of Swords": ("Swords", "worry that keeps the mind awake", "the worry starting to loosen",
                       "Which of these thoughts is a fact, and which is a fear?"),
    "Five of Wands": ("Wands", "friction, competing, everyone pulling a different way", "avoiding the clash",
                      "What would you need to say to end the friction?"),
    "Ten of Wands": ("Wands", "carrying too much at once", "putting some of the load down",
                     "Which of these weights is not yours to carry?"),
    "Knight of Swords": ("Swords", "rushing ahead, mind racing", "scattered, all speed and no aim",
                         "Where is all this speed trying to take you?"),
    "Seven of Wands": ("Wands", "standing your ground, courage under pressure", "giving ground, tired of defending",
                       "What are you ready to stand up for?"),
    # low energy, unpleasant
    "Five of Cups": ("Cups", "grief over what was lost; two cups still stand behind", "starting to turn around",
                     "What is still standing behind you?"),
    "Four of Swords": ("Swords", "rest and recovery after strain", "restless rest, not yet recovered",
                       "What would real rest look like today?"),
    "Five of Pentacles": ("Pentacles", "feeling left out in the cold", "finding the way back in",
                          "Who is the lit window you have not knocked on?"),
    "Four of Cups": ("Cups", "flat, not seeing what is offered", "noticing again what is there",
                     "What is being offered that you have not looked at?"),
    # low energy, pleasant
    "Nine of Cups": ("Cups", "contentment, the body at ease", "pleased on the surface only",
                     "What exactly is satisfying you right now?"),
    "Temperance": ("Major", "balance, the right measure", "out of balance, too much of one thing",
                   "What is in the right measure today?"),
    "Ten of Cups": ("Cups", "settled, at home with your people", "home feels far",
                    "Who makes this feel like home?"),
    "Four of Wands": ("Wands", "a stable, glad moment", "the ground shifting",
                      "What is worth celebrating, even small?"),
    # high energy, pleasant
    "Page of Wands": ("Wands", "a new spark, curiosity", "a spark with nowhere to go",
                      "Where does this spark want to go?"),
    "The Chariot": ("Major", "drive and direction, will in motion", "pulled in two directions",
                    "Where are you steering?"),
    "Three of Cups": ("Cups", "celebration and play with friends", "too much of a good thing",
                      "Who would you share this with?"),
    "The Sun": ("Major", "joy, vitality, being seen", "joy dimmed, not gone",
                "What is lighting you up?"),
}
STATE_CARD = {"tense": "Nine of Wands", "low": "Five of Cups", "calm": "Temperance", "energized": "The Sun"}
WORD_CARD = {"worried": "Nine of Swords", "frustrated": "Five of Wands", "overwhelmed": "Ten of Wands",
             "restless": "Knight of Swords", "sad": "Five of Cups", "tired": "Four of Swords",
             "lonely": "Five of Pentacles", "flat": "Four of Cups", "content": "Nine of Cups",
             "relaxed": "Temperance", "settled": "Ten of Cups", "excited": "Page of Wands",
             "motivated": "The Chariot", "playful": "Three of Cups"}


def card_for(state: str, word: str | None = None, direction: str | None = None) -> dict:
    """The card for a reading: the finer word if the person confirmed one, else the state. 'Holding back' turns
    The direction (asked only after high energy) follows how readers use the deck, only where the traditional
    reading fits: tension that pushes becomes the Seven of Wands, courage under pressure; pleasant energy that is
    held back is shown reversed, which for these cards reads as a spark with nowhere to go. Reversals are not used
    elsewhere, because a reversed low card often reads as recovery, which the data has not shown."""
    name = WORD_CARD.get(word or "", STATE_CARD[state])
    if state == "tense" and direction == "pushing":
        name = "Seven of Wands"
    suit, up, rev, q = CARDS[name]
    reversed_ = state == "energized" and direction == "holding back"
    return {"card": name, "suit": suit, "element": SUITS[suit][0], "reversed": reversed_,
            "meaning": rev if reversed_ else up, "question": q}


def week_spread(entries: list[dict]) -> list[dict]:
    """A three-card spread for the week, in a form readers know (situation, obstacle, advice), drawn from the data:
    the week's most frequent state, its most frequent hard moment, and what came before getting back to a pleasant
    state (what helped). Advice comes from the person's own history, never from a forecast."""
    def card(e):
        return card_for(e["state"], e.get("word"), e.get("direction"))
    out = []
    common = Counter((e["state"], e.get("word")) for e in entries).most_common(1)
    if common:
        (s, w), _ = common[0]
        out.append({"position": "Your week", **card_for(s, w)})
    hard = [e for e in entries if e["state"] in ("tense", "low")]
    if hard:
        (s, w), _ = Counter((e["state"], e.get("word")) for e in hard).most_common(1)[0]
        out.append({"position": "What weighed", **card_for(s, w)})
    for a, b in zip(entries, entries[1:]):
        if a["state"] in ("tense", "low") and b["state"] in ("calm", "energized"):
            out.append({"position": "What helped you back", **card(b),
                        "situation": b.get("situation") or a.get("situation")})
            break
    return out


# --------------------------------------------------------------------------- astrology
SIGN_INFO = {  # element, modality
    "Aries": ("fire", "cardinal"), "Taurus": ("earth", "fixed"), "Gemini": ("air", "mutable"),
    "Cancer": ("water", "cardinal"), "Leo": ("fire", "fixed"), "Virgo": ("earth", "mutable"),
    "Libra": ("air", "cardinal"), "Scorpio": ("water", "fixed"), "Sagittarius": ("fire", "mutable"),
    "Capricorn": ("earth", "cardinal"), "Aquarius": ("air", "fixed"), "Pisces": ("water", "mutable"),
}
ELEMENT_TRAITS = {
    "fire": "feelings come hot and fast, a lot of drive, quick to let go",
    "earth": "steady and grounded, feelings change slowly, comfort in the body and routine",
    "air": "thinks and talks feelings through, names them, needs space",
    "water": "feels deeply, feelings come in tides, tuned to others",
}
MODALITY_TRAITS = {
    "cardinal": "starts things, reacts first",
    "fixed": "holds on, feelings and moods last",
    "mutable": "adapts, moods change quickly",
}
BIG_THREE = {"sun": "who you are at the core", "moon": "your emotional nature and what you need to feel safe",
             "rising": "how you meet the world"}


def chart(birth: date, born_at: datetime | None = None) -> dict:
    """Sun sign from the date; moon sign only with a time of birth (the moon changes sign every ~2.5 days).
    Rising needs time and place and is left to the person to enter."""
    out = {"sun": sun_sign(birth)}
    if born_at is not None:
        out["moon"] = moon_sign(born_at)
    for k in list(out):
        el, mo = SIGN_INFO[out[k]]
        out[f"{k}_element"], out[f"{k}_modality"] = el, mo
    return out


def data_element(variability: float, inertia: float, energy: float, granularity: float,
                 norms: dict | None = None) -> dict:
    """The person's element and modality read from how their own feelings move, as a metaphor:

    fire = much high-energy pleasant time; water = feelings that move a lot (tides); earth = feelings that change
    little; air = feelings named finely. Modality from inertia: fixed = moods last, mutable = moods pass quickly,
    cardinal = in between. Norms (means and spreads in a population) turn each into a z-score."""
    n = norms or {"variability": (0.12, 0.05), "energy": (0.5, 0.15), "granularity": (0.5, 0.2),
                  "inertia": (0.35, 0.2)}
    z = lambda k, v: (v - n[k][0]) / max(n[k][1], 1e-9)
    score = {"fire": z("energy", energy), "water": z("variability", variability),
             "earth": -z("variability", variability), "air": z("granularity", granularity)}
    el = max(score, key=score.get)
    zi = z("inertia", inertia)
    mo = "fixed" if zi > 0.43 else "mutable" if zi < -0.43 else "cardinal"
    return {"element": el, "modality": mo, "scores": {k: round(v, 2) for k, v in score.items()}}


def mirror(ch: dict, mine: dict) -> dict:
    """The sign's element next to the data's, and the question. The moon (emotional nature) when known, else sun."""
    which = "moon" if "moon" in ch else "sun"
    sign, el = ch[which], ch[f"{which}_element"]
    same = el == mine["element"]
    art = "an" if el[0] in "aeiou" else "a"
    text = (f"Your {which} is in {sign}, {art} {el} sign: {ELEMENT_TRAITS[el]}. "
            f"Your own feelings these weeks read as {mine['element']}, {mine['modality']}: "
            f"{ELEMENT_TRAITS[mine['element']]}; {MODALITY_TRAITS[mine['modality']]}.")
    q = ("Your sky and your data agree. Do you recognise yourself in it?" if same else
         "Your sky and your data say different things. Which one feels more like you lately?")
    return {"text": text, "question": q, "options": ["the sky", "my data", "both", "neither"], "agree": same}


def population_elements(profiles: list[dict]) -> dict:
    """Data elements and modalities across real people (open ESM profiles): does the mirror tell people apart?
    Norms are the population's own means and spreads."""
    import numpy as np
    keys = {"variability": "na_sd", "inertia": "na_ar1", "energy": "pa_mean", "granularity": "neg_diff"}
    rows = [p for p in profiles if all(p.get(v) == p.get(v) and p.get(v) is not None for v in keys.values())]
    norms = {k: (float(np.mean([p[v] for p in rows])), float(np.std([p[v] for p in rows]))) for k, v in keys.items()}
    out = [data_element(p["na_sd"], p["na_ar1"], p["pa_mean"], p["neg_diff"], norms) for p in rows]
    n = len(out)
    return {"people": n, "norms": norms,
            "element": {k: round(v / n, 3) for k, v in Counter(o["element"] for o in out).most_common()},
            "modality": {k: round(v / n, 3) for k, v in Counter(o["modality"] for o in out).most_common()},
            "combined": {f"{a} {b}": round(v / n, 3) for (a, b), v in
                         Counter((o["element"], o["modality"]) for o in out).most_common(5)}}
