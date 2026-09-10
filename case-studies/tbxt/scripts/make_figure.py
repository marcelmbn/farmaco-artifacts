#!/usr/bin/env python3
"""
Regenerate the manuscript figure (panels a-c) from the shared data alone.

Requires pandas, numpy and matplotlib. No RDKit and no structures: every
structure-derived quantity was pre-computed into the CSVs, so the figure builds
identically for the blinded and the open set.

    python make_figure.py            # writes fig_case_study.png beside this file
"""
import itertools
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "data")
OUT = os.path.join(HERE, "fig_case_study.png")

agent = pd.read_csv(os.path.join(D, "01_agent_selected_full.csv"))
human = pd.read_csv(os.path.join(D, "02_human_purchased_blinded.csv"))
ref = pd.read_csv(os.path.join(D, "03_published_reference.csv"))
cross = pd.read_csv(os.path.join(D, "04_crossset_similarity.csv"))
reps  = pd.read_csv(os.path.join(D, "06_conventional_representatives.csv"))

NAVY, TEAL, TEAL_D = "#0B2545", "#00A6A6", "#028090"
GREY, EDGE, LINE, PLUM = "#9DB4C0", "#3A5068", "#D8E2E8", "#7B5AA6"
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica Neue", "Arial", "DejaVu Sans"],
    "text.color": NAVY, "axes.labelcolor": NAVY,
    "xtick.color": NAVY, "ytick.color": NAVY, "axes.edgecolor": EDGE,
})

A, H, P = agent.vina_7zkf.values, human.vina_7zkf.values, ref.vina_7zkf.values


def mannwhitney_p(x, y):
    U = sum(1 for a, b in itertools.product(x, y) if a < b) \
        + 0.5 * sum(1 for a, b in itertools.product(x, y) if a == b)
    n1, n2 = len(x), len(y)
    z = (U - n1 * n2 / 2) / math.sqrt(n1 * n2 * (n1 + n2 + 1) / 12)
    return 2 * (1 - 0.5 * (1 + math.erf(abs(z) / math.sqrt(2))))


fig = plt.figure(figsize=(13.4, 5.0), dpi=200)
fig.patch.set_facecolor("white")
fig.text(0.035, 0.955, "El Agente Fármaco vs the conventional methodology",
         fontsize=17, fontweight="bold", color=NAVY, va="center")
fig.text(0.035, 0.912,
         "Same target, same pocket A', two independent pipelines · "
         "conventional side = the compounds actually purchased",
         fontsize=10.5, color=EDGE, va="center")
PW, PH, PY = 0.257, 0.615, 0.185
rng = np.random.default_rng(7)

# ---- a: docking
ax = fig.add_axes([0.050, PY, PW, PH])
data, cols = [A, H, P], [PLUM, TEAL, GREY]
bp = ax.boxplot(data, widths=0.5, patch_artist=True,
                medianprops=dict(color=NAVY, lw=2),
                whiskerprops=dict(color=EDGE), capprops=dict(color=EDGE),
                flierprops=dict(marker="", markersize=0))
for patch, c in zip(bp["boxes"], cols):
    patch.set_facecolor(c); patch.set_alpha(0.35); patch.set_edgecolor(EDGE)
for i, (d, c) in enumerate(zip(data, cols)):
    ax.scatter(np.full(len(d), i + 1) + rng.uniform(-0.13, 0.13, len(d)), d,
               s=24, color=c, edgecolor="white", linewidth=0.5, zorder=3, alpha=0.95)
ax.set_xticks([1, 2, 3])
ax.set_xticklabels(["El Agente", "Purchased", "Paper"], fontsize=9.5)
ax.set_ylabel("Vina best, 7ZKF (kcal/mol)", fontsize=10, fontweight="bold")
ax.invert_yaxis(); ax.grid(axis="y", ls="--", alpha=0.3); ax.set_axisbelow(True)
ax.set_title("a   Docking, one identical protocol", fontsize=12,
             fontweight="bold", color=NAVY, loc="left", pad=8)

