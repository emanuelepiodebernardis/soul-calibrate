"""Clinically inspired, open to everyone (docs/37).

Nightlet is a self-awareness product, not a treatment. Yet the techniques worth offering are the ones clinical
research has tested: stimulus control and a steady wake-up time from CBT for insomnia, scheduling small rewarding
actions from behavioural activation, worry time from CBT for anxiety, gradual approach from exposure, paced breathing
from HRV biofeedback, naming a feeling from affect-labelling studies. This module takes the *mechanisms* from the
clinic and leaves the *clinic* out:

* **Anyone can choose a path.** "Sleep more deeply", "Find your spark again", "Quiet a busy mind", "Feel easier with
  people", "Ride the waves", "Carry less stress". No flag of a problem, no questionnaire, no cut-off is needed.
* **Reflections are optional and never gate.** A short validated questionnaire (the same items clinicians use) can
  be taken to see one's own progress. It orders what comes first among the paths the person chose; it never decides
  who gets help, and its number is shown only if the person asks for it.
* **Everyday forms only.** Each technique is offered in the form people can safely use on their own. Two full forms
  (sleep restriction, interoceptive exposure) belong with a professional and are never run by the app.
* **Signposting, not referral.** When a reflection is high, or a path does not help after six weeks, the app says
  that talking to a professional could help and how to find one. The path goes on if the person wants. Signs of risk
  always come first: a person and a service, then nothing else.

People who live with a condition benefit for the same reason everyone does: the techniques are the tested ones. The
claim is about understanding and everyday wellbeing, never about diagnosing or treating (EU MDR, Rule 11).
"""

from __future__ import annotations

from dataclasses import dataclass, field

from . import care, care_ladder as L

TOPICS = {  # concern (engine name) -> how it is offered to everyone
    "sleep": {"title": "Sleep more deeply", "invite": "Nights that restore you",
              "from": "CBT for insomnia: a steady wake-up time, getting up when awake for long, a wind-down"},
    "low_mood": {"title": "Find your spark again", "invite": "When things have lost a little taste",
                 "from": "Behavioural activation: small actions that used to feel good, planned and noticed"},
    "worry": {"title": "Quiet a busy mind", "invite": "For thoughts that keep going round",
              "from": "CBT for worry: worry time, Drafts for the night, questioning the thought"},
    "social_anxiety": {"title": "Feel easier with people", "invite": "When others make you tense",
                       "from": "Exposure in small steps: one message, one call, one meeting, at your pace"},
    "panic": {"title": "Ride the waves", "invite": "When a wave of fear rises out of nowhere",
              "from": "Learning that a wave peaks and passes; staying a little longer each time"},
    "stress": {"title": "Carry less stress", "invite": "When the load never quite lifts",
               "from": "Paced breathing (HRV biofeedback), worry time, small restoring actions"},
}

EVERYDAY = {  # technique -> the form offered in the app; None = only with a professional
    "affect_labeling": "Name it: one word for what you feel",
    "resonance_breathing": "Breathe with me: the bracelet paces about six breaths a minute",
    "weekly_feedback": "Your week, as a memory",
    "stimulus_control": "Awake for a while? Get up, low light, come back when sleepy",
    "sleep_diary": "Your nights from the bracelet, without a score",
    "sleep_restriction": None,
    "activity_scheduling": "One small thing that used to feel good, planned for this week",
    "worry_time": "Worry time: fifteen minutes at a set hour; Drafts for the night",
    "cognitive_restructuring": "Question the thought: what would you tell a friend?",
    "social_exposure": "One small step toward people, at your pace",
    "interoceptive_exposure": None,
    "human_support": "A person or a service, one tap away",
}
PROFESSIONAL_ONLY = [k for k, v in EVERYDAY.items() if v is None]


@dataclass
class OpenPlan:
    route_to_people: bool
    paths: list[str]                 # topics the person chose, in the order the engine suggests
    first_steps: list[str]           # the two small rituals to choose from (care_ladder)
    signpost: list[str]              # gentle words about professional help, if any applies
    from_clinic: dict[str, str]      # topic -> what it borrows from clinical research
    why: list[str] = field(default_factory=list)


def open_plan(chosen: list[str], reflections: dict[str, float] | None = None, pinned: str | None = None,
              risk: bool = False) -> OpenPlan:
    """A plan for anyone who chose one or more paths. Reflections (validated scores) are optional."""
    assert all(c in TOPICS for c in chosen)
    reflections = reflections or {}
    if risk:
        return OpenPlan(True, [], [], ["You don't have to carry this alone: here is someone to talk to now."], {},
                        ["A sign of risk: a person and a service first; no path answers it."])
    # order: the person's pin first; then what the paths share (a bridge helps more than one), then reflections
    def weight(c):
        sev = care._severity(c, reflections)
        sev = 0.5 if sev is None else sev
        return (c != pinned, -sev * (1 + sum(care.overlap(c, o) for o in chosen if o != c)))
    order = sorted(chosen, key=weight)
    severity = {c: (care._severity(c, reflections) if care._severity(c, reflections) is not None else 0.5) + 0.5
                for c in chosen}
    firsts = L.Ladder(severity).first_choices()
    sign = []
    for c in chosen:
        m = care.CONCERNS[c]["measure"]
        if m in reflections and care.MEASURES[m]["cutoff"] is not None and reflections[m] >= care.MEASURES[m]["cutoff"]:
            sign.append(f"{TOPICS[c]['title']}: what you describe is something professionals help with well. "
                        "If you'd like, here is how to find one; your path stays here too.")
    why = [f"{TOPICS[c]['title']}: {TOPICS[c]['from']}." for c in order]
    return OpenPlan(False, order, firsts, sign, {c: TOPICS[c]["from"] for c in order}, why)


def everyday_form(technique: str) -> str | None:
    """The form of a technique the app offers; None if it only belongs with a professional."""
    return EVERYDAY[technique]


def after_review(topic: str, week: int, improved: bool) -> str | None:
    """Six weeks without change on a path: offer, gently, other ways, including a professional. Never a verdict."""
    if week >= care.NOT_ON_TRACK_WEEK and not improved:
        return (f"{TOPICS[topic]['title']} hasn't moved much in six weeks. That happens. Want to try another way in, "
                "or talk it through with someone who does this for a living?")
    return None
