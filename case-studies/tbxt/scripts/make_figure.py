#!/usr/bin/env python3
r"""
Generate the panels supported by the released TBXT data.

Requires pandas, numpy and matplotlib. No RDKit and no structures. Purchased
descriptors are withheld, so panel c shows only the available agent summaries;
the original manuscript comparison cannot be fully regenerated.

    python make_figure.py            # writes fig_case_study.{png,svg} beside this file

The canvas is built at the manuscript's exact \linewidth (assets/matterlab.cls,
letterpaper minus 2.5 cm margins = 472.03123 TeX pt), so
\includegraphics[width=\linewidth] scales it by 1.0 and every font size below is
the size that actually appears in the PDF. Re-measure with \the\linewidth and
update LW_IN if the class margins or paper size ever change.
"""
import itertools
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Manuscript \linewidth in inches: 472.03123 TeX pt / 72.27 pt per inch.
LW_IN = 472.03123 / 72.27
FIG_H = 2.55

# Point sizes as rendered in the PDF, since the figure is placed unscaled.
FS_TITLE, FS_LABEL, FS_TICK = 8.5, 7.5, 7.0
FS_ANNOT, FS_LEGEND, FS_BAR = 6.5, 6.3, 5.8

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "data")
OUT = os.path.join(HERE, "fig_case_study.png")
OUT_SVG = os.path.join(HERE, "fig_case_study.svg")

agent = pd.read_csv(os.path.join(D, "01_agent_selected_full.csv"))
human = pd.read_csv(os.path.join(D, "02_human_purchased_blinded.csv"))
ref = pd.read_csv(os.path.join(D, "03_published_reference.csv"))
cross = pd.read_csv(os.path.join(D, "04_crossset_similarity.csv"))
reps  = pd.read_csv(os.path.join(D, "06_conventional_representatives.csv"))

NAVY, TEAL, TEAL_D = "#0B2545", "#00A6A6", "#028090"
GREY, EDGE, LINE, PLUM = "#9DB4C0", "#3A5068", "#D8E2E8", "#7B5AA6"
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Roboto Condensed", "Roboto", "Arial Narrow", "DejaVu Sans"],
    "text.color": NAVY, "axes.labelcolor": NAVY,
    "xtick.color": NAVY, "ytick.color": NAVY, "axes.edgecolor": EDGE,
    "font.size": FS_TICK,
    "xtick.labelsize": FS_TICK, "ytick.labelsize": FS_TICK,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.major.size": 2.5, "ytick.major.size": 2.5,
})

A, H, P = agent.vina_7zkf.values, human.vina_7zkf.values, ref.vina_7zkf.values


def mannwhitney_p(x, y):
    U = sum(1 for a, b in itertools.product(x, y) if a < b) \
        + 0.5 * sum(1 for a, b in itertools.product(x, y) if a == b)
    n1, n2 = len(x), len(y)
    z = (U - n1 * n2 / 2) / math.sqrt(n1 * n2 * (n1 + n2 + 1) / 12)
    return 2 * (1 - 0.5 * (1 + math.erf(abs(z) / math.sqrt(2))))


# No figure title, subtitle or footnotes: all of that prose lives in the
# manuscript caption instead, so the canvas is panels only.
fig = plt.figure(figsize=(LW_IN, FIG_H), dpi=600)
fig.patch.set_facecolor("white")
# Panel c is wider: it has no y-axis label, and its grouped bars plus value
# labels are what runs out of room first at this width.
PH, PY = 0.775, 0.150
PX = (0.066, 0.392, 0.714)
PWS = (0.242, 0.242, 0.278)
rng = np.random.default_rng(7)

# ---- a: docking
ax = fig.add_axes([PX[0], PY, PWS[0], PH])
data, cols = [A, H, P], [PLUM, TEAL, GREY]
bp = ax.boxplot(data, widths=0.5, patch_artist=True,
                medianprops=dict(color=NAVY, lw=1.3),
                whiskerprops=dict(color=EDGE, lw=0.6), capprops=dict(color=EDGE, lw=0.6),
                flierprops=dict(marker="", markersize=0))
for patch, c in zip(bp["boxes"], cols):
    patch.set_facecolor(c); patch.set_alpha(0.35); patch.set_edgecolor(EDGE)
for i, (d, c) in enumerate(zip(data, cols)):
    ax.scatter(np.full(len(d), i + 1) + rng.uniform(-0.13, 0.13, len(d)), d,
               s=6.5, color=c, edgecolor="white", linewidth=0.3, zorder=3, alpha=0.95)
ax.set_xticks([1, 2, 3])
ax.set_xticklabels(["Fármaco", "Purchased", "Paper"], fontsize=FS_TICK)
ax.set_ylabel("Vina best, 7ZKF (kcal/mol)", fontsize=FS_LABEL, fontweight="bold")
ax.invert_yaxis(); ax.grid(axis="y", ls="--", alpha=0.3); ax.set_axisbelow(True)
ax.set_title("a   Docking, common protocol", fontsize=FS_TITLE,
             fontweight="bold", color=NAVY, loc="left", pad=5)

