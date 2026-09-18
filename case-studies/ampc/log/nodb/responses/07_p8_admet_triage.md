## ADMET-based triage of AmpC hits

I defined the hit set using **experimental activity only**:

- Total tested compounds: **1,521**
- Experimentally active compounds with numeric Ki: **298**
- These 298 were then triaged by predicted/derived developability criteria:
  - RDKit ligand properties: MW, logP, TPSA, HBD/HBA, rotatable bonds, QED
  - Structural-alert profiles: PAINS, BRENK, NIH, and broader alert catalogs
  - ADMET-AI where available: solubility, Caco2, hERG, DILI, AMES, clearance, CYP liabilities
  - Chemical diversity/scaffold redundancy
  - Supplier/make-on-demand availability from lookup tools

## Hit-set overview

| Metric | Result |
|---|---:|
| Active compounds | **298** |
| Ki ≤1 µM | **6** |
| Ki ≤10 µM | **16** |
| Ki ≤50 µM | **57** |
| Unique Murcko scaffolds | **219** |
| PAINS-flagged hits | **42** |
| BRENK-flagged hits | **45** |
| NIH-flagged hits | **2** |
| Hits with no PAINS/BRENK/NIH alert | **214** |

Median properties among the 298 active hits:

| Property | Median |
|---|---:|
| MW | 377.65 |
| cLogP | 2.72 |
| TPSA | 96.53 |
| QED | 0.753 |
| Rotatable bonds | 5 |

Overall, the active set is mostly within conventional lead-like/drug-like property space, but many hits share sulfonamide/phenol chemotypes and several carry alert or solubility/toxicity liabilities.

---

## Top follow-up candidates

### 1. ZINCox000008HLjQ / Z6615019214

| Field | Value |
|---|---:|
| Dataset No. | 840 |
| Ki | **0.46 µM** |
| DOCK score | -82.79 |
| Global rank | 25,807 |
| MW / cLogP / TPSA | 366.8 / 2.74 / 97.1 |
| QED | 0.742 |
| PAINS/BRENK/NIH | 0 / 0 / 0 |
| ADMET solubility | -3.53 |
| Caco2 | -5.18 |
| hERG | 0.365 |
| AMES | 0.061 |
| DILI | 0.929 |

**Why prioritize:** Best potency in the dataset, clean core alerts, balanced MW/logP/TPSA, and reasonable QED.  
**Liability:** ADMET-AI predicts high DILI risk and only moderate permeability. Exact supplier lookup did not recover the parent, but close Enamine REAL analogs were found.

---

### 2. ZINCox0000081DUA / Z6615017782

| Field | Value |
|---|---:|
| Dataset No. | 397 |
| Ki | **0.95 µM** |
| Cocrystal | 9DHL |
| DOCK score | -85.43 |
| Global rank | 8,574 |
| MW / cLogP / TPSA | 366.8 / 2.76 / 86.7 |
| QED | **0.874** |
| PAINS/BRENK/NIH | 0 / 0 / 0 |
| ADMET solubility | -3.83 |
| Caco2 | -4.81 |
| hERG | 0.352 |
| AMES | **0.014** |
| DILI | 0.892 |

**Why prioritize:** Submicromolar activity, cocrystal validation, excellent QED, clean PAINS/BRENK/NIH profile, and low predicted AMES risk.  
**Liability:** High predicted DILI risk and moderate solubility. Exact supplier lookup did not recover the parent, but close make-on-demand analogs were found.

---

### 3. ZINCnA000006ySao / Z6615022372

| Field | Value |
|---|---:|
| Dataset No. | 8 |
| Ki | **0.98 µM** |
| DOCK score | -94.83 |
| Global rank | 68 |
| MW / cLogP / TPSA | 373.9 / 3.03 / 83.5 |
| QED | 0.843 |
| PAINS/BRENK/NIH | 0 / 0 / 0 |
| Broader alert | CHEMBL_LINT thionyl-like alert |
| ADMET solubility | -3.73 |
| Caco2 | -4.83 |
| hERG | 0.426 |
| AMES | 0.030 |
| DILI | 0.800 |

