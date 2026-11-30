"""Figure: small steps first, a year simulated (docs/34).

    cd engine && python -m soulcal ladder --out examples/demo_out
    cd ../sim && python plot_ladder.py ../engine/examples/demo_out/ladder.json results/fig15_ladder.png
"""

from __future__ import annotations

import json
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

INK, MUTED, GRID = "#2b2925", "#6b665e", "#e6e1d8"
DESIGNS = [("all_at_once", "Every flagged programme at once", "#8E6CC0"),
           ("programmes", "Programmes, two at a time (docs/33)", "#2A78D6"),
           ("one_at_a_time", "One programme at a time", "#D07A1E"),
           ("ladder", "Small steps first (ladder)", "#1F9E89")]
LABS = ["60 days", "90 days", "120 days", "1 year"]
DAYS = [0, 1, 2, 3.4]                       # evenly spaced, with a gap before the year


def main(src: str, out: str) -> None:
    d = json.load(open(src, encoding="utf-8"))
    s = d["summary"]
    fig, axes = plt.subplots(2, 2, figsize=(13, 8.2), sharex=True)
    for col, (grp, name) in enumerate((("1", "one problem"), ("3+", "three or more problems"))):
        for row, (key, ylab) in enumerate((("gain_worst", "gain on the worst problem (SD)"),
                                           ("engaged", "still engaged (%)"))):
            ax = axes[row, col]
            for k, lab, c in DESIGNS:
                ys = [s[k][grp][x][key] * (100 if key == "engaged" else 1) for x in LABS]
                ax.plot(DAYS, ys, color=c, lw=2, marker="o", ms=8, label=lab, zorder=3)
                ax.annotate(f"{ys[-1]:.2f}" if key != "engaged" else f"{ys[-1]:.0f}%", (DAYS[-1], ys[-1]),
                            textcoords="offset points", xytext=(8, -3), fontsize=8.5, color=INK)
            ax.set_ylabel(ylab)
            if row == 0:
                ax.set_title(f"{'AB'[col]}. {name.capitalize()} (n = {s['ladder'][grp]['people']})", loc="left",
                             fontsize=11)
            ax.set_xticks(DAYS, LABS)
            ax.set_xlim(-0.3, 4.0)
            ax.spines[["top", "right"]].set_visible(False)
            ax.grid(axis="y", color=GRID, zorder=0)
    axes[1, 0].set_ylim(0, 100)
    axes[1, 1].set_ylim(0, 100)
    axes[0, 0].legend(frameon=False, fontsize=8.5, loc="lower right")
    fig.suptitle("Small steps first: a model built from published effects and stated assumptions about engagement",
                 fontsize=12, x=0.01, ha="left", color=INK)
    fig.text(0.01, 0.005, "Engaged at 1 year counts people still in the app; a finished programme leaves people with "
             "nothing to do.\nWhich design leads at 90 days for many problems depends on how much small steps carry "
             "(docs/34, sensitivity). With one problem the three programme designs coincide.", fontsize=8, color=MUTED)
    fig.tight_layout(rect=(0, 0.04, 1, 0.96))
    fig.savefig(out, dpi=150)
    print(f"wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
