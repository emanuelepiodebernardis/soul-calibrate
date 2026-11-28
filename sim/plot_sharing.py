"""Figure: how much the person shares, and what they want, change how fast the reading becomes theirs.

    cd engine && python -m soulcal lenses --out examples/demo_out
    cd ../sim && python plot_sharing.py ../engine/examples/demo_out/lenses.json results/fig13_sharing.png
"""

from __future__ import annotations

import json
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

BLUE, ORANGE, INK, MUTED = "#2A78D6", "#D07A1E", "#2b2925", "#6b665e"
SHORT = {"Readings only": "readings\nonly", "A question every other day": "every\nother day",
         "One a day": "one\na day", "Open (two a day)": "open\n(two a day)"}


def main(src: str, out: str) -> None:
    sc = json.load(open(src, encoding="utf-8"))["settings"]
    fig, axes = plt.subplots(1, 2, figsize=(14, 4.8))
    goals = list(sc["goals"].items())
    levels = list(goals[0][1])
    x = list(range(len(levels)))
    for ax, key in ((axes[0], "reading_right"), (axes[1], "confusion_end")):
        ys = [[res[s]["hard"][key] for s in levels] for _, res in goals]
        for (goal, _), col, y, other in zip(goals, (BLUE, ORANGE), ys, ys[::-1]):
            ax.plot(x, y, color=col, lw=2, marker="o", ms=8, label=goal, zorder=3)
            for xi, yi, oi in zip(x, y, other):
                if abs(yi - oi) < 1e-9 and col == BLUE:
                    continue                                  # same point: label it once
                up = yi >= oi
                ax.annotate(f"{yi:.2f}", (xi, yi), textcoords="offset points", xytext=(0, 10 if up else -17),
                            ha="center", fontsize=8.5, color=INK)
        lo, hi = min(map(min, ys)), max(map(max, ys))
        ax.set_ylim(lo - (hi - lo) * 0.12, hi + (hi - lo) * 0.15)
        ax.set_xticks(x, [SHORT[s] for s in levels], fontsize=9)
    axes[0].set_title("A. Reading right in weeks 7-8", loc="left", fontsize=11)
    axes[0].set_ylabel("share of readings right")
    axes[1].set_title("B. Tense/low confusion at week 8 (lower = tells them apart)", loc="left", fontsize=11)
    axes[1].set_ylabel("chance of swapping tense and low")
    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", color="#e6e1d8", zorder=0)
        ax.set_xlabel("how much the person shares", color=MUTED)
    axes[0].legend(frameon=False, fontsize=9, loc="lower right")
    fig.suptitle(f"Sharing and goal, for the quarter of people who tell feelings apart least "
                 f"({sc['people']} real profiles, {sc['round'].lower()})", x=0.01, ha="left", fontsize=12)
    fig.tight_layout()
    fig.savefig(out, dpi=160)


if __name__ == "__main__":
    main(*sys.argv[1:3])
