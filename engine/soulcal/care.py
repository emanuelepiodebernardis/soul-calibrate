"""Two layers of care: keeping an eye, and going deeper (docs/33).

The engine reads how a person is. This module decides what to *offer*, in two layers that share one knowledge graph.

**Layer 1 (keeping an eye)** is for everyone. It uses the light form of every technique in the graph: naming a
feeling, a calm minute with the bracelet, a stimulus-control tip at night, one small pleasant action, a draft
written instead of sent, the weekly view. Nothing is a programme and nothing is pushed: apps help people
without symptoms little (Linardon et al. 2024: g = 0.21 for unselected samples vs 0.52 for samples with
symptoms), so Layer 1 stays light and curious.

**Layer 2 (going deeper)** is for people who say they have a problem, or want to look at one. They flag what
weighs on them (sleep, low mood, worry, social anxiety, panic, stress). Each flag has a short validated check,
a set of transdiagnostic processes it rests on, and a programme with trial evidence. The planner reads the
flags as a graph:

* concerns that share processes form a cluster (sleep, low mood and worry share sleep disruption and
  repetitive thinking: insomnia is a bridge in symptom networks); one programme leads each cluster and the
  others ride on the shared techniques;
* within a cluster the lead is the concern with the most leverage: its severity times how much it shares with
  the person's other concerns (treating insomnia improved depressive symptoms, 87% of that effect through
  better sleep: Henry et al.; Freeman et al. 2017);
* a concern that shares little (social anxiety next to insomnia) is its own track;
* at most two programmes at once (burden), the person can pin what matters most to them, and every two weeks
  the check decides: below the cut-off -> back to Layer 1 for that concern; no reliable change by week 6 ->
  a person reviews it (not more app);
* any sign of risk goes to people at once; no programme answers it.

This is the modular logic of MATCH (Weisz et al. 2012) and the tailored internet CBT of Johansson et al. 2012,
built on the processes that transdiagnostic treatments target (Barlow et al. 2017; Hofmann & Hayes 2019).
Everything clinical (cut-offs, contraindications, thresholds) is a default to be set with a clinical partner.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

# ---------------------------------------------------------------------------------------------------------------
# The knowledge graph
# ---------------------------------------------------------------------------------------------------------------

PROCESSES = {  # transdiagnostic processes: what keeps a problem going, shared across problems
    "sleep_disruption": "Sleep that is short, broken or at irregular times",
    "low_reward": "Fewer rewarding moments; withdrawing from what used to help",
    "repetitive_thinking": "Worry about what may come, rumination about what was",
    "avoidance": "Staying away from what is feared, which keeps the fear",
    "hyperarousal": "A body that stays on alert: fast heart, tension, startle",
    "low_awareness": "Finding it hard to tell feelings apart or name them",
}

MEASURES = {  # short validated checks; cut-offs are defaults to confirm with the clinical partner
    "ISI": {"name": "Insomnia Severity Index", "items": 7, "range": (0, 28), "cutoff": 10},
    "PHQ-9": {"name": "Patient Health Questionnaire", "items": 9, "range": (0, 27), "cutoff": 10, "risk_item": 9},
    "GAD-7": {"name": "Generalized Anxiety Disorder scale", "items": 7, "range": (0, 21), "cutoff": 10},
    "Mini-SPIN": {"name": "Mini Social Phobia Inventory", "items": 3, "range": (0, 12), "cutoff": 6},
    "PDSS-SR": {"name": "Panic Disorder Severity Scale, self-report", "items": 7, "range": (0, 28), "cutoff": None},
    "PSS-10": {"name": "Perceived Stress Scale", "items": 10, "range": (0, 40), "cutoff": None},
}

# technique -> processes it works on, the light Layer-1 form (or None), whether Layer 2 needs a clinical gate
TECHNIQUES = {
    "affect_labeling": {"targets": {"low_awareness": 1.0, "hyperarousal": 0.3},
                        "light": "Name it: one word for what you feel, chosen by you", "gate": False},
    "resonance_breathing": {"targets": {"hyperarousal": 1.0},
                            "light": "Calm now: the bracelet paces about six breaths a minute", "gate": False},
    "weekly_feedback": {"targets": {"low_awareness": 0.6, "low_reward": 0.3},
                        "light": "The week: patterns, never grades, ending in one concrete step", "gate": False},
    "stimulus_control": {"targets": {"sleep_disruption": 1.0},
                         "light": "Awake for a while? Get up, low light, come back when sleepy", "gate": False},
    "sleep_diary": {"targets": {"sleep_disruption": 0.4},
                    "light": "Sleep from the bracelet, shown without a score", "gate": False},
    "sleep_restriction": {"targets": {"sleep_disruption": 1.2}, "light": None, "gate": True},
    "activity_scheduling": {"targets": {"low_reward": 1.0, "avoidance": 0.3},
                            "light": "One small action that lifted you before", "gate": False},
    "worry_time": {"targets": {"repetitive_thinking": 1.0, "sleep_disruption": 0.3},
                   "light": "Drafts: write it now, keep it, read it tomorrow", "gate": False},
    "cognitive_restructuring": {"targets": {"repetitive_thinking": 0.8, "avoidance": 0.3}, "light": None, "gate": False},
    "social_exposure": {"targets": {"avoidance": 1.0, "hyperarousal": 0.3}, "light": None, "gate": False},
    "interoceptive_exposure": {"targets": {"hyperarousal": 0.8, "avoidance": 0.6}, "light": None, "gate": True},
    "human_support": {"targets": {}, "light": "A person or a service, one tap away", "gate": False},
}

# Programme effects are between-group effect sizes from meta-analyses or large trials of digital programmes in
# people with the problem; `source` says which. Layer 2 sets them as the bar to meet, not as a promise.
PROGRAMMES = {
    "sleep": {"name": "Sleep (digital CBT for insomnia)", "weeks": 6, "minutes_week": 55,
              "techniques": ["stimulus_control", "sleep_restriction", "sleep_diary", "worry_time"],
              "effect": 0.76, "source": "Henry et al. 2021, J Sleep Res (Sleepio, insomnia + PHQ-9 >= 10)"},
    "activation": {"name": "Behavioural activation", "weeks": 8, "minutes_week": 45,
                   "techniques": ["activity_scheduling", "weekly_feedback"],
                   "effect": 0.52, "source": "Linardon et al. 2024: apps, depression, samples with symptoms"},
    "worry": {"name": "Worry and generalised anxiety (internet CBT)", "weeks": 8, "minutes_week": 50,
              "techniques": ["worry_time", "cognitive_restructuring", "resonance_breathing"],
              "effect": 0.62, "source": "Pauley et al. 2021, Psychol Med: digital, generalised anxiety"},
    "social": {"name": "Social anxiety (internet CBT with exposure)", "weeks": 10, "minutes_week": 60,
               "techniques": ["social_exposure", "cognitive_restructuring"],
               "effect": 0.76, "source": "Pauley et al. 2021, Psychol Med: digital, social anxiety"},
    "panic": {"name": "Panic (internet CBT with interoceptive exposure)", "weeks": 8, "minutes_week": 50,
              "techniques": ["interoceptive_exposure", "cognitive_restructuring"],
              "effect": 1.08, "source": "Pauley et al. 2021, Psychol Med: digital, panic disorder"},
    "stress": {"name": "Stress (breathing biofeedback and worry time)", "weeks": 6, "minutes_week": 40,
               "techniques": ["resonance_breathing", "worry_time", "activity_scheduling"],
               "effect": 0.40, "source": "assumption: small acute effects of apps on stress (Linardon et al. 2024, "
                                         "Health Psychol Rev); HRV biofeedback g = 0.83 in elevated samples (Goessl 2017)"},
}

CONCERNS = {  # what a person can flag in Layer 2: the processes it rests on, its check and its programme
    "sleep": {"flag": "I sleep badly", "measure": "ISI", "programme": "sleep",
              "processes": {"sleep_disruption": 1.0, "hyperarousal": 0.5, "repetitive_thinking": 0.4},
              "signals": ["late or irregular sleep from the bracelet", "night awakenings", "high resting heart rate at night"]},
    "low_mood": {"flag": "I feel low, things have lost their taste", "measure": "PHQ-9", "programme": "activation",
                 "processes": {"low_reward": 1.0, "repetitive_thinking": 0.6, "sleep_disruption": 0.5, "avoidance": 0.4},
                 "signals": ["many 'low' readings", "less movement and time out", "flat voice"]},
    "worry": {"flag": "I worry a lot and can't stop", "measure": "GAD-7", "programme": "worry",
              "processes": {"repetitive_thinking": 1.0, "hyperarousal": 0.6, "sleep_disruption": 0.4},
              "signals": ["many 'tense' readings", "tense in the evening", "fast heart without movement"]},
    "social_anxiety": {"flag": "Being with people makes me anxious", "measure": "Mini-SPIN", "programme": "social",
                       "processes": {"avoidance": 1.0, "hyperarousal": 0.5, "repetitive_thinking": 0.4},
                       "signals": ["tense readings around social moments", "fewer social moments over time"]},
    "panic": {"flag": "I have sudden waves of panic", "measure": "PDSS-SR", "programme": "panic",
              "processes": {"hyperarousal": 1.0, "avoidance": 0.7},
              "signals": ["sudden heart-rate peaks at rest", "Calm now pressed in bursts"]},
    "stress": {"flag": "I'm under constant stress", "measure": "PSS-10", "programme": "stress",
               "processes": {"hyperarousal": 0.7, "repetitive_thinking": 0.5, "sleep_disruption": 0.4},
               "signals": ["tense on workdays", "short sleep before busy days"]},
}

CORE = ["affect_labeling", "resonance_breathing", "weekly_feedback"]   # shared by everyone, in both layers
CLUSTER_OVERLAP = 0.45   # concerns sharing at least this much (cosine of their processes) form one cluster
MAX_ACTIVE = 2           # programmes at once
REVIEW_WEEKS = 2         # the short check every two weeks
NOT_ON_TRACK_WEEK = 6    # no reliable change by then -> a person reviews it


def _vec(c: str) -> np.ndarray:
    p = CONCERNS[c]["processes"]
    return np.array([p.get(k, 0.0) for k in PROCESSES])


def overlap(a: str, b: str) -> float:
    """How much two concerns share: the cosine of their process profiles (0 = nothing, 1 = the same)."""
    va, vb = _vec(a), _vec(b)
    return float(va @ vb / (np.linalg.norm(va) * np.linalg.norm(vb)))


def technique_reach(technique: str, concern: str) -> float:
    """How much a technique works on a concern: its process targets weighed by the concern's processes."""
    t = TECHNIQUES[technique]["targets"]
    p = CONCERNS[concern]["processes"]
    return float(sum(w * p.get(k, 0.0) for k, w in t.items()) / max(sum(p.values()), 1e-9))


