"""Figure: what the body can say, and one tap, many answers (docs/35, docs/36).

    cd engine && python -m soulcal body --out examples/demo_out && python -m soulcal asking --out examples/demo_out
    cd ../sim && python plot_body_and_asking.py ../engine/examples/demo_out results/fig16_body_and_asking.png
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

INK, MUTED, GRID = "#2b2925", "#6b665e", "#e6e1d8"
C = {"act": "#2A78D6", "val": "#D07A1E", "acc": "#1F9E89"}


def main(src: str, out: str) -> None:
    body = json.loads((Path(src) / "body.json").read_text(encoding="utf-8"))["summary"]
    ask = json.loads((Path(src) / "asking.json").read_text(encoding="utf-8"))["summary"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 5.2))
    days = [3, 7, 14, 28]
    for key, lab in (("act", "high or low activation"), ("val", "pleasant or not"), ("acc", "which of four states")):
        ys = [body[f"both|{d}|all"][key] for d in days]
        a.plot(range(4), ys, color=C[key], lw=2, marker="o", ms=8, label=lab, zorder=3)
        a.annotate(f"{ys[-1]:.2f}", (3, ys[-1]), textcoords="offset points", xytext=(8, -3), fontsize=9, color=INK)
    a.axhline(0.5, color=MUTED, lw=1, ls=":")
    a.text(0.02, 0.505, "a coin, for the two yes/no readings", fontsize=8, color=MUTED)
    a.set_xticks(range(4), [f"{d} days" for d in days])
    a.set_ylim(0.4, 0.9)
    a.set_ylabel("share of moments read right")
    a.set_title("A. From the body alone, after the person's own answers", loc="left", fontsize=11)
    a.legend(frameon=False, fontsize=9, loc="lower right")
    hows = [("words", "Separate questions"), ("pictures", "Pictures for the moment"), ("one_tap", "One tap, many answers")]
    secs = [ask[h]["seconds_week"] for h, _ in hows]
    x = range(3)
    b.bar(list(x), secs, width=0.55, color="#8E6CC0", zorder=3)
    for i, (h, _) in enumerate(hows):
        b.text(i, secs[i] + 3, f"{secs[i]:.0f} s", ha="center", fontsize=10, color=INK)
    b.set_xticks(list(x), [f"{lab}\n{ask[h]['labels_week']:.1f} moments labelled\ncheck: {ask[h]['check_items']:.1f} items"
                           for h, lab in hows], fontsize=8.5)
    b.set_ylabel("seconds a week the person spends")
    b.set_title("B. Asking: the same things learnt, three ways", loc="left", fontsize=11)
    b.grid(axis="y", color=GRID, zorder=0)
    for ax in (a, b):
        ax.spines[["top", "right"]].set_visible(False)
    a.grid(axis="y", color=GRID, zorder=0)
    fig.suptitle("Synthetic people built from published findings; not evidence about real people", fontsize=10,
                 x=0.01, ha="left", color=MUTED)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(out, dpi=150)
    print(f"wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
