## AmpC hit ADMET comparison

ADMET-AI returned all requested endpoint predictions for **all 50 compounds** in `ampc_ligands.csv`; none were missing or failed. These are *in-silico* assessments, not measured properties or evidence of AmpC potency.

**How to read the results.** Solubility is log₁₀(mol/L): a higher, less-negative value is better. Caco-2 permeability is log₁₀(Papp in cm/s): higher is generally better for intestinal uptake. HIA is a 0–1 score for the absorbed class, **not the percentage absorbed**; higher is favorable. Hepatocyte and microsomal intrinsic clearances are in µL/min/10⁶ cells and µL/min/mg microsomal protein, respectively; lower generally favors metabolic stability. hERG, AMES and DILI are 0–1 adverse-class scores; **lower is favorable**. They are risk predictions, not measured inhibition, mutagenicity or clinical-event rates.

| Compound | Solubility | HIA | Caco-2 | Hep. CL | Mic. CL | hERG | AMES | DILI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Z6615179000 | −4.08 | 1.00 | −4.74 | 64.23 | 57.76 | 0.15 | 0.36 | 0.75 |
| Z2940604667 | −4.30 | 1.00 | −4.90 | 79.55 | 64.49 | 0.52 | 0.26 | 0.96 |
| Z6615022370 | −2.82 | 0.91 | −5.27 | 28.39 | 18.13 | 0.14 | 0.14 | 0.98 |
| Z6615022372 | −3.73 | 1.00 | −4.83 | 49.06 | 32.38 | 0.43 | 0.03 | 0.80 |
| Z6615022373 | −3.03 | 0.92 | −5.18 | 24.00 | 11.91 | 0.16 | 0.05 | 0.95 |
| **Z6615022375** | **−2.51** | **0.94** | **−5.12** | **18.18** | **9.24** | **0.18** | **0.04** | **0.95** |
| Z6615019960 | −3.95 | 0.95 | −5.22 | 18.62 | 7.21 | 0.20 | 0.01 | 0.93 |
| Z6615022384 | −3.45 | 1.00 | −5.01 | 47.16 | 28.92 | 0.41 | 0.01 | 0.85 |
| Z6615022388 | −3.36 | 0.93 | −5.19 | 22.52 | 16.71 | 0.27 | 0.04 | 0.95 |
| **Z6615022393** | **−3.64** | **1.00** | **−4.73** | **28.22** | **16.59** | **0.17** | **0.01** | **0.93** |
| Z6615022396 | −3.77 | 1.00 | −4.63 | 118.38 | 100.81 | 0.29 | 0.05 | 0.75 |
| Z6615022408 | −3.47 | 0.90 | −5.18 | 42.58 | 38.55 | 0.36 | 0.08 | 0.86 |
| Z6615022433 | −4.09 | 1.00 | −4.78 | 52.61 | 35.61 | 0.26 | 0.01 | 0.93 |
| Z6615022422 | −4.14 | 1.00 | −4.62 | 86.77 | 68.07 | 0.44 | 0.49 | 0.89 |
| Z6615022436 | −3.72 | 1.00 | −4.85 | 91.48 | 78.12 | 0.11 | 0.40 | 0.96 |
| Z6615022442 | −4.75 | 1.00 | −4.80 | 84.56 | 65.56 | 0.57 | 0.03 | 0.90 |
| Z2940321940 | −4.93 | 1.00 | −4.69 | 62.84 | 48.36 | 0.37 | 0.01 | 0.95 |
| **Z6615022459** | **−2.87** | **0.95** | **−5.06** | **24.03** | **9.15** | **0.26** | **0.03** | **0.94** |
| Z6615022462 | −4.82 | 1.00 | −4.54 | 82.79 | 61.38 | 0.57 | 0.10 | 0.87 |
| Z6615022471 | −4.17 | 1.00 | −4.82 | 42.06 | 32.52 | 0.45 | 0.06 | 0.78 |
| Z2940322517 | −4.75 | 1.00 | −5.18 | 29.24 | 13.99 | 0.18 | 0.00 | 0.99 |
| **Z6615019989** | **−2.64** | **1.00** | **−5.39** | **43.84** | **32.39** | **0.33** | **0.01** | **0.90** |
| Z6615014427 | −3.42 | 0.97 | −5.22 | 32.42 | 18.77 | 0.32 | 0.02 | 0.97 |
| Z2940602274 | −4.95 | 1.00 | −4.87 | 36.94 | 30.19 | 0.53 | 0.02 | 0.95 |
| **Z6615014448** | **−3.01** | **0.97** | **−5.24** | **29.86** | **19.65** | **0.26** | **0.04** | **0.91** |
| Z6615072286 | −3.70 | 0.93 | −5.33 | 31.25 | 27.87 | 0.33 | 0.56 | 0.95 |
| Z6615014467 | −3.33 | 0.87 | −5.14 | 39.03 | 24.91 | 0.23 | 0.27 | 0.97 |
| Z6615014474 | −4.50 | 0.96 | −4.92 | 40.29 | 29.55 | 0.20 | 0.22 | 0.99 |
| Z6615014498 | −2.15 | 0.98 | −5.76 | 17.85 | 13.39 | 0.08 | 0.04 | 0.96 |
| Z6615020024 | −4.32 | 1.00 | −5.03 | 106.55 | 90.45 | 0.52 | 0.08 | 0.84 |
| Z6615020027 | −5.21 | 1.00 | −4.76 | 67.21 | 65.22 | 0.64 | 0.04 | 0.83 |
| Z4556474285 | −3.38 | 1.00 | −4.99 | 55.07 | 48.93 | 0.07 | 0.48 | 0.90 |
| Z6615020040 | −3.84 | 1.00 | −4.87 | 70.21 | 48.72 | 0.70 | 0.08 | 0.78 |
| **Z6615014517** | **−2.52** | **0.92** | **−5.16** | **25.73** | **9.28** | **0.11** | **0.04** | **0.95** |
| **Z6615014525** | **−2.69** | **0.95** | **−5.12** | **26.99** | **11.55** | **0.11** | **0.03** | **0.93** |
| Z2940315175 | −4.17 | 1.00 | −4.89 | 29.62 | 18.86 | 0.33 | 0.01 | 0.92 |
| Z2940321111 | −4.53 | 1.00 | −4.87 | 37.97 | 28.59 | 0.35 | 0.01 | 0.96 |
| **Z2774549939** | **−2.74** | **1.00** | **−5.24** | **41.04** | **28.89** | **0.24** | **0.08** | **0.89** |
| **Z3523549303** | **−3.39** | **0.91** | **−5.14** | **10.13** | **5.88** | **0.30** | **0.26** | **0.62** |
| Z6615020105 | −4.64 | 1.00 | −4.84 | 74.41 | 61.12 | 0.55 | 0.04 | 0.82 |
| **Z6615020109** | **−2.38** | **0.87** | **−5.69** | **8.99** | **4.11** | **0.04** | **0.17** | **0.89** |
| Z6615014610 | −4.33 | 1.00 | −4.89 | 49.12 | 40.15 | 0.32 | 0.02 | 0.95 |
| Z6615014622 | −3.08 | 0.91 | −5.26 | 34.95 | 21.29 | 0.24 | 0.05 | 0.95 |
| Z6615014630 | −3.77 | 1.00 | −4.98 | 79.28 | 63.55 | 0.55 | 0.08 | 0.59 |
| Z6615017387 | −4.47 | 1.00 | −4.91 | 66.93 | 50.37 | 0.56 | 0.25 | 0.89 |
| Z6615014657 | −3.11 | 1.00 | −4.76 | 72.80 | 59.64 | 0.15 | 0.12 | 0.83 |
| Z6615017403 | −5.01 | 1.00 | −4.84 | 93.23 | 79.90 | 0.32 | 0.01 | 0.96 |
| Z6615014672 | −2.30 | 0.79 | −5.33 | 25.46 | 15.47 | 0.08 | 0.23 | 0.87 |
| Z6615014692 | −4.03 | 1.00 | −4.83 | 45.42 | 28.11 | 0.28 | 0.01 | 0.88 |
| Z6615017422 | −4.13 | 1.00 | −4.74 | 63.55 | 53.44 | 0.68 | 0.05 | 0.88 |