# ---- b: Boltz-2 on the conventional scale
# All three panels describe the same two cohorts: the 34 agent-selected compounds
# and the 39 purchased compounds with retrievable structures (file 02). Eight of
# the 39 Boltz-2 values were scored later than the rest and are not strictly
# calibrated against them; see the README section on the two runs.
# The 37 cluster representatives (file 06) are the pre-purchase cohort and remain
# available as `reps` if that comparison is wanted instead.
ax = fig.add_axes([PX[1], PY, PWS[1], PH])
de = agent.boltz_pIC50_conventional.dropna().values
dh = human.boltz_pIC50_conventional.dropna().values
for i, (d, c) in enumerate([(de, PLUM), (dh, TEAL)]):
    ax.scatter(np.full(len(d), i) + rng.uniform(-0.11, 0.11, len(d)), d,
               s=7.0, color=c, edgecolor="white", linewidth=0.3, alpha=0.95)
    ax.plot([i - 0.22, i + 0.22], [np.median(d)] * 2, color=NAVY, lw=1.7, zorder=4)
    ax.text(i, np.median(d) + 0.11, f"median {np.median(d):.2f}", ha="center",
            fontsize=FS_ANNOT, color=NAVY, fontweight="bold")
ax.set_xticks([0, 1])
ax.set_xticklabels([f"Fármaco\nn={len(de)}", f"Purchased\nn={len(dh)}"], fontsize=FS_TICK)
ax.set_xlim(-0.55, 1.55)
ax.set_ylabel("Boltz-2 predicted pIC50", fontsize=FS_LABEL, fontweight="bold")
ax.grid(axis="y", ls="--", alpha=0.3); ax.set_axisbelow(True)
ax.set_title("b   Boltz-2 potency", fontsize=FS_TITLE,
             fontweight="bold", color=NAVY, loc="left", pad=5)

# ---- c: drug-likeness
ax = fig.add_axes([PX[2], PY, PWS[2], PH])
metrics = ["QED", "Ro5\nviol.", "clogP", "MW/100"]
ev = [agent.QED.mean(), agent.Ro5_violations.mean(), agent.clogP.mean(), agent.MW.mean() / 100]
human_descriptors_available = all(col in human for col in ("QED", "Ro5_violations", "clogP", "MW"))
ov = ([human.QED.mean(), human.Ro5_violations.mean(), human.clogP.mean(), human.MW.mean() / 100]
      if human_descriptors_available else [])
x = np.arange(len(metrics)); w = 0.46
agent_x = x - w / 2 if human_descriptors_available else x
ax.bar(agent_x, ev, w, color=PLUM, label=f"Fármaco (n={len(agent)})", edgecolor=EDGE, lw=0.4)
for xi, value in zip(agent_x, ev):
    ax.text(xi, value + 0.05, f"{value:.2f}", ha="center", fontsize=FS_BAR, color=PLUM, fontweight="bold")
if human_descriptors_available:
    ax.bar(x + w / 2, ov, w, color=TEAL, label=f"Purchased (n={len(human)})", edgecolor=EDGE, lw=0.4)
    for xi, value in zip(x + w / 2, ov):
        ax.text(xi, value + 0.05, f"{value:.2f}", ha="center", fontsize=FS_BAR, color=TEAL_D, fontweight="bold")
else:
    ax.text(0.5, 0.95, "Purchased descriptors withheld", transform=ax.transAxes,
            ha="center", va="top", fontsize=FS_ANNOT, color=EDGE)
ax.set_xticks(x); ax.set_xticklabels(metrics, fontsize=FS_TICK)
ax.legend(frameon=False, fontsize=FS_LEGEND,
          loc="upper right" if human_descriptors_available else "upper left",
          bbox_to_anchor=(1, 1) if human_descriptors_available else (0, 0.86), handlelength=1.2,
          handletextpad=0.5, borderaxespad=0.2, labelspacing=0.3)
ax.grid(axis="y", ls="--", alpha=0.3); ax.set_axisbelow(True)
ax.set_ylim(0, max(ev + ov) * 1.30)
ax.set_title("c   Drug-likeness", fontsize=FS_TITLE,
             fontweight="bold", color=NAVY, loc="left", pad=5)

p = mannwhitney_p(A, H)

fig.savefig(OUT, dpi=600, facecolor="white")
fig.savefig(OUT_SVG, facecolor="white")
plt.close(fig)
print(f"WROTE {OUT}")
print(f"WROTE {OUT_SVG}")
if not human_descriptors_available:
    print("Purchased descriptors are withheld; panel c shows agent summaries only.")
print("For the caption (no longer drawn in the figure):")
print(f"  Mann-Whitney p     = {p:.2f}  (manuscript reports 0.26)")
print(f"  max cross-set Tani = {cross.max_tanimoto_to_human.max():.2f}")
print(f"  medians pIC50      = {np.median(de):.2f} agent / {np.median(dh):.2f} purchased")