def programme_reach(programme: str, concern: str) -> float:
    """Share of a programme's effect that reaches a concern it does not target (1 for its own concern)."""
    own = [c for c, v in CONCERNS.items() if v["programme"] == programme]
    if concern in own:
        return 1.0
    techs = PROGRAMMES[programme]["techniques"]
    mine = sum(technique_reach(t, concern) for t in techs)
    target = sum(technique_reach(t, own[0]) for t in techs)
    return float(min(1.0, mine / max(target, 1e-9)))


def graph() -> dict:
    """The care knowledge graph as nodes and links (for the project graph and for the app's content)."""
    nodes, links = [], []
    for k, v in PROCESSES.items():
        nodes.append({"id": f"process:{k}", "type": "process", "label": v})
    for k, v in MEASURES.items():
        nodes.append({"id": f"measure:{k}", "type": "measure", "label": v["name"]})
    for k, v in TECHNIQUES.items():
        nodes.append({"id": f"technique:{k}", "type": "technique", "label": k.replace("_", " "),
                      "layer1": v["light"], "clinical_gate": v["gate"]})
        for p, w in v["targets"].items():
            links.append({"source": f"technique:{k}", "target": f"process:{p}", "relation": "works_on", "weight": w})
    for k, v in PROGRAMMES.items():
        nodes.append({"id": f"programme:{k}", "type": "programme", "label": v["name"], "effect": v["effect"],
                      "source": v["source"]})
        for t in v["techniques"]:
            links.append({"source": f"programme:{k}", "target": f"technique:{t}", "relation": "uses"})
    for k, v in CONCERNS.items():
        nodes.append({"id": f"concern:{k}", "type": "concern", "label": v["flag"]})
        links.append({"source": f"concern:{k}", "target": f"measure:{v['measure']}", "relation": "checked_by"})
        links.append({"source": f"concern:{k}", "target": f"programme:{v['programme']}", "relation": "treated_by"})
        for p, w in v["processes"].items():
            links.append({"source": f"concern:{k}", "target": f"process:{p}", "relation": "rests_on", "weight": w})
    cs = list(CONCERNS)
    for i, a in enumerate(cs):
        for b in cs[i + 1:]:
            o = overlap(a, b)
            if o >= CLUSTER_OVERLAP:
                links.append({"source": f"concern:{a}", "target": f"concern:{b}", "relation": "shares", "weight": round(o, 2)})
    return {"nodes": nodes, "links": links}