# ---- b: Boltz-2 on the conventional scale
# All three panels describe the same two cohorts: the 34 agent-selected compounds
# and the 39 purchased compounds with retrievable structures (file 02). Eight of
# the 39 Boltz-2 values were scored later than the rest and are not strictly
# calibrated against them; see the README section on the two runs.
# The 37 cluster representatives (file 06) are the pre-purchase cohort and remain
# available as `reps` if that comparison is wanted instead.
ax = fig.add_axes([0.385, PY, PW, PH])
de = agent.boltz_pIC50_conventional.dropna().values
dh = human.boltz_pIC50_conventional.dropna().values
for i, (d, c) in enumerate([(de, PLUM), (dh, TEAL)]):
    ax.scatter(np.full(len(d), i) + rng.uniform(-0.11, 0.11, len(d)), d,
               s=26, color=c, edgecolor="white", linewidth=0.5, alpha=0.95)
    ax.plot([i - 0.22, i + 0.22], [np.median(d)] * 2, color=NAVY, lw=2.6, zorder=4)
    ax.text(i, np.median(d) + 0.13, f"median {np.median(d):.2f}", ha="center",
            fontsize=9, color=NAVY, fontweight="bold")
ax.set_xticks([0, 1])
ax.set_xticklabels([f"El Agente\nn={len(de)}", f"Purchased\nn={len(dh)}"], fontsize=9.5)
ax.set_xlim(-0.55, 1.55)
ax.set_ylabel("Boltz-2 predicted pIC50", fontsize=10, fontweight="bold")
ax.grid(axis="y", ls="--", alpha=0.3); ax.set_axisbelow(True)
ax.set_title("b   Boltz-2 potency, conventional scale", fontsize=12,
             fontweight="bold", color=NAVY, loc="left", pad=8)

# ---- c: drug-likeness
ax = fig.add_axes([0.720, PY, PW, PH])
metrics = ["QED\n(higher better)", "Ro5\nviolations", "mean clogP", "MW / 100"]
ev = [agent.QED.mean(), agent.Ro5_violations.mean(), agent.clogP.mean(), agent.MW.mean() / 100]
ov = [human.QED.mean(), human.Ro5_violations.mean(), human.clogP.mean(), human.MW.mean() / 100]
x = np.arange(len(metrics)); w = 0.36
ax.bar(x - w / 2, ev, w, color=PLUM, label=f"El Agente (n={len(agent)})", edgecolor=EDGE, lw=0.6)
ax.bar(x + w / 2, ov, w, color=TEAL, label=f"Purchased (n={len(human)})", edgecolor=EDGE, lw=0.6)
for xi, (a, b) in enumerate(zip(ev, ov)):
    ax.text(xi - w / 2, a + 0.06, f"{a:.2f}", ha="center", fontsize=8.5, color=PLUM, fontweight="bold")
    ax.text(xi + w / 2, b + 0.06, f"{b:.2f}", ha="center", fontsize=8.5, color=TEAL_D, fontweight="bold")
ax.set_xticks(x); ax.set_xticklabels(metrics, fontsize=9)
ax.legend(frameon=False, fontsize=8.8, loc="upper right")
ax.grid(axis="y", ls="--", alpha=0.3); ax.set_axisbelow(True)
ax.set_ylim(0, max(ev + ov) * 1.30)
ax.set_title("c   Drug-likeness of the selected sets", fontsize=12,
             fontweight="bold", color=NAVY, loc="left", pad=8)

p = mannwhitney_p(A, H)
fig.text(0.035, 0.077,
         f"Agent and purchased sets are statistically indistinguishable "
         f"(two-sided Mann–Whitney U, p = {p:.2f}). Max cross-set Tanimoto "
         f"{cross.max_tanimoto_to_human.max():.2f}; no shared molecules.",
         fontsize=9.6, color=NAVY, fontweight="bold")
fig.text(0.035, 0.035,
         "Neither campaign set has experimental data. The five published ligands in panel a "
         "have reported SPR affinities. Docking is a ranking aid, not affinity.",
         fontsize=9, color=GREY)

fig.savefig(OUT, dpi=200, facecolor="white")
plt.close(fig)
print(f"WROTE {OUT}")
print(f"  Mann-Whitney p = {p:.2f}  (manuscript reports 0.26)")
