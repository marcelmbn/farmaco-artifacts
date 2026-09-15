#!/usr/bin/env python3
"""Create the AmpC case-study summary figure from the normalized analysis tables."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parents[1]
ANALYSIS = (ROOT / "analysis" if (ROOT / "analysis").is_dir() else
            ROOT.parent / "farmaco-artifacts" / "case-studies" / "ampc" / "analysis")
OUT = ROOT / ("figures" if (ROOT / "analysis").is_dir() else "figs") / "ampc_case_study.png"
# Measured with the manuscript class: letter paper minus two 2.5 cm margins.
TEXT_WIDTH_TEX_PT = 472.03123
WIDTH_INCHES = TEXT_WIDTH_TEX_PT / 72.27

INK = "#334e68"
GRID = "#d9e2ec"


def read(name):
    with (ANALYSIS / name).open() as fh:
        return list(csv.DictReader(fh))


def main():
    global ANALYSIS, OUT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--analysis", type=Path, default=ANALYSIS, help="AmpC artifact analysis directory")
    parser.add_argument("--output", type=Path, default=OUT, help="Output stem (PNG, SVG and PDF are written)")
    parser.add_argument("--font-dir", type=Path, default=Path.home() / "Library" / "Fonts",
                        help="Directory containing RobotoCondensed-Regular.ttf and RobotoCondensed-Bold.ttf")
    args = parser.parse_args()
    ANALYSIS, OUT = args.analysis, args.output
    for style in ("Regular", "Bold"):
        font_manager.fontManager.addfont(args.font_dir / f"RobotoCondensed-{style}.ttf")
    for weight in ("normal", "bold"):
        font_manager.findfont(font_manager.FontProperties(family="Roboto Condensed", weight=weight),
                              fallback_to_default=False)
    plt.rcParams.update({"font.family": "Roboto Condensed", "font.size": 7,
                         "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
                         "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
                         "xtick.major.size": 2.5, "ytick.major.size": 2.5,
                         "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "path"})
    rank_bands = [r for r in read("docking_enrichment.csv") if r["band_type"] == "global_rank"]
    fingerprints = read("interaction_fingerprints.csv")
    rmsd = {r["cocrystal_pdb"]: r for r in read("pose_rmsd.csv")} if (ANALYSIS / "pose_rmsd.csv").exists() else {}

    fig, (ax0, ax2) = plt.subplots(1, 2, figsize=(WIDTH_INCHES, 2.55),
                                   gridspec_kw={"width_ratios": [1.25, 1.0]})

    # a: retrospective enrichment by original global docking rank
    labels = [r["band"] for r in rank_bands]
    rates = [int(r["numeric_ki_hits"]) / int(r["tested"]) * 100 for r in rank_bands]
    counts = [int(r["tested"]) for r in rank_bands]
    bars = ax0.bar(range(len(labels)), rates, color="#486581", width=0.68)
    for i, (bar, n) in enumerate(zip(bars, counts)):
        ax0.text(i, bar.get_height() + 1.2, f"{rates[i]:.2f}%" if n == 80 else f"{rates[i]:.1f}%", ha="center", fontsize=6.5, color=INK)
        ax0.text(i, -3.6, f"n={n}", ha="center", fontsize=6, color="#829ab1")
    ax0.set_xticks(range(len(labels)))
    ax0.set_xticklabels(labels, rotation=30, ha="right", fontsize=6.5)
    ax0.set_ylabel("Hit rate (%)")
    ax0.set_xlabel("Original global docking rank")
    ax0.set_ylim(-6, 58)
    ax0.set_title("a  Rank-dependent enrichment", loc="left", fontweight="bold", fontsize=7.5)
    ax0.spines[["top", "right"]].set_visible(False)
    ax0.grid(axis="y", color=GRID, linewidth=0.5)
    ax0.set_axisbelow(True)

    # b: MCS-based pose RMSD and pooled crystal interaction overlap
    label_offset = {"9C84": (0, -22), "9C6P": (22, 5), "9DHL": (-30, -16), "9C81": (-3, -23)}
    for row in fingerprints:
        pdb = row["cocrystal_pdb"]
        if pdb not in rmsd:
            continue
        x = float(rmsd[pdb]["rank1_rmsd_angstrom"])
        y = float(row["interaction_type_jaccard"])
        ki = float(row["ki_um"])
        potent = ki < 10
        ax2.scatter(x, y, s=38, color="#27866f" if potent else "#a54b4b",
                    edgecolor="white", linewidth=0.6, zorder=3)
        ax2.annotate(f"{pdb}\nKi {ki:.3g} µM", (x, y), textcoords="offset points",
                     xytext=label_offset[pdb], ha="center", fontsize=6.5, color=INK)
    ax2.axvline(2.0, color="#7b341e", linestyle="--", linewidth=0.5)
    ax2.text(2.08, 0.60, "2 Å", fontsize=6.5, color="#7b341e")
    ax2.set_xlim(0, 6.6)
    ax2.set_ylim(0.10, 0.68)
    ax2.set_xlabel("Rank-1 MCS RMSD (Å)")
    ax2.set_ylabel("Pooled contact Jaccard")
    ax2.set_title("b  Pose and contact comparison", loc="left", fontweight="bold", fontsize=7.5)
    ax2.spines[["top", "right"]].set_visible(False)
    ax2.grid(color=GRID, linewidth=0.5)
    ax2.set_axisbelow(True)
    ax2.scatter([], [], s=24, color="#27866f", label="Ki < 10 µM")
    ax2.scatter([], [], s=24, color="#a54b4b", label="Ki > 10 µM")
    ax2.legend(frameon=False, fontsize=6.5, loc="upper right")

    fig.tight_layout(pad=0.4, w_pad=0.85)
    OUT.parent.mkdir(exist_ok=True)
    # Do not use bbox_inches="tight": preserve the exact physical canvas width.
    for suffix in (".png", ".svg", ".pdf"):
        path = OUT.with_suffix(suffix)
        fig.savefig(path, dpi=600)
        print(f"wrote {path}")
    print(f"Canvas: {WIDTH_INCHES:.8f} in / {WIDTH_INCHES * 25.4:.5f} mm wide")
    plt.close(fig)


if __name__ == "__main__":
    main()