# ---------------------------------------------------------------------------------------------------------------
# Layer 1: light offers for everyone
# ---------------------------------------------------------------------------------------------------------------

def layer1_offers(state: str | None, *, night: bool = False, awake_minutes: int = 0, low_days: int = 0,
                  wants_to_text: bool = False) -> list[str]:
    """The light forms of the graph's techniques that fit this moment. Offers, never programmes."""
    out = [TECHNIQUES["affect_labeling"]["light"]]
    if state == "tense":
        out.append(TECHNIQUES["resonance_breathing"]["light"])
    if night and awake_minutes >= 20:
        out.append(TECHNIQUES["stimulus_control"]["light"])
    if state == "low" and low_days >= 3:
        out.append(TECHNIQUES["activity_scheduling"]["light"])
    if wants_to_text and night:
        out.append(TECHNIQUES["worry_time"]["light"])
    return out


# ---------------------------------------------------------------------------------------------------------------
# Layer 2: flags, checks and the plan
# ---------------------------------------------------------------------------------------------------------------

@dataclass
class Intake:
    flags: list[str]                                   # what the person ticked
    scores: dict[str, float] = field(default_factory=dict)   # measure name -> score
    pinned: str | None = None                          # the concern that matters most to them, if they say so
    risk: bool = False                                 # any sign of self-harm (e.g. PHQ-9 item 9 > 0)
    suggested: list[str] = field(default_factory=list)   # concerns the reading suggests; offered, never added

    def __post_init__(self):
        unknown = [f for f in self.flags + self.suggested if f not in CONCERNS]
        if unknown:
            raise ValueError(f"unknown concerns {unknown}; expected some of {list(CONCERNS)}")
        if self.pinned is not None and self.pinned not in self.flags:
            raise ValueError(f"pinned {self.pinned!r} is not among the flags")


