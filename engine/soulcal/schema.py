"""Data model: one reading from the device, the user's profile and the decision SOUL-Calibrate returns.

A reading can carry any subset of channels. Missing channels are simply left out of the fusion.

CSV columns accepted by :func:`read_csv` (all optional except ``user_id`` and ``timestamp``)::

    user_id, timestamp (ISO 8601),
    face_calm, face_energized, face_tense, face_low        probabilities from any facial expression model
    voice_calm, voice_energized, voice_tense, voice_low    probabilities from any speech emotion model
    text_calm, text_energized, text_tense, text_low        probabilities from any text model or LLM
    heart_rate (bpm), hrv_rmssd (ms), skin_temp (°C), motion (any activity index)
    self_report                                            the user's own label, when there is one

If a model outputs the seven basic emotions instead, use :func:`basic_emotions_to_states`.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path

STATES = ("calm", "energized", "tense", "low")
N_STATES = len(STATES)
CHANNELS = ("face", "voice", "text")
PHYSIO = ("heart_rate", "hrv_rmssd", "skin_temp", "motion")

# How the seven basic emotions of common facial / speech models spread over the four states
# (valence x arousal quadrants). A starting point, to be replaced by a mapping learned per product.
_BASIC_TO_STATES = {
    "happy": {"energized": 0.6, "calm": 0.4},
    "neutral": {"calm": 0.7, "low": 0.3},
    "surprise": {"energized": 0.6, "tense": 0.4},
    "angry": {"tense": 1.0},
    "fear": {"tense": 1.0},
    "disgust": {"tense": 0.7, "low": 0.3},
    "sad": {"low": 1.0},
}


def basic_emotions_to_states(scores: dict[str, float]) -> dict[str, float]:
    """Map probabilities over the seven basic emotions onto the four states."""
    out = {s: 0.0 for s in STATES}
    for emotion, p in scores.items():
        for state, w in _BASIC_TO_STATES.get(emotion.lower(), {}).items():
            out[state] += p * w
    total = sum(out.values()) or 1.0
    return {s: v / total for s, v in out.items()}


@dataclass
class Reading:
    user_id: str
    timestamp: datetime
    face: dict[str, float] | None = None
    voice: dict[str, float] | None = None
    text: dict[str, float] | None = None
    heart_rate: float | None = None
    hrv_rmssd: float | None = None
    skin_temp: float | None = None
    motion: float | None = None
    self_report: str | None = None
    voice_features: list[float] | None = None   # prosody of the voice note (+ body at that moment), for signatures

    def channel(self, name: str) -> dict[str, float] | None:
        return getattr(self, name)

    def physio(self) -> dict[str, float]:
        return {k: getattr(self, k) for k in PHYSIO if getattr(self, k) is not None}


@dataclass
class Profile:
    user_id: str
    birth_date: date | None = None          # only used by the optional reflection (astrology) layer
    consent_level: int = 0                  # 0: everything stays on the device (see docs/15)


@dataclass
class Decision:
    action: str                             # "speak" | "ask" | "quiet"
    state: str | None                       # the state spoken, when action == "speak"
    options: list[str]                      # the states offered, when action == "ask"
    proba: dict[str, float]
    contributions: dict[str, dict[str, float]] = field(default_factory=dict)  # per channel, log-evidence per state
    incongruence: float | None = None       # personal z-score of words vs expression disagreement
    reason: str = ""
    reading_index: int = -1
    plausible: list[str] = field(default_factory=list)  # the conformal set of plausible states, most likely first


def _probs(row: dict[str, str], prefix: str) -> dict[str, float] | None:
    vals = {s: row.get(f"{prefix}_{s}", "") for s in STATES}
    if not any(v.strip() for v in vals.values()):
        return None
    out = {s: float(v) if v.strip() else 0.0 for s, v in vals.items()}
    total = sum(out.values()) or 1.0
    return {s: v / total for s, v in out.items()}


def _num(row: dict[str, str], key: str) -> float | None:
    v = (row.get(key) or "").strip()
    return float(v) if v else None


def read_csv(path: str | Path) -> list[Reading]:
    """Load readings from a CSV file with the columns described in the module docstring."""
    out = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            report = (row.get("self_report") or "").strip() or None
            if report is not None and report not in STATES:
                raise ValueError(f"unknown self_report {report!r}; expected one of {STATES}")
            out.append(Reading(
                user_id=row["user_id"], timestamp=datetime.fromisoformat(row["timestamp"]),
                face=_probs(row, "face"), voice=_probs(row, "voice"), text=_probs(row, "text"),
                heart_rate=_num(row, "heart_rate"), hrv_rmssd=_num(row, "hrv_rmssd"),
                skin_temp=_num(row, "skin_temp"), motion=_num(row, "motion"), self_report=report,
            ))
    out.sort(key=lambda r: (r.user_id, r.timestamp))
    return out


# ---------------------------------------------------------------------------------------------------------------
# Checking what comes in (docs/38): every input is checked once, at the door, and the rest of the engine can trust it
# ---------------------------------------------------------------------------------------------------------------

PLAUSIBLE = {  # values outside these are sensor faults or unit mistakes, not people
    "heart_rate": (25.0, 230.0),     # bpm
    "hrv_rmssd": (1.0, 300.0),       # ms
    "skin_temp": (20.0, 42.0),       # °C at the wrist
    "motion": (0.0, 50.0),           # any non-negative activity index
}


def _finite(v) -> bool:
    try:
        return v is not None and float(v) == float(v) and abs(float(v)) != float("inf")
    except (TypeError, ValueError):
        return False


def _clean_probs(name: str, p: dict | None, problems: list[str]) -> dict[str, float] | None:
    if p is None:
        return None
    unknown = [k for k in p if k not in STATES]
    if unknown:
        problems.append(f"{name}: unknown states {unknown} ignored (expected {STATES})")
    vals = {s: float(p[s]) if _finite(p.get(s)) else 0.0 for s in STATES}
    if any(_finite(p.get(s)) and float(p[s]) < 0 for s in STATES):
        problems.append(f"{name}: negative probabilities set to 0")
        vals = {s: max(v, 0.0) for s, v in vals.items()}
    total = sum(vals.values())
    if total <= 0:
        problems.append(f"{name}: no usable probability, channel dropped")
        return None
    if abs(total - 1) > 0.02:
        problems.append(f"{name}: probabilities summed to {total:.2f}, renormalised")
    return {s: v / total for s, v in vals.items()}


def clean_reading(r: Reading) -> tuple[Reading, list[str]]:
    """A copy of the reading that the engine can trust, and what was fixed.

    Probabilities are clipped and renormalised (a channel with nothing usable is dropped); body values that are not
    finite or outside :data:`PLAUSIBLE` become missing, never clipped into range (a fault is not a calm person); an
    unknown self-report is dropped. Nothing is invented: a fix only removes or rescales.
    """
    problems: list[str] = []
    if not r.user_id:
        raise ValueError("a reading needs a user_id")
    if not isinstance(r.timestamp, datetime):
        raise ValueError(f"timestamp must be a datetime, got {type(r.timestamp).__name__}")
    out = Reading(r.user_id, r.timestamp, voice_features=r.voice_features)
    for c in CHANNELS:
        setattr(out, c, _clean_probs(c, r.channel(c), problems))
    for k in PHYSIO:
        v = getattr(r, k)
        if v is None:
            continue
        lo, hi = PLAUSIBLE[k]
        if not _finite(v) or not lo <= float(v) <= hi:
            problems.append(f"{k}={v!r} outside {lo}-{hi}: treated as missing")
            continue
        setattr(out, k, float(v))
    if r.self_report is not None:
        if r.self_report in STATES:
            out.self_report = r.self_report
        else:
            problems.append(f"self_report {r.self_report!r} unknown: dropped")
    if r.voice_features is not None and not all(_finite(x) for x in r.voice_features):
        problems.append("voice_features with non-finite values: dropped")
        out.voice_features = None
    return out, problems


def check_reading(r: Reading) -> list[str]:
    """What :func:`clean_reading` would fix; empty when the reading is fine as it is."""
    return clean_reading(r)[1]


def read_csv_checked(path: str | Path) -> tuple[list[Reading], list[str]]:
    """Like :func:`read_csv`, but a bad row never stops the file: each problem is reported with its line number and
    the row is cleaned (or skipped when it has no user or no valid timestamp)."""
    out, problems = [], []
    with open(path, newline="", encoding="utf-8") as f:
        for line, row in enumerate(csv.DictReader(f), start=2):
            uid, ts = (row.get("user_id") or "").strip(), (row.get("timestamp") or "").strip()
            if not uid or not ts:
                problems.append(f"line {line}: missing user_id or timestamp, skipped")
                continue
            try:
                when = datetime.fromisoformat(ts)
                raw = Reading(uid, when, face=_raw_probs(row, "face"), voice=_raw_probs(row, "voice"),
                              text=_raw_probs(row, "text"), self_report=(row.get("self_report") or "").strip() or None,
                              **{k: _num_or_nan(row, k) for k in PHYSIO})
            except ValueError as e:
                problems.append(f"line {line}: {e}, skipped")
                continue
            r, fixed = clean_reading(raw)
            problems += [f"line {line}: {p}" for p in fixed]
            out.append(r)
    zones = {r.timestamp.tzinfo is None for r in out}
    if len(zones) > 1:
        problems.append("timestamps mix local time and time zones: order within a day may be wrong")
    out.sort(key=lambda r: (r.user_id, r.timestamp.replace(tzinfo=None)))
    return out, problems


def _raw_probs(row: dict[str, str], prefix: str) -> dict[str, float] | None:
    vals = {s: (row.get(f"{prefix}_{s}") or "").strip() for s in STATES}
    if not any(vals.values()):
        return None
    return {s: _to_float(v) if v else 0.0 for s, v in vals.items()}


def _to_float(v: str) -> float:
    try:
        return float(v)
    except ValueError:
        return float("nan")


def _num_or_nan(row: dict[str, str], key: str) -> float | None:
    v = (row.get(key) or "").strip()
    return _to_float(v) if v else None


def write_csv(readings: list[Reading], path: str | Path) -> None:
    cols = ["user_id", "timestamp"] + [f"{c}_{s}" for c in CHANNELS for s in STATES] + list(PHYSIO) + ["self_report"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in readings:
            row = [r.user_id, r.timestamp.isoformat()]
            for c in CHANNELS:
                p = r.channel(c)
                row += [f"{p[s]:.4f}" if p else "" for s in STATES]
            row += ["" if getattr(r, k) is None else f"{getattr(r, k):.3f}" for k in PHYSIO]
            row.append(r.self_report or "")
            w.writerow(row)
