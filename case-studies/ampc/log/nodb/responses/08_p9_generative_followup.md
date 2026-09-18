## Generative follow-up design from strongest AmpC hits

### Seed hits used

I started from the strongest experimentally active AmpC hits in the CSV and cocrystal-validated sulfonamide series:

| Seed | Ki, µM | Rationale |
|---|---:|---|
| ZINCox000008HLjQ / Z6615019214 | **0.46** | Strongest measured hit |
| ZINCox0000081DUA / Z6615017782 | **0.95** | Potent, cocrystal 9DHL |
| ZINCnA000006ySao / Z6615022372 | **0.98** | Potent, very high original docking rank |
| ZINCnO00000dMi90 / Z6615017509 | **0.86** | Potent, cocrystal 9C6P |

Design goal: preserve the AmpC active-site pharmacophore, especially the **phenolic aryl sulfonamide** motif that supports interactions with **Ser64/Lys67/Asn152/Ala318/Tyr150/Tyr221**, while improving ligand efficiency, QED, lipophilicity, and synthetic practicality.

## Generation and filtering workflow

I used:

- **MolMIM** QED-optimized generation from three potent seeds.
- **PrexSyn** analog search from the strongest hit and the 9DHL cocrystal ligand.
- RDKit descriptor filtering.
- Structural-alert filtering using PAINS/BRENK/NIH and broader catalogs.
- ADMET-AI where the service returned valid predictions.
- Enamine REALDB exact or similarity-based availability lookup.

Generated molecules were prioritized if they:

1. Maintained similarity to potent AmpC hits.
2. Preserved the phenolic sulfonamide or close polar anchor.
3. Had MW <400, cLogP ~1.5–3.0, TPSA ~65–100, QED >0.70.
4. Avoided PAINS/NIH and minimized BRENK/broad alert burden.
5. Had exact or close make-on-demand availability.
6. Avoided worsening DILI, hERG, or solubility liabilities relative to parent hits.

---

# Prioritized suggested analogs

## 1. Pyrazole-truncated analog of the strongest hit

**SMILES:**  
`Cc1nn(C)c(C)c1NS(=O)(=O)c1cccc(Cl)c1O`

| Property | Value |
|---|---:|
| Closest seed | ZINCox000008HLjQ, Ki 0.46 µM |
| Tc to closest seed | **0.635** |
| MW | **315.8** |
| cLogP | **2.20** |
| TPSA | **84.2** |
| QED | **0.909** |
| PAINS / BRENK / NIH | **0 / 0 / 0** |
| Broader alert | CHEMBL_MLSMR hetero-hetero |
| Supplier | Exact Enamine REALDB hit found |

**Design rationale:**  
This is a compact analog of the strongest hit. It removes part of the fused heteroaromatic system while retaining the key **phenolic aryl sulfonamide** anchor. It has substantially improved QED and reduced MW/logP relative to several parent sulfonamides.

**Main risk:** potency may drop because the fused heteroaryl system was simplified.

---

## 2. Benzyl-sulfonamide minimalist analog

**SMILES:**  
`O=S(=O)(NCc1ccccc1)c1cccc(Cl)c1O`

| Property | Value |
|---|---:|
| Closest seed | ZINCnA000006ySao, Ki 0.98 µM |
| Tc to closest seed | **0.434** |
| MW | **297.8** |
| cLogP | **2.52** |
| TPSA | **66.4** |
| QED | **0.911** |
| PAINS / BRENK / NIH | **0 / 0 / 0** |
| Supplier | Exact Enamine REALDB hit found |
| ADMET solubility | -3.73 |
| Caco2 | -4.68 |
| hERG | 0.338 |
| AMES | 0.117 |
| DILI | 0.769 |
| Hepatocyte clearance | 99.4 |

**Design rationale:**  
This is the cleanest ADMET-supported generated analog. It retains the salicyl sulfonamide pharmacophore but removes heavier fused/aromatic substituents. Compared with potent parent sulfonamides, it has lower MW, high QED, no PAINS/BRENK/NIH alerts, and exact make-on-demand availability.

**Main risk:** lower chemical similarity and simpler hydrophobic substituent could reduce AmpC potency. It is best viewed as a ligand-efficiency / fragment-like follow-up.

---

## 3. Fused pyrazolopyridine sulfonamide analog

**SMILES:**  
`Cc1nn(C)c2ncc(S(=O)(=O)Nc3cccc(Cl)c3O)cc12`

| Property | Value |
|---|---:|
| Closest seed | ZINCox000008HLjQ, Ki 0.46 µM |
| Tc to closest seed | **0.649** |
| MW | **352.8** |
| cLogP | **2.44** |
| TPSA | **97.1** |
| QED | 0.705 |
| PAINS / NIH | 0 / 0 |
| BRENK | 2, catechol-like alert |
| Supplier | No exact hit; PrexSyn route available |