@dataclass
class CarePlan:
    route_to_people: bool
    active: list[str]          # programmes running now (at most MAX_ACTIVE)
    queue: list[str]           # programmes waiting, in order
    light: list[str]           # flagged concerns below the cut-off: Layer 1, targeted, measured
    covered: dict[str, str]    # concern -> the programme that also works on it (shared processes)
    clusters: list[list[str]]
    core: list[str]
    to_offer: list[str]        # concerns the reading suggests, to ask the person about
    why: list[str]


def _severity(c: str, scores: dict[str, float]) -> float | None:
    m = MEASURES[CONCERNS[c]["measure"]]
    s = scores.get(CONCERNS[c]["measure"])
    if s is None:
        return None
    lo, hi = m["range"]
    return (s - lo) / (hi - lo)


def above_cutoff(c: str, scores: dict[str, float]) -> bool:
    m = MEASURES[CONCERNS[c]["measure"]]
    s = scores.get(CONCERNS[c]["measure"])
    if m["cutoff"] is None or s is None:
        return True            # no agreed cut-off: the person's flag decides
    return s >= m["cutoff"]


def clusters_of(concerns: list[str], threshold: float = CLUSTER_OVERLAP) -> list[list[str]]:
    left, out = list(concerns), []
    while left:
        group, frontier = [left.pop(0)], None
        changed = True
        while changed:
            changed = False
            for c in list(left):
                if any(overlap(c, g) >= threshold for g in group):
                    group.append(c)
                    left.remove(c)
                    changed = True
        out.append(group)
    return out


