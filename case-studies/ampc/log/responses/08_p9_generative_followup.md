## Generative follow-up design for AmpC hits

### Seed selection

I used the strongest experimental AmpC hits in the CSV as generation seeds, defined only by numeric Ki:

- Seed set: **Ki ≤2 µM**
- Number of seeds: **9**
- Shared motif: mostly **phenolic aryl-sulfonamide / sulfonamide-like AmpC inhibitors**
- Key design goal: retain similarity to active hits while improving predicted solubility, hERG/DILI risk, structural-alert profile, and ligand efficiency.

### Generation and filtering workflows

| Step | Workflow | Result |
|---|---|---:|
| Similarity-constrained analog generation | MolMIM | 80 analogs generated |
| Motif-based generation | GenMol | 25 analogs generated |
| ADMET prediction | ADMET-AI | completed |
| Ligand properties | RDKit descriptors | completed |
| Structural alerts | PAINS/BRENK screen | completed |

Filtering prioritized:

- Similarity to active seed, especially MolMIM similarity ≥0.7
- Clean PAINS/BRENK profile
- MW roughly 250–450
- logP 0–4
- TPSA 50–140 Å²
- Better predicted solubility than parent where possible
- Lower hERG and DILI risk than parent
- Low Ames and ClinTox risk
- Good QED

---

## Generation/filtering summary

| Generator | Generated | Alert-clean | Property window | Solubility OK, logS ≥ -4 | hERG OK, <0.5 | DILI <0.75 | Ames OK, <0.5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MolMIM | 80 | 39 | 58 | 61 | 69 | 56 | 49 |
| GenMol | 25 | 19 | 0 | 21 | 25 | 24 | 21 |

**Interpretation:** MolMIM produced the more useful follow-up set. GenMol produced chemically clean but mostly very small fragments that lost too much of the AmpC hit pharmacophore, so I did not prioritize them.

---

## Prioritized generated analogs

### 1. Ligand 1543 — best balanced AmpC analog

- Parent seed: **ZINCnO00000dMi90**, Ki 0.86 µM, cocrystal 9C6P ligand family
- MolMIM similarity: **0.90**
- SMILES: `CC1(NS(=O)(=O)c2cc(Cl)cs2)CCS(=O)(=O)CC1`

| Metric | Value |
|---|---:|
| logS | -2.94 |
| ΔlogS vs parent | +1.33 |
| hERG | 0.22 |
| DILI | 0.74 |
| Ames | 0.31 |
| ClinTox | 0.06 |
| QED | 0.90 |
| MW | 343.9 |
| logP | 1.65 |
| TPSA | 80.3 |
| Structural alerts | clean |

**Rationale:** Strong similarity to a sub-µM parent, clean alerts, much better predicted solubility/lipophilicity, low hERG, low Ames/ClinTox. DILI is still moderate but improved versus parent.

---

### 2. Ligand 1522 — high-similarity, cleaner solubility profile

- Parent seed: **ZINCnN00000dISgx**, Ki 0.75 µM
- MolMIM similarity: **0.92**
- SMILES: `O=C(O)[C@H]1CCC[C@H](S(=O)(=O)N=c2cccccc2)C1`

| Metric | Value |
|---|---:|
| logS | -2.75 |
| ΔlogS vs parent | +1.93 |
| hERG | 0.12 |
| DILI | 0.69 |
| Ames | 0.11 |
| ClinTox | 0.18 |
| QED | 0.92 |
| MW | 295.4 |
| logP | 1.56 |
| TPSA | 83.8 |
| Structural alerts | clean |

**Rationale:** Excellent QED, clean alerts, strong predicted solubility improvement, low hERG and lower predicted DILI than the parent. Worth testing as a polarized scaffold-hop analog.

---

### 3. Ligand 1572 — compact acyl-sulfonamide analog

- Parent seed: **ZINCnA000006ySao**, Ki 0.98 µM
- MolMIM similarity: **0.82**
- SMILES: `COC(=O)CCS(=O)(=O)NC(=O)c1cccc(Cl)c1`

