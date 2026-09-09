#!/usr/bin/env python3
"""Create the PGK2 case-study summary figure from normalized results."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "analysis" / "pgk2_candidates.csv"
OUT = ROOT / "figures" / "pgk2_case_study.png"


def truth(value: str) -> bool:
    return value.lower() == "true"


def main() -> None:
    with CSV_PATH.open() as handle:
        rows = [row for row in csv.DictReader(handle) if row["included_in_stage2"] == "True"]

    palette = {"advance": "#27866f", "rescue": "#d18b26", "drop": "#a54b4b"}
    fig, (ax0, ax1) = plt.subplots(
        1, 2, figsize=(11.2, 4.7), gridspec_kw={"width_ratios": [0.72, 1.55]}
    )

    stages = ["Requested", "Persisted", "Recorded\nfilter", "Stage 2\nset", "TYR242\nretained"]
    counts = [25, 24, 17, 13, 6]
    colors = ["#334e68", "#486581", "#627d98", "#829ab1", "#27866f"]
    ax0.barh(stages[::-1], counts[::-1], color=colors[::-1], height=0.68)
    for index, value in enumerate(counts[::-1]):
        ax0.text(value + 0.45, index, str(value), va="center", fontsize=10)
    ax0.set_xlim(0, 27)
    ax0.set_xlabel("Molecules")
    ax0.set_title("a  Recorded workflow", loc="left", fontweight="bold")
    ax0.spines[["top", "right", "left"]].set_visible(False)
    ax0.tick_params(axis="y", length=0)
    ax0.grid(axis="x", color="#d9e2ec", linewidth=0.7)
    ax0.set_axisbelow(True)
    ax0.annotate(
        "11 meet literal\nstrict cutoffs",
        xy=(11, 2),
        xytext=(7.0, 1.45),
        arrowprops={"arrowstyle": "->", "color": "#7b341e", "lw": 1.1},
        fontsize=8.5,
        color="#7b341e",
        ha="center",
    )

    ordered = sorted(rows, key=lambda row: float(row["delta_predicted_pic50_pgk2_minus_pgk1"]))
    for y, row in enumerate(ordered):
        delta = float(row["delta_predicted_pic50_pgk2_minus_pgk1"])
        label = row["triage_label_from_supplied_report"]
        retained = truth(row["stage2_pgk2_tyr242_retained"])
        ax1.scatter(
            delta,
            y,
            s=92,
            facecolor=palette[label] if retained else "white",
            edgecolor=palette[label],
            linewidth=2,
            zorder=3,
        )
    ax1.axvline(0, color="#52606d", linewidth=1, linestyle="--")
    ax1.set_yticks(range(len(ordered)), [f"Ligand {int(row['ligand_id']):02d}" for row in ordered])
    ax1.set_xlabel(r"Predicted $\Delta$pIC$_{50}$ (PGK2 $-$ PGK1)")
    ax1.set_title("b  Within-model PGK2--PGK1 comparison", loc="left", fontweight="bold")
    ax1.grid(axis="x", color="#d9e2ec", linewidth=0.7)
    ax1.set_axisbelow(True)
    ax1.spines[["top", "right"]].set_visible(False)
    legend = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor=color, markeredgecolor=color, markersize=8, label=label.title())
        for label, color in palette.items()
    ]
    legend.extend(
        [
            Line2D([0], [0], marker="o", color="none", markerfacecolor="#627d98", markeredgecolor="#627d98", markersize=8, label="TYR242 retained"),
            Line2D([0], [0], marker="o", color="none", markerfacecolor="white", markeredgecolor="#627d98", markeredgewidth=2, markersize=8, label="TYR242 not retained"),
        ]
    )
    ax1.legend(handles=legend, frameon=False, ncol=2, fontsize=8.5, loc="lower right")
    fig.suptitle("PGK2 co-crystal-pocket pilot", x=0.02, ha="left", fontsize=14, fontweight="bold")
    fig.text(
        0.02,
        0.01,
        "Filled points retain a reported PGK2 TYR242 contact after Boltz-2; action labels are agent-generated triage, not experimental validation.",
        fontsize=8.6,
        color="#52606d",
    )
    fig.subplots_adjust(left=0.09, right=0.98, top=0.86, bottom=0.19, wspace=0.35)
    fig.savefig(OUT, dpi=300, bbox_inches="tight")
    print(OUT)


if __name__ == "__main__":
    main()