**Why prioritize:** Strong activity, excellent original docking rank, clean core alerts, good QED and property balance.  
**Liability:** Broader structural-alert flag for thionyl/sulfoxide motif; DILI still elevated; hERG risk moderate. Similar make-on-demand analogs were found.

---

### 4. ZINClm00000kezXr / Z2775043007

| Field | Value |
|---|---:|
| Dataset No. | 499 |
| Ki | 30.78 µM |
| DOCK score | -84.82 |
| Global rank | 11,348 |
| MW / cLogP / TPSA | 333.8 / 1.62 / 84.9 |
| QED | **0.878** |
| PAINS/BRENK/NIH | 0 / 0 / 0 |
| ADMET solubility | **-3.00** |
| Caco2 | -4.80 |
| hERG | **0.060** |
| AMES | 0.119 |
| DILI | 0.895 |

**Why prioritize:** Best developability-looking profile among ADMET-evaluated hits: low MW, low logP, high QED, clean alerts, better predicted solubility, and very low hERG risk.  
**Liability:** Weaker potency than the submicromolar series and still high predicted DILI risk.

---

### 5. ZINCpv0000009ARJ / Z6615022433

| Field | Value |
|---|---:|
| Dataset No. | 22 |
| Ki | 13.57 µM |
| DOCK score | -92.28 |
| Global rank | 212 |
| MW / cLogP / TPSA | 366.4 / 2.60 / 95.9 |
| QED | 0.867 |
| PAINS/BRENK/NIH | 0 / 0 / 0 |
| Supplier lookup | Exact Enamine REALDB hit |

**Why prioritize:** Good potency, excellent docking rank, high QED, clean core alert profile, and exact make-on-demand availability.  
**Liability:** ADMET-AI call did not complete for this molecule, so toxicity/permeability assessment is incomplete.

---

### 6. ZINCnx000002sjNF / Z2610488449

| Field | Value |
|---|---:|
| Dataset No. | 549 |
| Ki | 13.80 µM |
| DOCK score | -84.60 |
| Global rank | 12,503 |
| MW / cLogP / TPSA | 315.3 / 2.72 / 104.5 |
| QED | 0.787 |
| PAINS/BRENK/NIH | 0 / 0 / 0 |
| Supplier lookup | Exact Enamine REALDB hit |

**Why prioritize:** Structurally differentiated from the dominant phenolic sulfonamide series, clean alerts, good MW/logP, and exact make-on-demand availability.  
**Liability:** Only mid-micromolar activity; ADMET-AI call did not complete, so should be profiled experimentally.

---

### 7. ZINCnO00000dMi90 / Z6615017509

| Field | Value |
|---|---:|
| Dataset No. | 131 |
| Ki | **0.86 µM** |
| Cocrystal | 9C6P |
| DOCK score | -88.08 |
| Global rank | 2,216 |
| MW / cLogP / TPSA | 389.3 / 4.42 / 79.3 |
| QED | 0.695 |
| PAINS/BRENK/NIH | 0 / 0 / 0 |

**Why keep:** Potent and structurally validated by cocrystal structure.  
**Why not top-ranked for developability:** Higher lipophilicity, dichloro/benzothiazole aromatic burden, lower QED, and incomplete ADMET-AI output.

---

### 8. ZINCoM00000e5aKW / Z6615016774

| Field | Value |
|---|---:|
| Dataset No. | 530 |
| Ki | 4.64 µM |
| DOCK score | -84.69 |
| Global rank | 11,997 |
| MW / cLogP / TPSA | 367.8 / 4.25 / 79.5 |
| QED | 0.722 |
| PAINS/BRENK/NIH | 0 / 0 / 0 |
| ADMET solubility | **-4.82** |
| hERG | 0.386 |
| AMES | 0.023 |
| DILI | **0.943** |
| PPBR | ~99.9% |