| Metric | Value |
|---|---:|
| logS | -2.98 |
| ΔlogS vs parent | +0.75 |
| hERG | 0.04 |
| DILI | 0.74 |
| Ames | 0.18 |
| ClinTox | 0.04 |
| QED | 0.82 |
| MW | 305.7 |
| logP | 0.96 |
| TPSA | 89.5 |
| Structural alerts | clean |

**Rationale:** Very low predicted hERG, low Ames/ClinTox, clean alerts, and improved solubility. This is more polar and compact than the parent, so it may trade potency for developability.

---

### 4. Ligand 1568 — low-hERG, solubility-improved analog

- Parent seed: **ZINCnA000006ySao**, Ki 0.98 µM
- MolMIM similarity: **0.89**
- SMILES: `C=C(Cl)CS(=O)(=O)NC(=O)c1ccccc1`

| Metric | Value |
|---|---:|
| logS | -2.44 |
| ΔlogS vs parent | +1.29 |
| hERG | 0.02 |
| DILI | 0.75 |
| Ames | 0.26 |
| ClinTox | 0.02 |
| QED | 0.89 |
| MW | 259.7 |
| logP | 1.50 |
| TPSA | 63.2 |
| Structural alerts | clean |

**Rationale:** Very favorable hERG/ClinTox, clean alerts, good QED, and improved solubility. Main concern is that it is smaller and may not fully preserve the active-site interaction network.

---

### 5. Ligand 1527 — lower DILI scaffold-hop candidate

- Parent seed: **ZINCnN00000dISgx**, Ki 0.75 µM
- MolMIM similarity: **0.84**
- SMILES: `O=c1ccccc(NS(=O)(=O)C2=CCCNC2)c1`

| Metric | Value |
|---|---:|
| logS | -1.76 |
| ΔlogS vs parent | +2.92 |
| hERG | 0.33 |
| DILI | 0.55 |
| Ames | 0.28 |
| ClinTox | 0.14 |
| QED | 0.84 |
| MW | 266.3 |
| logP | 0.67 |
| TPSA | 75.3 |
| Structural alerts | clean |

**Rationale:** One of the better DILI-improved analogs, with strong solubility improvement and clean alerts. This is a scaffold-hop candidate and should be validated by docking before synthesis.

---

### 6. Ligand 1582 — best ADMET profile, but highest activity risk

- Parent seed: **ZINCoN00000eb66T**, Ki 1.00 µM
- MolMIM similarity: **0.92**
- SMILES: `CC1(CNC(=O)c2ccccc2)CCS(=O)(=O)CC1`

| Metric | Value |
|---|---:|
| logS | -2.45 |
| ΔlogS vs parent | +1.88 |
| hERG | 0.18 |
| DILI | 0.45 |
| Ames | 0.27 |
| ClinTox | 0.14 |
| QED | 0.92 |
| MW | 281.4 |
| logP | 1.63 |
| TPSA | 63.2 |
| Structural alerts | clean |

**Rationale:** Best overall predicted ADMET among generated analogs, including substantially reduced predicted DILI. However, it drifts furthest from the phenolic sulfonamide AmpC pharmacophore, so activity risk is higher.

---

## Main design rationale

The strongest AmpC hits were potent but often had predicted liabilities:

- Poor-to-moderate solubility
- High predicted DILI risk
- Some hERG risk
- Halogenated aromatic sulfonamide scaffolds
- Occasional structural-alert issues

The prioritized analogs attempt to:

1. **Retain sulfonamide or sulfone-like polar functionality** for AmpC active-site H-bonding.
2. **Reduce lipophilicity and halogen burden** to improve solubility and safety profile.
3. **Lower predicted hERG and DILI risk** relative to parent hits.
4. **Stay moderately similar to potent seeds** to preserve probability of AmpC activity.
5. **Avoid PAINS/BRENK alerts.**

---

## Recommended next steps

Before synthesis, I would triage these six analogs with:

1. Docking to the 1L2S AmpC active site.
2. PLIP interaction comparison against 9C6P/9C84/9DHL cocrystal fingerprints.
3. PoseBusters filtering.
4. Supplier or make-on-demand availability search.
5. If docking supports the pose, prioritize **1543**, **1522**, and **1572** first.

**Top immediate picks:**  
**1543**, **1522**, and **1572** — best balance of seed similarity, clean alerts, solubility improvement, low hERG/Ames/ClinTox, and moderate DILI improvement.