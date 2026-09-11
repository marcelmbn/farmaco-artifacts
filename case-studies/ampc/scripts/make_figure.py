#!/usr/bin/env python3
"""Create the AmpC case-study summary figure from the normalized analysis tables."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
ANALYSIS = ROOT / "analysis"
OUT = ROOT / "figures" / "ampc_case_study.png"

INK = "#334e68"
GRID = "#d9e2ec"


def read(name):
    with (ANALYSIS / name).open() as fh:
        return list(csv.DictReader(fh))


def main():
    rank_bands = [r for r in read("docking_enrichment.csv") if r["band_type"] == "global_rank"]
    fingerprints = read("interaction_fingerprints.csv")
    rmsd = {r["cocrystal_pdb"]: r for r in read("pose_rmsd.csv")} if (ANALYSIS / "pose_rmsd.csv").exists() else {}
    tested = read("ampc_tested_compounds.csv")
    top50 = read("blinded_top50.csv")

    fig, (ax0, ax1, ax2) = plt.subplots(1, 3, figsize=(13.2, 4.3),
                                        gridspec_kw={"width_ratios": [1.35, 0.75, 1.05]})

    # a: retrospective enrichment by original global docking rank
    labels = [r["band"] for r in rank_bands]
    rates = [float(r["numeric_hit_rate"]) * 100 for r in rank_bands]
    counts = [int(r["tested"]) for r in rank_bands]
    bars = ax0.bar(range(len(labels)), rates, color="#486581", width=0.68)
    for i, (bar, n) in enumerate(zip(bars, counts)):
        ax0.text(i, bar.get_height() + 1.2, f"{rates[i]:.1f}%", ha="center", fontsize=8.5, color=INK)
        ax0.text(i, -3.6, f"n={n}", ha="center", fontsize=7.5, color="#829ab1")
    ax0.set_xticks(range(len(labels)))
    ax0.set_xticklabels(labels, rotation=30, ha="right", fontsize=8.5)
    ax0.set_ylabel("Numeric-Ki hit rate (%)")
    ax0.set_ylim(-6, 58)
    ax0.set_title("a  Hit rate by original global docking rank", loc="left", fontweight="bold", fontsize=10)
    ax0.spines[["top", "right"]].set_visible(False)
    ax0.grid(axis="y", color=GRID, linewidth=0.7)
    ax0.set_axisbelow(True)

    # b: blinded pre-experimental top-50 selection against the whole tested set
    all_hits = sum(1 for r in tested if r["outcome"] == "numeric") / len(tested) * 100
    sel_hits = sum(1 for r in top50 if r["outcome"] == "numeric") / len(top50) * 100
    ax1.bar([0, 1], [all_hits, sel_hits], color=["#829ab1", "#27866f"], width=0.6)
    for x, v, n in ((0, all_hits, len(tested)), (1, sel_hits, len(top50))):
        ax1.text(x, v + 1.4, f"{v:.1f}%", ha="center", fontsize=9.5, color=INK)
        ax1.text(x, -4.0, f"n={n}", ha="center", fontsize=7.5, color="#829ab1")
    ax1.set_xticks([0, 1])
    ax1.set_xticklabels(["All tested", "Blinded\ntop 50"], fontsize=8.5)
    ax1.set_ylim(-7, 62)
    ax1.set_ylabel("Numeric-Ki hit rate (%)")
    ax1.set_title("b  Blinded selection", loc="left", fontweight="bold", fontsize=10)
    ax1.spines[["top", "right"]].set_visible(False)
    ax1.grid(axis="y", color=GRID, linewidth=0.7)
    ax1.set_axisbelow(True)

    # c: activity recovery is not pose recovery
    label_offset = {"9C84": (0, -28), "9C6P": (34, 4), "9DHL": (-46, -8), "9C81": (0, -30)}
    for row in fingerprints:
        pdb = row["cocrystal_pdb"]
        if pdb not in rmsd:
            continue
        x = float(rmsd[pdb]["rank1_rmsd_angstrom"])
        y = float(row["interaction_type_jaccard"])
        ki = float(row["ki_um"])
        potent = ki < 10
        ax2.scatter(x, y, s=150, color="#27866f" if potent else "#a54b4b",
                    edgecolor="white", linewidth=1.1, zorder=3)
        ax2.annotate(f"{pdb}\nKi {ki:.3g} µM", (x, y), textcoords="offset points",
                     xytext=label_offset[pdb], ha="center", fontsize=8, color=INK)
    ax2.axvline(2.0, color="#7b341e", linestyle="--", linewidth=1.0)
    ax2.text(2.08, 0.60, "2 Å", fontsize=8, color="#7b341e")
    ax2.set_xlim(0, 6.6)
    ax2.set_ylim(0.10, 0.68)
    ax2.set_xlabel("Rank-1 docked-vs-crystal RMSD (Å)")
    ax2.set_ylabel("Interaction-fingerprint Jaccard")
    ax2.set_title("c  Pose recovery vs activity", loc="left", fontweight="bold", fontsize=10)
    ax2.spines[["top", "right"]].set_visible(False)
    ax2.grid(color=GRID, linewidth=0.7)
    ax2.set_axisbelow(True)
    ax2.scatter([], [], s=90, color="#27866f", label="Ki < 10 µM")
    ax2.scatter([], [], s=90, color="#a54b4b", label="Ki > 10 µM")
    ax2.legend(frameon=False, fontsize=8, loc="upper right")

    fig.tight_layout()
    OUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUT, dpi=300)
    fig.savefig(OUT.with_suffix(".svg"))
    print(f"wrote {OUT.relative_to(ROOT)} and {OUT.with_suffix('.svg').relative_to(ROOT)}")


if __name__ == "__main__":
    main()
