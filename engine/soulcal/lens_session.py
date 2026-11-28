"""One loop, four lenses: the engine, the person's voice and body, their answers and the readings, joined (docs/31).

`LensSession` sits between the engine and the person:

* **reading**: the engine reads voice, words, face and body against the person's baseline, as always. The lens only
  says it: science, feeling, the tarot card or the element. Nothing in a lens changes the reading.
* **why**: every reading says what it rests on, from the engine's own per-channel evidence ("your voice is slower,
  your heart is faster than usual"), so the person can judge whether it makes sense (reflective interpretability:
  people in distress need to see where an answer comes from).
* **answers**: the scaffolded questions (pleasant? energy? pushing or holding back?) are asked in the lens, mapped
  back to the same choice, composed into a state and taught to the engine, weighted by how far this person's
  answers can be trusted **in this lens**. A symbolic lens can pull answers towards the symbol (people who know
  their sign describe themselves more like it), so reliability is learned per lens and a lens that drifts from
  confident readings teaches the engine less.
* **contest**: "not me" is always one tap away and becomes a correction; the person's word beats the reading.
* **direction**: the person's goal and their own words for where they want to go come from them, never from the
  system; the week is described, never graded.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .engine import ASK, QUIET, SoulEngine
from .presentation import Plan, Settings, canonical, configure, present, question, reappraisal
from .schema import Decision, Profile, Reading
from .understanding import AnswerReliability, compose

CHANNEL_WORDS = {"face": "your face", "voice": "your voice", "text": "your words", "memory": "this kind of moment",
                 "heart_rate": "your heart rate", "hrv_rmssd": "your heart-rate variability",
                 "skin_temp": "your skin temperature", "motion": "how much you move", "body": "your body"}


@dataclass
class LensSession:
    profile: Profile
    settings: Settings = field(default_factory=Settings)
    direction_words: str | None = None          # the person's own words: "calmer evenings", "more courage at work"
    engine: SoulEngine = field(init=False)
    plan: Plan = field(init=False)
    reliability: dict = field(default_factory=dict)

    def __post_init__(self):
        cfg, self.plan = configure(self.settings)
        self.engine = SoulEngine(self.profile, cfg)

    # ----------------------------------------------------------------------------------------------- reading
    def why(self, d: Decision, state: str, top: int = 2) -> list[str]:
        """The channels that pushed most towards this state, in plain words."""
        ev = sorted(((v.get(state, 0.0), c) for c, v in d.contributions.items()), reverse=True)
        return [CHANNEL_WORDS.get(c, c) for v, c in ev[:top] if v > 0]

    def read(self, r: Reading, *, word: str | None = None, challenge: str | None = None,
             sign: str | None = None) -> dict:
        d = self.engine.observe(r)
        lens = self.settings.lens
        best = max(d.proba, key=d.proba.get)
        view = {"index": d.reading_index, "action": d.action, "proba": d.proba, "lens": lens}
        if d.action == QUIET:
            view["text"] = None
            return view
        state = d.state or best
        reasons = self.why(d, state)
        view["text"] = present(state, d.proba[state], lens, sign=sign, word=word)
        view["why"] = "This rests on " + " and ".join(reasons) + "." if reasons else "This rests on your readings."
        view["contest"] = "Not me"
        if d.action == ASK:
            view["questions"] = [question("valence", lens), question("energy", lens)]
            view["options"] = d.options
        high = state in ("tense", "energized")
        if high and self.plan.direction:
            view.setdefault("questions", []).append(question("direction", lens))
        r_ = reappraisal(state, high, challenge, lens, self.plan)
        if r_:
            view["reappraisal"] = r_
        view["state"] = state
        return view

    # ----------------------------------------------------------------------------------------------- answers
    def _rel(self) -> AnswerReliability:
        return self.reliability.setdefault(self.settings.lens, AnswerReliability())

    def answer(self, view: dict, answers: dict[str, str]) -> str | None:
        """Answers given in the lens ({"valence": "shadow", "energy": "moving"}) -> the state the engine learns."""
        lens = self.settings.lens
        val = canonical("valence", lens, answers["valence"]) if "valence" in answers else None
        en = canonical("energy", lens, answers["energy"]) if "energy" in answers else None
        states = compose(val, en)
        if len(states) != 1:
            return None                                   # 'not sure' somewhere: nothing wrong is learned
        st = states[0]
        read = max(view["proba"], key=view["proba"].get)
        confident = view["proba"][read] >= 0.6
        w = self._rel().weight(read, st, confident) if self.plan.weigh_answers else 1.0
        self._rel().record(read, st, confident)
        if w > 0:
            self.engine.answer(view["index"], st, weight=w)
        return st

    def contest(self, view: dict, state: str) -> None:
        """'Not me': the person names what it was; the reading yields."""
        self.engine.correct(view["index"], state)
        self._rel().record(view.get("state", state), state, False)

    def lens_trust(self) -> dict[str, float]:
        return {k: round(v.reliability, 3) for k, v in self.reliability.items()}
