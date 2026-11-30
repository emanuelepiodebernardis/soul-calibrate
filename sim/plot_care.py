"""Figure: two layers of care, six designs over 12 weeks (docs/33).

    cd engine && python -m soulcal care --out examples/demo_out
    cd ../sim && python plot_care.py ../engine/examples/demo_out/care.json results/fig14_care.png
"""

from __future__ import annotations

import json
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

INK, MUTED, GRID = "#2b2925", "#6b665e", "#e6e1d8"
DESIGNS = [("layer1", "Layer 1 only", "#9a958c"), ("generic", "One generic programme", "#D07A1E"),
           ("all_at_once", "Every flagged programme at once", "#8E6CC0"),
           ("planner", "Graph planner (max 2)", "#2A78D6"),
           ("planner_reading", "Planner + what the reading suggests", "#1F9E89")]


def main(src: str, out: str) -> None:
    d = json.load(open(src, encoding="utf-8"))
    s, abl = d["summary"], d["ablation"]
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.0), gridspec_kw={"width_ratios": [1.35, 1]})
    ax = axes[0]
    groups = ["1", "2", "3+"]
    w = 0.16
    for j, (k, name, col) in enumerate(DESIGNS):
        if k == "layer1":
            ys = [s[k]["gain_worst"]] * 3          # Layer 1 is not split by flags; same light offer for all
        else:
            ys = [s[k]["by_problems"][g]["gain_worst"] for g in groups]
        xs = [i + (j - 2) * w for i in range(3)]
        ax.bar(xs, ys, width=w - 0.02, color=col, label=name, zorder=3)
        for x, y in zip(xs, ys):
            ax.text(x, y + 0.012, f"{y:.2f}", ha="center", fontsize=7.5, color=INK)
    ax.set_xticks(range(3), ["one problem", "two problems", "three or more"])
    ax.set_ylabel("gain on the worst problem (SD, vs nothing)")
    ax.set_title("A. Gain after 12 weeks, by how many problems a person has", loc="left", fontsize=11)
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    ax2 = axes[1]
    pts = [("all_at_once", "all at once", "#8E6CC0"), ("planner_max3", "planner, max 3", "#6FA3E0"),
           ("planner", "planner, max 2", "#2A78D6"), ("planner_max1", "planner, one at a time", "#0F4C9A")]
    for k, lab, col in pts:
        tp = abl[k]["three_plus"]
        ax2.scatter(tp["minutes_week"], tp["dropout"] * 100, s=90, color=col, zorder=3)
        ax2.annotate(f"{lab}\ngain, all problems {tp['gain_problems']:.2f}", (tp["minutes_week"], tp["dropout"] * 100),
                     textcoords="offset points", xytext=(8, -4), fontsize=8.5, color=INK)
    ax2.set_xlabel("minutes a week asked of the person")
    ax2.set_ylabel("drop out within 12 weeks (%)")
    ax2.set_title("B. Three or more problems: burden and drop-out", loc="left", fontsize=11)
    ax2.set_xlim(30, 62)
    for a_ in axes:
        a_.spines[["top", "right"]].set_visible(False)
        a_.grid(axis="y", color=GRID, zorder=0)
    fig.suptitle("Two layers of care: a model built from published effect sizes (conservative assumptions), "
                 f"{s['planner']['people_layer2']} people with at least one problem who flagged something",
                 x=0.01, ha="left", fontsize=12)
    fig.tight_layout()
    fig.savefig(out, dpi=160)


if __name__ == "__main__":
    main(*sys.argv[1:3])