**Design rationale:**  
This preserves more of the strongest-hit heteroaryl architecture while repositioning the sulfonamide connection. It is a potency-retention analog rather than a pure developability optimization.

**Main risk:** BRENK catechol-like alert from the phenolic/sulfonamide motif and no exact supplier hit.

---

## 4. 9DHL regioisomer analog

**SMILES:**  
`CC(=O)N1CCc2cc(S(=O)(=O)Nc3cccc(Cl)c3O)ccc21`

| Property | Value |
|---|---:|
| Closest seed | ZINCox0000081DUA / 9DHL ligand |
| Tc to closest seed | **0.593** |
| MW | **366.8** |
| cLogP | **2.76** |
| TPSA | **86.7** |
| QED | **0.818** |
| PAINS / NIH | 0 / 0 |
| BRENK | 2, catechol-like alert |
| Supplier | No exact hit; PrexSyn route available |

**Design rationale:**  
This explores a regioisomeric sulfonamide placement around the cocrystal-validated 9DHL scaffold. It keeps the acetyl tetrahydroisoquinoline-like core and the phenolic sulfonamide anchor, so it is a close structural probe for SAR.

**Main risk:** BRENK alert and uncertain whether the regioisomer preserves the 9DHL crystallographic binding geometry.

---

## 5. High-similarity 9DHL sulfonamide-swap analog

**SMILES:**  
`CC(=O)N1CCc2c1cccc2S(=O)(=O)Nc1cccc(Cl)c1O`

| Property | Value |
|---|---:|
| Closest seed | ZINCox0000081DUA / 9DHL ligand |
| Tc to closest seed | **0.840** |
| MW | **366.8** |
| cLogP | **2.76** |
| TPSA | **86.7** |
| QED | **0.818** |
| PAINS / NIH | 0 / 0 |
| BRENK | 2 |
| Broader alert | CHEMBL_MLSMR Dye 22 + hetero-hetero |
| Supplier | No exact hit; PrexSyn route available |

**Design rationale:**  
Very close to the 9DHL ligand and useful for positional SAR around the sulfonamide. It is attractive if the goal is to test whether reversing or shifting sulfonamide orientation is tolerated.

**Main risk:** broader structural-alert burden is worse than analogs 1–4, so I would treat this as lower priority.

---

# Main deprioritized generated chemotypes

## 1. Analogs that removed the phenolic sulfonamide anchor

Several MolMIM outputs had excellent QED but deleted the **ortho-phenol** or converted the core into simple amide/sulfonamide variants. These were deprioritized because the cocrystal structures show that the phenolic sulfonamide motif contributes to the recurring AmpC polar interaction pattern.

## 2. Overgrown PrexSyn products

Some PrexSyn outputs retained similarity but added large aromatic or polyfunctional substituents. These were deprioritized for:

- MW growth
- extra aromatic burden
- likely poor solubility
- unnecessary synthetic complexity
- uncertain binding-mode preservation

## 3. Alert-heavy analogs

Several candidates triggered BRENK catechol-like or broader CHEMBL alerts. Some of these alerts are related to the salicyl sulfonamide motif and may be over-conservative, but they still reduce priority unless potency/similarity is compelling.

## 4. ADMET-liability concerns inherited from parent hits

The parent potent sulfonamide hits showed recurring predicted liabilities:

- High DILI risk
- Moderate hERG risk for some analogs
- Moderate-to-poor solubility
- High aromatic/halogen burden
- CYP liability signals in some representatives

The suggested analogs aim to reduce MW/logP and improve QED, but DILI risk should remain a key experimental profiling endpoint.

---

# Recommended experimental follow-up set

If only a small panel were synthesized or ordered, I would prioritize:

1. **`Cc1nn(C)c(C)c1NS(=O)(=O)c1cccc(Cl)c1O`**  
   Best balance of similarity, QED, clean core alerts, and exact availability.

2. **`O=S(=O)(NCc1ccccc1)c1cccc(Cl)c1O`**  
   Best ADMET-supported minimalist analog; exact availability; useful ligand-efficiency probe.

3. **`Cc1nn(C)c2ncc(S(=O)(=O)Nc3cccc(Cl)c3O)cc12`**  
   Strongest-hit scaffold retention; good similarity; PrexSyn route available.

4. **`CC(=O)N1CCc2cc(S(=O)(=O)Nc3cccc(Cl)c3O)ccc21`**  
   9DHL-inspired regioisomer for cocrystal-guided SAR.

5. **`CC(=O)N1CCc2c1cccc2S(=O)(=O)Nc1cccc(Cl)c1O`**  
   High-similarity 9DHL positional analog, but lower priority due to broader alerts.

Overall, the most attractive design direction is to **retain the AmpC phenolic sulfonamide anchor while reducing fused aromatic bulk, halogen load, and lipophilicity**, then test whether the simplified analogs still maintain the Ser64/Lys67/Asn152/Ala318 active-site interaction network.