#!/usr/bin/env python3
"""Plot screening and Boltz-2 results for the newly generated AmpC candidates."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path(__file__).resolve().parents[1]
ANALYSIS = (ROOT / "analysis" if (ROOT / "analysis").is_dir() else
            ROOT.parent / "farmaco-artifacts" / "case-studies" / "ampc" / "analysis")
OUT = ROOT / ("figures" if (ROOT / "analysis").is_dir() else "figs") / "ampc_case_study.png"
# Measured with the manuscript class: letter paper minus two 2.5 cm margins.
TEXT_WIDTH_TEX_PT = 472.03123
WIDTH_INCHES = TEXT_WIDTH_TEX_PT / 72.27

INK = "#000000"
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
                         "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "path",
                         "svg.hashsalt": "ampc-generated-candidates"})
    summaries = {r["generator"]: r for r in read("generation_summary.csv")}
    candidates = {r["ligand_id"]: r for r in read("generated_candidates.csv")}
    affinities = read("boltz2_affinity.csv")
    generators = ("MolMIM", "GenMol", "PocketXMol", "PrexSyn")
    colors = {"MolMIM": "#486581", "PocketXMol": "#d18b26", "PrexSyn": "#27866f"}
    markers = {"MolMIM": "o", "PocketXMol": "s", "PrexSyn": "^"}
    criteria = ("alert_clean", "property_window", "logS_ge_minus4",
                "hERG_lt_0p5", "DILI_lt_0p75", "AMES_lt_0p5")
    # Counts come from unrounded database predictions, not rounded candidate CSV values.
    counts = [[int(summaries[g][k]) for k in criteria] for g in generators]
    totals = [int(summaries[g]["generated"]) for g in generators]
    for g, total in zip(generators, totals):
        members = [r for r in candidates.values() if r["generator"] == g]
        if len(members) != total:
            raise ValueError(f"Candidate count differs from generation summary for {g}")
    shortlisted = {k for k, v in candidates.items() if v["boltz2_shortlist"] == "1"}
    if {r["ligand"] for r in affinities} != shortlisted or len(affinities) != len(shortlisted):
        raise ValueError("Affinity results must cover the exact generated shortlist once")
    fractions = [[100 * n / total for n in row] for row, total in zip(counts, totals)]

    fig = plt.figure(figsize=(WIDTH_INCHES, 3.0))
    ax0 = fig.add_axes([0.145, 0.36, 0.365, 0.49])
    ax1 = fig.add_axes([0.645, 0.30, 0.335, 0.55])

    cmap = LinearSegmentedColormap.from_list("screen", ["#ffffff", GRID, "#829ab1"])
    heatmap = ax0.pcolormesh(fractions, vmin=0, vmax=100, cmap=cmap,
                            edgecolors="white", linewidth=0.7)
    ax0.invert_yaxis()
    for i, row in enumerate(counts):
        for j, count in enumerate(row):
            ax0.text(j + .5, i + .5, str(count), ha="center", va="center", fontsize=7,
                     color=INK)
    ax0.set_yticks([i + .5 for i in range(4)], [f"{g}\n(n = {n})" for g, n in zip(generators, totals)], fontsize=6.5)
    ax0.set_xticks([i + .5 for i in range(6)], ["alert\nscreen", "property\nwindow", "logS\n≥ −4",
                             "hERG\n< 0.5", "DILI\n< 0.75", "Ames\n< 0.5"], fontsize=6)
    ax0.tick_params(axis="both", length=0, pad=5, colors=INK)
    ax0.spines[:].set_visible(False)
    ax0.set_title("a  generated-candidate screening", loc="left", fontweight="bold", fontsize=7.5, pad=12, color=INK)
    cax = fig.add_axes([0.21, 0.135, 0.235, 0.025])
    bar = fig.colorbar(heatmap, cax=cax, orientation="horizontal", ticks=[0, 50, 100])
    bar.solids.set_rasterized(False)
    bar.set_label("within-set percentage (%)", fontsize=6.5, color=INK, labelpad=3)
    bar.ax.tick_params(labelsize=6, colors=INK, length=2)
    bar.outline.set_visible(False)

    # Use the manuscript's converted affinity scale directly from the raw output.
    offsets = {"1718": (0, 7), "1721": (-5, 7), "1663": (-3, 7),
               "1572": (0, -12), "1527": (0, 7), "1522": (0, 7),
               "1543": (0, -12), "1568": (0, 7), "1664": (0, -12), "1582": (0, 7)}
    for row in affinities:
        lid = row["ligand"]
        if row["smiles"] != candidates[lid]["smiles"]:
            raise ValueError(f"Shortlist identity mismatch for {lid}")
        score = 6 - float(row["affinity_pred_value"])
        if abs(score - float(row["pic50_6_minus_value"])) > 0.000051:
            raise ValueError(f"Inconsistent converted affinity score for {lid}")
        generator = candidates[lid]["generator"]
        x, y = score, float(row["binder_probability"])
        ax1.scatter(x, y, s=27, color=colors[generator], marker=markers[generator],
                    edgecolor=INK, linewidth=0.5, zorder=3)
        ax1.annotate(lid, (x, y), textcoords="offset points", xytext=offsets[lid],
                     ha="center", fontsize=6, color=INK)
    ax1.set_xlim(3.5, 5.7)
    ax1.set_ylim(0.1, 0.48)
    ax1.set_xticks([3.5, 4, 4.5, 5, 5.5])
    ax1.set_yticks([0.1, 0.2, 0.3, 0.4])
    ax1.set_xlabel("Boltz-2 converted affinity score", color=INK)
    ax1.set_ylabel("predicted binding probability", color=INK)
    ax1.set_title("b  ten-compound shortlist", loc="left", fontweight="bold", fontsize=7.5, pad=12, color=INK)
    ax1.spines[["top", "right"]].set_visible(False)
    for spine in ax1.spines.values():
        spine.set_color(INK)
    ax1.tick_params(colors=INK)
    ax1.grid(color=GRID, linewidth=0.5)
    ax1.set_axisbelow(True)
    for g in ("MolMIM", "PocketXMol", "PrexSyn"):
        ax1.scatter([], [], s=22, color=colors[g], marker=markers[g],
                    edgecolor=INK, linewidth=0.5, label=g)
    ax1.legend(frameon=False, fontsize=6, loc="upper center", bbox_to_anchor=(0.5, -0.30),
               ncol=3, handletextpad=0.3, columnspacing=0.65, labelcolor=INK)

    OUT.parent.mkdir(exist_ok=True)
    # Do not use bbox_inches="tight": preserve the exact physical canvas width.
    for suffix in (".png", ".svg", ".pdf"):
        path = OUT.with_suffix(suffix)
        metadata = {"Date": None} if suffix == ".svg" else (
            {"CreationDate": None, "ModDate": None} if suffix == ".pdf" else None)
        fig.savefig(path, dpi=600, metadata=metadata)
        if suffix == ".svg":
            path.write_text("\n".join(line.rstrip() for line in path.read_text().splitlines()) + "\n")
        print(f"wrote {path}")
    print(f"Canvas: {WIDTH_INCHES:.8f} in / {WIDTH_INCHES * 25.4:.5f} mm wide")
    plt.close(fig)


if __name__ == "__main__":
    main()
