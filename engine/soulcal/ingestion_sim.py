"""One tap, many answers, simulated: four weeks of questions, asked three ways (docs/36).

Synthetic people over 28 days. Each has a true check score (PHQ-9, items included) that shapes how many days are
unpleasant and low; three moments a day in one of the four states; two small steps (one the bracelet sees, one it
does not); a daily yes or no for contact with someone; a good or poor night that the bracelet reads right 75% of the
time; and a state map that is sure (and right 85% of the time) at 40% of moments.

Three ways of asking, same things to learn:

* **words**: one question at an ambiguous moment a day ("which of these?"), and every evening four separate
  questions (each step, contact, sleep); the full PHQ-9 on days 14 and 28.
* **pictures**: the same, but the moment question is a tap on the mood field.
* **one tap**: the mood field at the ambiguous moment, a one-second "like this?" when the map is sure, one evening
  card already filled in from the bracelet and from the day (the person fixes only what is wrong), and the adaptive
  check that starts from what the daily figures said.

Measured per week: seconds and taps the person spends, and how much is known right: labels for the state map,
step days, contact, sleep, and the check decision (above or below the cut-off).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from . import ingestion as I

STATES = ("calm", "energized", "tense", "low")


@dataclass
class People:
    p_right_state: float = 0.8      # a typical person's answer about the moment
    p_right_yesno: float = 0.95     # a yes or no about the day
    p_fix: float = 0.85             # a wrong pre-filled line is noticed and fixed
    map_sure: float = 0.40          # moments where the map is sure
    map_right_when_sure: float = 0.85
    sleep_seen: float = 0.75
    step_seen: float = 0.95         # the bracelet's reading of the step it can see
    yes_to_wrong: float = 0.20      # says yes to a wrong "like this?" (agreeing is easier than disagreeing)


def _person(rng):
    sev = int(np.clip(rng.choice([rng.normal(5, 3), rng.normal(13, 4)], p=[0.6, 0.4]), 0, 27))
    items = np.clip(np.round(sev / 9 + rng.normal(0, 0.8, 9)), 0, 3).astype(int)
    total = int(items.sum())
    low_p = 0.05 + 0.7 / (1 + np.exp(-(total - 9) / 3))
    return total, items, low_p, rng.uniform(0.4, 0.8), rng.uniform(0.4, 0.8), rng.uniform(0.3, 0.7)


def run(rng, how: str, ppl: People | None = None) -> dict:
    ppl = ppl or People()
    total, items, low_p, p_a, p_b, p_social = _person(rng)
    sec = taps = 0.0
    labels = labels_right = 0
    known = {"step_seen": [0, 0], "step_unseen": [0, 0], "contact": [0, 0], "sleep": [0, 0], "day": [0, 0]}
    low_days_reported = []
    check_right, check_items = [], []
    for day in range(1, 29):
        low_day = rng.random() < low_p
        moments = [3 if low_day and rng.random() < 0.7 else rng.integers(0, 3) for _ in range(3)]
        done_a, done_b = rng.random() < p_a, rng.random() < p_b
        contact, good_sleep = rng.random() < p_social, rng.random() < 0.6
        # moments
        ambiguous = [i for i in range(3) if rng.random() > ppl.map_sure]
        sure = [i for i in range(3) if i not in ambiguous]
        if ambiguous:
            i = ambiguous[0]
            right = rng.random() < ppl.p_right_state
            sec += I.SECONDS["word_question"] if how == "words" else I.SECONDS["mood_field"]
            taps += 1
            labels += 1
            labels_right += right
        if how == "one_tap":
            for i in sure[:2]:                                   # "like this?"
                guess_right = rng.random() < ppl.map_right_when_sure
                sec += I.SECONDS["confirm"]
                taps += 1
                says_yes = (rng.random() < ppl.p_right_yesno) if guess_right else (rng.random() < ppl.yes_to_wrong)
                if says_yes:
                    labels += 1
                    labels_right += guess_right
                else:                                            # "no" opens the mood field
                    sec += I.SECONDS["mood_field"]
                    taps += 1
                    labels += 1
                    labels_right += rng.random() < ppl.p_right_state
        # the day's figure: in 'one tap' the evening card pre-fills it from the moments, else it is not asked
        day_answer = None
        if how == "one_tap":
            pre_low = sum(m == 3 for m in moments) >= 2
            day_answer = pre_low if pre_low == low_day or rng.random() > ppl.p_fix else low_day
            fixes = int(pre_low != low_day and day_answer == low_day)
        # the evening
        if how in ("words", "pictures"):
            for k, truth in (("step_seen", done_a), ("step_unseen", done_b), ("contact", contact), ("sleep", good_sleep)):
                ans = truth if rng.random() < ppl.p_right_yesno else not truth
                known[k][0] += ans == truth
                known[k][1] += 1
                sec += I.SECONDS["word_question"]
                taps += 1
            day_answer = None
        else:
            pre = {"step_seen": done_a if rng.random() < ppl.step_seen else not done_a,
                   "step_unseen": p_b > 0.5, "contact": p_social > 0.5,
                   "sleep": good_sleep if rng.random() < ppl.sleep_seen else not good_sleep}
            truth = {"step_seen": done_a, "step_unseen": done_b, "contact": contact, "sleep": good_sleep}
            sec += I.SECONDS["evening_card_glance"]
            taps += 1
            for k in pre:
                final = pre[k]
                if pre[k] != truth[k] and rng.random() < ppl.p_fix:
                    final = truth[k]
                    fixes += 1
                known[k][0] += final == truth[k]
                known[k][1] += 1
            sec += fixes * I.SECONDS["evening_card_fix"]
            taps += fixes
            known["day"][0] += day_answer == low_day
            known["day"][1] += 1
            low_days_reported.append(day_answer)
        # the check, days 14 and 28
        if day in (14, 28):
            truth_above = total >= 10
            noisy_items = np.clip(items + rng.choice([-1, 0, 0, 0, 1], 9), 0, 3)
            if how == "one_tap":
                recent = low_days_reported[-14:]
                chk = I.AdaptiveCheck(prior=I.prior_from_days(float(np.mean(recent)), len(recent)))
                while (it := chk.next_item()) is not None:
                    chk.answer(it, int(noisy_items[it]))
                n_items = len(chk.asked)
                above = chk.p_above() >= 0.5
            else:
                n_items = 9
                above = noisy_items.sum() >= 10
            sec += n_items * I.SECONDS["item"]
            taps += n_items
            check_items.append(n_items)
            check_right.append(above == truth_above)
    weeks = 4
    out = {"seconds_week": sec / weeks, "taps_week": taps / weeks, "labels_week": labels / weeks,
           "labels_right": labels_right / max(labels, 1), "check_right": float(np.mean(check_right)),
           "check_items": float(np.mean(check_items)), "true_score": total}
    for k, (r, n) in known.items():
        out[f"{k}_right"] = r / n if n else float("nan")
    return out


def simulate(people: int = 2000, seed: int = 0, ppl: People | None = None) -> dict:
    res = {}
    for how in ("words", "pictures", "one_tap"):
        rows = [run(np.random.default_rng([seed, i]), how, ppl) for i in range(people)]
        keys = rows[0].keys()
        res[how] = {k: (float(np.nanmean(v)) if not np.all(np.isnan(v := np.array([r[k] for r in rows], float)))
                        else float("nan")) for k in keys if k != "true_score"}
        near = [r for r in rows if 7 <= r["true_score"] <= 13]
        res[how]["check_right_near_cutoff"] = float(np.mean([r["check_right"] for r in near]))
    return res


def information_per_second(res: dict) -> dict:
    """Things known right per week (labels plus day facts) divided by the seconds spent."""
    out = {}
    for how, r in res.items():
        facts = r["labels_week"] * r["labels_right"] + 7 * sum(
            r[k] for k in ("step_seen_right", "step_unseen_right", "contact_right", "sleep_right")
            if not np.isnan(r[k]))
        out[how] = {"known_week": facts, "per_second": facts / r["seconds_week"], "per_tap": facts / r["taps_week"]}
    return out


def sensitivity(people: int = 800) -> list[dict]:
    """How the comparison moves with how often people fix a wrong line, how often the map is sure, and how often
    people agree with a wrong guess."""
    rows = []
    for fix in (0.6, 0.85, 0.95):
        for sure in (0.2, 0.4, 0.6):
          for yes in (0.1, 0.2, 0.4):
            r = simulate(people, 5, People(p_fix=fix, map_sure=sure, yes_to_wrong=yes))
            rows.append({"p_fix": fix, "map_sure": sure, "yes_to_wrong": yes,
                         **{f"{h}_{m}": r[h][m] for h in r for m in ("seconds_week", "labels_week", "labels_right",
                                                                       "step_unseen_right", "check_right")}})
    return rows