def leverage(c: str, others: list[str], scores: dict[str, float]) -> float:
    """Severity times how much this concern shares with the person's other concerns (a bridge counts more)."""
    sev = _severity(c, scores)
    sev = 0.5 if sev is None else sev
    return sev * (1.0 + sum(overlap(c, o) for o in others if o != c))


def plan(intake: Intake, max_active: int = MAX_ACTIVE) -> CarePlan:
    why: list[str] = []
    if intake.risk:
        return CarePlan(True, [], [], [], {}, [], CORE, [], ["A sign of risk: a person and a service first; no programme answers it."])
    confirmed = [c for c in intake.flags if above_cutoff(c, intake.scores)]
    light = [c for c in intake.flags if c not in confirmed]
    for c in light:
        why.append(f"{c}: flagged, below the cut-off of its check: Layer 1 offers aimed at it, checked every two weeks.")
    groups = clusters_of(confirmed)
    leads, covered = [], {}
    for g in groups:
        ranked = sorted(g, key=lambda c: leverage(c, confirmed, intake.scores), reverse=True)
        if intake.pinned in g:
            ranked.remove(intake.pinned)
            ranked.insert(0, intake.pinned)
        lead = ranked[0]
        leads.append((lead, max(leverage(c, confirmed, intake.scores) for c in g), g))
        for c in ranked[1:]:
            # a concern rides on the lead's programme when that programme reaches it; it then queues behind it
            r = programme_reach(CONCERNS[lead]["programme"], c)
            covered[c] = CONCERNS[lead]["programme"]
            why.append(f"{c}: shares processes with {lead} (overlap {overlap(c, lead):.2f}); the {lead} programme "
                       f"reaches it ({r:.0%}); its own programme follows if the check still says so.")
        if len(g) > 1:
            why.append(f"{lead} leads its cluster {g}: highest leverage (severity x what it shares).")
    leads.sort(key=lambda x: (x[0] != intake.pinned, -x[1]))
    order = [CONCERNS[l]["programme"] for l, _, _ in leads]
    # programmes of covered concerns wait behind their lead, in leverage order
    for lead, _, g in leads:
        for c in sorted([c for c in g if c != lead], key=lambda c: leverage(c, confirmed, intake.scores), reverse=True):
            order.append(CONCERNS[c]["programme"])
    active, queue = order[:max_active], order[max_active:]
    if len(groups) > 1:
        why.append(f"{len(groups)} separate tracks: concerns that share little are not forced into one programme.")
    return CarePlan(False, active, queue, light, covered, groups, CORE,
                    [c for c in intake.suggested if c not in intake.flags], why)


def suggest_from_readings(states: list[str], night_awake_minutes: list[float] | None = None,
                          calm_now_per_day: list[int] | None = None, flags: list[str] | None = None) -> list[str]:
    """What the engine's own readings point to, to *ask* the person about (never added to their plan).

    `states` are the engine's spoken readings over the last two weeks (calm, energized, tense, low); nights and
    Calm now presses come from the bracelet and support.calm_now. Defaults to tune in the pilot (E52):
    low on 40% of readings -> low mood; tense on 40% -> worry; awake 30+ minutes on 4 of the last 14 nights ->
    sleep; Calm now three or more times on 2 days -> panic. Concerns already flagged are not suggested again.
    """
    flags = flags or []
    out = []
    n = max(len(states), 1)
    if states.count("low") / n >= 0.40:
        out.append("low_mood")
    if states.count("tense") / n >= 0.40:
        out.append("worry")
    if night_awake_minutes and sum(m >= 30 for m in night_awake_minutes[-14:]) >= 4:
        out.append("sleep")
    if calm_now_per_day and sum(c >= 3 for c in calm_now_per_day[-14:]) >= 2:
        out.append("panic")
    return [c for c in out if c not in flags]


def review(concern: str, week: int, baseline: float, score: float, reliable_change: float) -> str:
    """Every two weeks: step down, carry on, or bring in a person."""
    cut = MEASURES[CONCERNS[concern]["measure"]]["cutoff"]
    improved = baseline - score >= reliable_change
    if cut is not None and score < cut and improved:
        return "step_down"
    if week >= NOT_ON_TRACK_WEEK and not improved:
        return "person_review"
    return "continue"