**Why keep:** Good potency and clean core alert profile.  
**Why deprioritize:** Poor predicted solubility, very high predicted DILI risk, high protein binding, and high lipophilicity.

---

## Main liabilities that deprioritized other active compounds

### 1. Structural-alert burden

Among 298 hits:

- **42** had PAINS alerts
- **45** had BRENK alerts
- **84** had at least one PAINS/BRENK/NIH alert

Common BRENK alert classes included:

- Long aliphatic chains
- β-keto/anhydride motifs
- Catechols
- Nitro / oxygen–nitrogen single-bond motifs
- Halogenated-ring alerts
- Isolated alkenes

These were deprioritized because they increase risk of assay interference, instability, redox activity, or nonspecific binding.

### 2. High predicted DILI risk

For the ADMET-AI-evaluated representatives, DILI probabilities were frequently high:

| Compound | DILI |
|---|---:|
| ZINCox000008HLjQ | 0.929 |
| ZINCox0000081DUA | 0.892 |
| ZINCnA000006ySao | 0.800 |
| ZINClm00000kezXr | 0.895 |
| ZINCoM00000e5aKW | 0.943 |

This is the largest cross-series developability concern.

### 3. Solubility and lipophilicity

Several potent sulfonamide hits have acceptable but not ideal solubility. More negative AqSolDB values indicate lower predicted solubility.

Examples:

- ZINCoM00000e5aKW: solubility **-4.82**, cLogP **4.25**
- ZINCpH000009MPuP: solubility **-4.13**, cLogP **3.77**
- ZINCnO00000dMi90: cLogP **4.42**

I deprioritized high-logP aromatic sulfonamides unless potency or structural validation was compelling.

### 4. hERG / membrane-liability signals

Most top candidates were not extreme hERG risks, but some showed moderate-to-high predicted hERG probabilities:

- ZINCpH000009MPuP: hERG **0.680**
- ZINCnA000006ySao: hERG **0.426**
- ZINCoM00000e5aKW: hERG **0.386**

ZINClm00000kezXr was notably better on this metric, with hERG **0.060**.

### 5. CYP and protein-binding liabilities

Several lipophilic sulfonamide hits showed elevated CYP inhibition/substrate probabilities and high predicted protein binding. For example:

- ZINCoM00000e5aKW: PPBR ~**99.9%**
- ZINCpH000009MPuP: broad CYP/P-gp liability signals
- ZINCox0000081DUA: high CYP2C19/CYP2C9 probabilities

These liabilities suggest possible metabolic and DDI risk.

### 6. Supplier availability

Exact supplier lookup was selective:

- Exact Enamine REALDB hits found for:
  - **ZINCpv0000009ARJ**
  - **ZINCnx000002sjNF**
- Close make-on-demand analogs found for:
  - **ZINCox000008HLjQ**
  - **ZINCox0000081DUA**
  - **ZINCnA000006ySao**

Compounds with no exact or close analog availability were deprioritized unless they were highly potent or cocrystal-validated.

---

## Recommended follow-up panel

If selecting a practical next set, I would advance:

1. **ZINCox000008HLjQ** — best potency; clean alerts; analogs available.
2. **ZINCox0000081DUA** — submicromolar, cocrystal-validated, high QED.
3. **ZINCnA000006ySao** — submicromolar and very highly ranked originally; monitor sulfoxide/thionyl liability.
4. **ZINClm00000kezXr** — best ADMET-looking backup despite weaker potency.
5. **ZINCpv0000009ARJ** — good potency, clean properties, exact make-on-demand availability.
6. **ZINCnx000002sjNF** — structurally diverse, clean, exact availability.
7. **ZINCnO00000dMi90** — potent/cocrystal-validated but more lipophilic.
8. **ZINCoM00000e5aKW** — potent backup, but solubility/DILI/PPBR liabilities.

Overall, the most attractive series remains the **phenolic sulfonamide active-site binder class**, but the next optimization cycle should explicitly address **DILI risk, solubility, protein binding, and aromatic/halogen load** while retaining the AmpC active-site interaction pattern.