**Shortlist:** The ten **bold** compounds offer different useful compromises, not ten clean ADMET profiles. Z6615022375, Z6615014517 and Z6615014525 combine relatively good predicted solubility and low clearance with low hERG and AMES scores; Z6615022459 and Z6615014448 provide similar alternatives. Z6615022393 trades some solubility for better Caco-2 permeability and low hERG/AMES scores. Z2774549939 and Z6615019989 offer good predicted solubility, though the latter has weaker Caco-2 permeability. Z3523549303 has one of the lowest DILI scores and low clearance, **but** its AMES score of 0.26 warrants follow-up. Z6615020109 has the lowest clearance and hERG score, **but** its Caco-2 prediction is especially poor.

**Main exclusions and next step:** The better-soluble Z6615014498 was left out chiefly for Caco-2 −5.76 and DILI 0.96. Z6615014630 has the lowest DILI score (0.59), but hERG 0.55 and hepatocyte clearance 79.28 weaken its balance. Z6615022396 has favorable Caco-2 and DILI relative to many hits, but the highest clearance. Z6615022422, Z6615022436, Z6615072286 and Z4556474285 have notably elevated AMES scores; several poorly soluble compounds also carry elevated hERG or clearance. **Every compound has a DILI score above 0.5**, including the shortlist. Confirmatory solubility, permeability, clearance, hERG, AMES and liver-toxicity assays are therefore needed before advancing any hit.