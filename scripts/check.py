"""Run the three pytest suites and ruff, print a summary table, exit non-zero on any failure.

Usage:
    python scripts/check.py           # engine, sim, realvoice, ruff
    python scripts/check.py --fast    # skip realvoice (its tests take ~5 minutes)

Stdlib only. Each suite runs from its own directory, as the repo expects.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


@dataclass
class Check:
    name: str
    cwd: Path
    argv: list[str]
    slow: bool = False


CHECKS = [
    Check("engine pytest", ROOT / "engine", [sys.executable, "-m", "pytest", "-q"]),
    Check("sim pytest", ROOT / "sim", [sys.executable, "-m", "pytest", "-q"]),
    Check("realvoice pytest", ROOT / "realvoice", [sys.executable, "-m", "pytest", "-q"], slow=True),
    Check("ruff check", ROOT, [sys.executable, "-m", "ruff", "check", "."]),
]


def run(check: Check) -> tuple[bool, float, str]:
    start = time.monotonic()
    try:
        proc = subprocess.run(
            check.argv,
            cwd=check.cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        output = (proc.stdout or "") + (proc.stderr or "")
        ok = proc.returncode == 0
    except OSError as exc:  # interpreter or module missing
        output = f"could not start: {exc}"
        ok = False
    return ok, time.monotonic() - start, output


def print_table(rows: list[tuple[str, str, str]]) -> None:
    headers = ("check", "status", "time")
    widths = [max(len(headers[i]), *(len(r[i]) for r in rows)) for i in range(3)]
    line = "+" + "+".join("-" * (w + 2) for w in widths) + "+"

    def fmt(cells: tuple[str, str, str]) -> str:
        return "| " + " | ".join(c.ljust(w) for c, w in zip(cells, widths)) + " |"

    print(line)
    print(fmt(headers))
    print(line)
    for row in rows:
        print(fmt(row))
    print(line)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--fast", action="store_true", help="skip the realvoice suite")
    args = parser.parse_args()

    selected = [c for c in CHECKS if not (args.fast and c.slow)]
    rows: list[tuple[str, str, str]] = []
    failures: list[tuple[str, str]] = []

    for check in selected:
        print(f"running {check.name} ...", flush=True)
        ok, seconds, output = run(check)
        rows.append((check.name, "PASS" if ok else "FAIL", f"{seconds:.1f}s"))
        if not ok:
            failures.append((check.name, output))

    if args.fast:
        rows.append(("realvoice pytest", "SKIPPED (--fast)", "-"))

    print()
    print_table(rows)

    for name, output in failures:
        print(f"\n===== output of failed check: {name} =====")
        lines = output.rstrip().splitlines()
        print("\n".join(lines[-80:]))

    if failures:
        print(f"\n{len(failures)} check(s) failed.")
        return 1
    print("\nAll checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
