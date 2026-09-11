Yes. I ran two additional generation/search approaches and evaluated them with the same triage logic used previously: ADMET-AI, RDKit descriptors, PAINS/BRENK structural alerts, Enamine exact availability, and shape/feature similarity to the potent AmpC sulfonamide hit **ZINCnO00000dMi90 / 9C6P**.

## New generation runs

| Method | What was done | Output |
|---|---|---:|
| **PocketXMol** | Pocket-conditioned de novo generation in the 1L2S AmpC active-site cleft | 87 ligands |
| **PrexSyn** | Analog/synthesis search from 9 strongest AmpC seeds, Ki ≤2 µM | 79 analog hits returned; top 20 non-identical analogs persisted and evaluated |

PocketXMol pocket used:

- Receptor: cleaned **1L2S**
- Pocket center: approximately **[23.5, 5.5, 14.5] Å**
- Radius: **10 Å**
- Region: AmpC catalytic cleft around Ser64/Lys67/Asn152/Lys315/Thr316/Gly317

---

## Filtering summary

| Method | Evaluated | Alert-clean | Property window | logS ≥ -4 | hERG <0.5 | DILI <0.75 | Ames <0.5 | Enamine exact |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PocketXMol | 87 | 36 | 54 | 45 | 61 | 23 | 68 | 1 |
| PrexSyn persisted analogs | 20 | 9 | 8 | 4 | 14 | 0 | 20 | 2 |

Key observation:

- **PocketXMol** produced more chemically diverse de novo molecules with better DILI distribution, but most had weak pharmacophore similarity to known AmpC sulfonamide hits.
- **PrexSyn** produced more plausible close analogs with synthetic routes, but many retained the known sulfonamide-series liabilities: high DILI, lipophilicity, poor solubility, or structural alerts.

---

## Prioritized new candidates

### 1. PrexSyn_ZINCnA000006ySao_r2 — best PrexSyn balance

**Ligand ID:** 1718  
**SMILES:** `CS(=O)Cc1ccccc1NS(=O)(=O)c1cccc(Cl)c1O`

| Metric | Value |
|---|---:|
| Shape/feature combo vs 9C6P seed | 0.82 |
| logS | -3.55 |
| Caco2 | -4.84 |
| hERG | 0.29 |
| DILI | 0.79 |
| Ames | 0.02 |
| ClinTox | 0.06 |
| QED | 0.86 |
| MW | 359.9 |
| logP | 2.72 |
| Structural alerts | clean |

**Rationale:** Good close-analog character, clean alerts, acceptable solubility/permeability, good QED, low Ames/ClinTox. Main liability remains moderate-high predicted DILI.

---

### 2. PrexSyn_ZINCnO00000dMi90_r2 — strongest shape/feature analog

**Ligand ID:** 1721  
**SMILES:** `COc1cc2nc(C)sc2cc1NS(=O)(=O)c1cccc(Cl)c1O`

| Metric | Value |
|---|---:|
| Shape/feature combo vs 9C6P seed | 1.42 |
| Shape score | 0.90 |
| Color/feature score | 0.52 |
| logS | -4.06 |
| Caco2 | -4.95 |
| hERG | 0.37 |
| DILI | 0.97 |
| Ames | 0.05 |
| ClinTox | 0.07 |
| QED | 0.71 |
| Structural alerts | clean |

**Rationale:** Best pharmacophore/shape match to a potent crystallographic hit family. Main drawback is high predicted DILI and marginal solubility.

---

### 3. PocketXMol ligand 1664 — best de novo ADMET profile

**SMILES:** `O=C1CCOc2cc(C(=O)O)cc(c2)C2CCCN3CCCCC(CC3C2)O1`

| Metric | Value |
|---|---:|
| PocketXMol rank | 42 |
| Shape/feature combo vs 9C6P seed | 0.61 |
| logS | -2.74 |
| Caco2 | -5.32 |
| hERG | 0.20 |
| DILI | 0.10 |
| Ames | 0.02 |
| ClinTox | 0.27 |
| QED | 0.74 |
| MW | 387.5 |
| logP | 3.59 |
| Structural alerts | clean |

**Rationale:** Best overall ADMET profile from PocketXMol, especially very low predicted DILI. However, it is not a close sulfonamide analog and has weak feature similarity, so activity risk is higher.

---

### 4. PocketXMol ligand 1663 — polar de novo backup

**SMILES:** `Nc1ncc(NC(=O)N(Cc2ccccc2)C2CNC(=O)C2)c(O)n1`

| Metric | Value |
|---|---:|
| PocketXMol rank | 41 |
| Shape/feature combo vs 9C6P seed | 0.73 |
| logS | -2.27 |
| Caco2 | -5.78 |
| hERG | 0.07 |
| DILI | 0.85 |
| Ames | 0.05 |
| ClinTox | 0.21 |
| QED | 0.65 |
| MW | 342.4 |
| logP | 0.69 |
| TPSA | 133.5 |
| Structural alerts | clean |

**Rationale:** Clean, polar, low hERG/Ames/ClinTox. Main drawbacks are poor predicted permeability and high DILI.

---

### 5. PrexSyn_ZINCox0000081DUA_r3 — high-similarity but alert liability

**Ligand ID:** 1717  
**SMILES:** `CC(=O)N1CCc2c1cccc2S(=O)(=O)Nc1cccc(Cl)c1O`

| Metric | Value |
|---|---:|
| Shape/feature combo vs 9C6P seed | 1.06 |
| logS | -3.75 |
| Caco2 | -4.86 |
| hERG | 0.33 |
| DILI | 0.91 |
| Ames | 0.02 |
| ClinTox | 0.06 |
| QED | 0.82 |
| Structural alerts | failed BRENK |

**Rationale:** Chemically plausible and shape-similar, but deprioritized because of structural-alert failure and high DILI.

---

## Availability findings

Exact Enamine REAL availability was limited:

- PocketXMol: **1 / 87** exact available
- PrexSyn persisted analogs: **2 / 20** exact available

However, the exact-available compounds were not necessarily the best follow-up choices:

- PocketXMol available compound was a disconnected/multi-component SMILES and had poor ADMET: high logP, high hERG, high DILI.
- PrexSyn available analogs retained high DILI and/or alert/lipophilicity liabilities.

PrexSyn remains useful because it returned synthetic routes and building-block suggestions even when exact Enamine availability was poor.

---

## Main conclusions

1. **PrexSyn is best for close analogs.**  
   It produced synthetically grounded analogs that preserve the AmpC phenolic sulfonamide pharmacophore, but most retained high DILI and solubility/lipophilicity liabilities.

2. **PocketXMol is best for de novo exploration.**  
   It generated more diverse pocket-shaped ligands, including some with much better predicted toxicity profiles, but most lacked strong feature similarity to known active sulfonamide hits.

3. **Best new close analog:**  
   **PrexSyn_ZINCnA000006ySao_r2 / ligand 1718**

4. **Best de novo ADMET candidate:**  
   **PocketXMol ligand 1664**, but it should be treated as exploratory and docked/validated before synthesis.

5. **No new candidate is ideal.**  
   The recurring liabilities remain:
   - high predicted DILI for sulfonamide-like analogs,
   - poor solubility for more lipophilic/chlorinated analogs,
   - weak pharmacophore similarity for de novo PocketXMol molecules,
   - sparse exact supplier availability.

Recommended next step: dock the top PrexSyn analogs and PocketXMol ligand 1664 into 1L2S, then compare PLIP fingerprints against 9C6P/9C84/9DHL crystal contacts before prioritizing synthesis.