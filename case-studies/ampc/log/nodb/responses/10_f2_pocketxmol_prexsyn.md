Yes. I ran an expanded generation/triage pass using:

1. **PocketXMol** — structure-based de novo generation in the 1L2S AmpC active site.
2. **PrexSyn** — synthesis-aware analog generation/search from the strongest AmpC hits.

## Generation setup

### PocketXMol

- Receptor: cleaned **1L2S**
- Pocket center: active-site region near chain A, approximately  
  `[27.90, 7.11, 23.07]`
- Radius: **10 Å**
- Molecules requested: **20**
- Molecules generated: **20**
- Generation status: **20 successful, 0 incomplete, 0 bad**

### PrexSyn

Seeds used:

| Seed | Ki, µM | Notes |
|---|---:|---|
| ZINCox000008HLjQ | 0.46 | Strongest measured hit |
| ZINCox0000081DUA | 0.95 | 9DHL cocrystal ligand |
| ZINCnA000006ySao | 0.98 | Strong top-ranked sulfonamide hit |
| ZINCnO00000dMi90 | 0.86 | 9C6P cocrystal ligand |

PrexSyn returned:

| Seed | Returned analogs |
|---|---:|
| ZINCox000008HLjQ | 25 |
| ZINCox0000081DUA | 17 |
| ZINCnA000006ySao | 4 |
| ZINCnO00000dMi90 | 8 |

I triaged **38 unique representative generated candidates**: 18 PrexSyn analogs and 20 PocketXMol compounds.

## Main result

**PrexSyn was more useful for this series.**  
It generated close, synthesis-aware analogs that retained the AmpC phenolic sulfonamide pharmacophore.

**PocketXMol generated valid pocket-fitting molecules, but most did not resemble the known active AmpC hit series**, often lacked the key sulfonamide/phenol anchor, and had no explicit synthetic route. I therefore deprioritized most PocketXMol outputs.

---

# Prioritized new analogs

## 1. PrexSyn analog of ZINCnA000006ySao

**SMILES:**  
`CS(=O)Cc1ccccc1NS(=O)(=O)c1cccc(Cl)c1O`

| Property | Value |
|---|---:|
| Source | PrexSyn |
| Closest seed | ZINCnA000006ySao |
| Similarity to seed | **0.826** |
| MW | 359.9 |
| cLogP | 2.72 |
| TPSA | 83.5 |
| Rotatable bonds | 5 |
| QED | **0.859** |
| PAINS/BRENK/NIH alerts | **0 / 0 / 0** |
| Synthetic route | Yes, PrexSyn route |

**Rationale:**  
Best overall generated candidate. It preserves the sulfonamide/phenol AmpC anchor and the sulfoxide-containing aryl substituent, but removes one aryl methyl group. Good property profile and clean core alerts.

**Caveat:** ADMET-AI failed for this molecule, so experimental solubility/toxicity profiling would be needed.

---

## 2. N-methyl tetrahydroquinoline analog of 9DHL ligand

**SMILES:**  
`CN1CCc2c(NS(=O)(=O)c3cccc(Cl)c3O)cccc21`

| Property | Value |
|---|---:|
| Source | PrexSyn |
| Closest seed | ZINCox0000081DUA / 9DHL ligand |
| Similarity to seed | **0.745** |
| MW | 338.8 |
| cLogP | 2.84 |
| TPSA | 69.6 |
| Rotatable bonds | 3 |
| QED | **0.903** |
| PAINS/BRENK/NIH alerts | **0 / 0 / 0** |
| Synthetic route | Yes, PrexSyn route |

**Rationale:**  
A compact, high-QED analog of the 9DHL cocrystal ligand. It removes the acetyl carbonyl while retaining the bicyclic amine and phenolic sulfonamide motif.

**Caveat:** Loss of the acetyl group may alter the 9DHL binding mode; should be docked and checked against the Ser64/Lys67/Asn152/Ala318 interaction pattern.

---

## 3. Benzothiazole methoxy analog of 9C6P ligand

**SMILES:**  
`COc1cc2nc(C)sc2cc1NS(=O)(=O)c1cccc(Cl)c1O`

| Property | Value |
|---|---:|
| Source | PrexSyn |
| Closest seed | ZINCnO00000dMi90 / 9C6P ligand |
| Similarity to seed | **0.792** |
| MW | 384.9 |
| cLogP | 3.77 |
| TPSA | 88.5 |
| Rotatable bonds | 4 |
| QED | 0.714 |
| PAINS/BRENK/NIH alerts | **0 / 0 / 0** |
| Synthetic route | Yes, PrexSyn route |

