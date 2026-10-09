#!/usr/bin/env python3
"""
Regenerate the TBXT statistics supported by the released data.

Requires only pandas and numpy. Structures are NOT needed: the human set is
released blinded. Purchased-compound descriptors and scaffold assignments are
withheld; their summaries cannot be recomputed from this release.

    python reproduce_paper_numbers.py
"""
import itertools
import math
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "data")

agent = pd.read_csv(os.path.join(D, "01_agent_selected_full.csv"))
human = pd.read_csv(os.path.join(D, "02_human_purchased_blinded.csv"))
ref = pd.read_csv(os.path.join(D, "03_published_reference.csv"))
cross = pd.read_csv(os.path.join(D, "04_crossset_similarity.csv"))
within = pd.read_csv(os.path.join(D, "05_within_set_tanimoto.csv"))

A, H, P = agent.vina_7zkf.values, human.vina_7zkf.values, ref.vina_7zkf.values


def mannwhitney(x, y):
    """Two-sided Mann-Whitney U with a normal approximation (no SciPy needed)."""
    U = sum(1 for a, b in itertools.product(x, y) if a < b) \
        + 0.5 * sum(1 for a, b in itertools.product(x, y) if a == b)
    n1, n2 = len(x), len(y)
    z = (U - n1 * n2 / 2) / math.sqrt(n1 * n2 * (n1 + n2 + 1) / 12)
    return U, z, 2 * (1 - 0.5 * (1 + math.erf(abs(z) / math.sqrt(2))))


def spearman(x, y):
    return np.corrcoef(pd.Series(x).rank(), pd.Series(y).rank())[0, 1]


print("=" * 66)
print("DOCKING, 7ZKF (kcal/mol, one protocol for every compound)")
print("=" * 66)
print(f"{'set':26s} {'n':>3s} {'best':>7s} {'Q1':>7s} {'median':>7s} {'worst':>7s}")
for name, v in [("agent selected", A), ("human purchased", H), ("published reference", P)]:
    print(f"{name:26s} {len(v):3d} {v.min():7.2f} {np.percentile(v,25):7.2f} "
          f"{np.median(v):7.2f} {v.max():7.2f}")

U, z, p = mannwhitney(A, H)
print(f"\nMann-Whitney U (agent vs human): U={U:.0f}  z={z:+.2f}  p={p:.2f}")
print(f"  -> reported in paper: p = 0.26, not significant   [{'MATCH' if abs(p-0.26)<0.01 else 'MISMATCH'}]")
print(f"top-5 median   agent {np.median(np.sort(A)[:5]):.2f}   human {np.median(np.sort(H)[:5]):.2f}")
print(f"hit rate < -7.40   agent {(A<-7.4).mean()*100:.0f}%   human {(H<-7.4).mean()*100:.0f}%")

print("\n" + "=" * 66)
print("DRUG-LIKENESS")
print("=" * 66)
print(f"{'metric':24s} {'agent':>8s} {'human':>8s}")
for col, lab in [("QED", "mean QED"), ("Ro5_violations", "Ro5 violations"),
                 ("clogP", "mean clogP"), ("MW", "mean MW")]:
    human_summary = f"{human[col].mean():8.2f}" if col in human else "withheld"
    print(f"{lab:24s} {agent[col].mean():8.2f} {human_summary:>8s}")

print("\n" + "=" * 66)
print("CHEMICAL SPACE")
print("=" * 66)
n_agent_scaf = agent.murcko_scaffold.nunique()
n_human_scaf = human.scaffold_group.nunique() if "scaffold_group" in human else "withheld"
print(f"Murcko scaffolds / compounds   agent {n_agent_scaf} / {len(agent)}"
      f"   human {n_human_scaf} / {len(human)}")
for s in ("agent", "human_purchased"):
    v = within[within.set == s].tanimoto
    print(f"mean internal Tanimoto ({s:15s}) {v.mean():.3f}")
print(f"\nCross-set overlap:")
print(f"  max Tanimoto agent vs human : {cross.max_tanimoto_to_human.max():.2f}")
print(f"  agent compounds with Tc > 0.4 : {(cross.max_tanimoto_to_human>0.4).sum()}")
print(f"  identical molecules           : {(cross.max_tanimoto_to_human>=1.0).sum()}")
print(f"  shared scaffolds              : 0 (verifiable only with structures; "
      "see README on the blinded set)")

print("\n" + "=" * 66)
print("ORACLE AGREEMENT (agent set only)")
print("=" * 66)
print(f"Spearman(Vina 7ZKF, Boltz pIC50)      {spearman(agent.vina_7zkf, agent.boltz_pIC50_conventional):+.2f}")
print(f"Spearman(Vina 7ZKF, binding prob)     {spearman(agent.vina_7zkf, agent.raw_binding_probability):+.2f}")
print("\nAvailable values above should match the manuscript. Purchased descriptors")
print("and scaffold assignments are withheld. Any other deviation indicates a")
print("data or software version difference and should be reported.")