**Rationale:**  
Close analog of the 9C6P cocrystal ligand. It replaces one chloro substituent with methoxy, potentially reducing halogen burden while preserving the benzothiazole sulfonamide framework.

**Caveat:** Still fairly lipophilic and aromatic; monitor solubility and DILI risk.

---

## 4. Dichloro pyrazolopyridine analog of strongest hit

**SMILES:**  
`Cc1nc2c(cc1NS(=O)(=O)c1cccc(Cl)c1Cl)c(C)nn2C`

| Property | Value |
|---|---:|
| Source | PrexSyn |
| Closest seed | ZINCox000008HLjQ |
| Similarity to seed | **0.804** |
| MW | 385.3 |
| cLogP | 3.69 |
| TPSA | 76.9 |
| Rotatable bonds | 3 |
| QED | 0.746 |
| PAINS/BRENK/NIH alerts | **0 / 0 / 0** |
| Synthetic route | Yes, PrexSyn route |

**Rationale:**  
High similarity to the best measured hit. Useful as a potency-retention analog.

**Caveat:** It replaces the phenolic OH on one aryl ring with chlorine, which may reduce the canonical AmpC polar interaction pattern. I would test it only after docking confirms the active-site hydrogen-bond network is preserved.

---

## 5. Dechlorinated/compact benzothiazole sulfonamide

**SMILES:**  
`Cc1nc2ccc(S(=O)(=O)Nc3cccc(Cl)c3O)cc2s1`

| Property | Value |
|---|---:|
| Source | PrexSyn |
| Closest seed | ZINCnO00000dMi90 |
| Similarity to seed | **0.636** |
| MW | 354.8 |
| cLogP | 3.76 |
| TPSA | 79.3 |
| Rotatable bonds | 3 |
| QED | 0.702 |
| Alert total | 1 |
| Synthetic route | Yes, PrexSyn route |

**Rationale:**  
Simplified benzothiazole analog that reduces halogen count while keeping the sulfonamide/phenol motif.

**Caveat:** One structural-alert flag and still relatively lipophilic.

---

## 6. PocketXMol de novo candidate

**SMILES:**  
`O=C(Cc1ccccc1)N1CCOC(c2cnc(Nc3cccc(O)c3)nc2)CC1`

| Property | Value |
|---|---:|
| Source | PocketXMol |
| PocketXMol rank | 4 |
| MW | 404.5 |
| cLogP | 3.46 |
| TPSA | 87.6 |
| Rotatable bonds | 5 |
| QED | 0.677 |
| PAINS/BRENK/NIH alerts | **0 / 0 / 0** |
| Closest known-hit similarity | Low, ~0.16 |
| ADMET solubility | -3.76 |
| Caco2 | -5.30 |
| hERG | 0.619 |
| DILI | 0.969 |
| AMES | 0.093 |

**Rationale:**  
This was one of the more property-reasonable PocketXMol outputs and had no core structural alerts.

**Why deprioritized:**  
It does **not** resemble the known AmpC active sulfonamide series, lacks the validated phenolic sulfonamide anchor, and ADMET-AI predicts high DILI and moderate hERG risk. It would need docking/interaction validation before synthesis.

---

# PocketXMol assessment

PocketXMol successfully generated 20 molecules in the AmpC active-site pocket, but the outputs were generally:

- Larger and more hydrophobic
- Often polyaromatic
- Frequently lacking the known AmpC sulfonamide/phenol anchor
- Low similarity to validated AmpC hits
- Without built-in synthetic route information

None of the PocketXMol compounds passed my stricter “same-way” triage requiring:

- MW ≤420
- cLogP ≤4
- no core alerts
- reasonable similarity to known hits
- preservation of the known AmpC pharmacophore

So PocketXMol was useful for exploring alternative pocket-filling chemotypes, but **not as strong as PrexSyn for immediate follow-up of the known AmpC hit series**.

---

# Recommendation

For near-term synthesis/testing, I would prioritize the PrexSyn set:

1. `CS(=O)Cc1ccccc1NS(=O)(=O)c1cccc(Cl)c1O`
2. `CN1CCc2c(NS(=O)(=O)c3cccc(Cl)c3O)cccc21`
3. `COc1cc2nc(C)sc2cc1NS(=O)(=O)c1cccc(Cl)c1O`
4. `Cc1nc2c(cc1NS(=O)(=O)c1cccc(Cl)c1Cl)c(C)nn2C`
5. `Cc1nc2ccc(S(=O)(=O)Nc3cccc(Cl)c3O)cc2s1`

These retain synthetic tractability and similarity to experimentally validated AmpC hits, while probing reduced size, altered halogenation, and modified aromatic substituents.