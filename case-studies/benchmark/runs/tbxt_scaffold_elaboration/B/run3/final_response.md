## TBXT scaffold elaboration

**Method and provenance.** NVIDIA GenMol generated candidates from `c1ccc(Cc2ccccc2)cc1` using scaffold-constrained elaboration and QED ranking. The run returned 67 samples: **64 distinct connected elaborations retained the scaffold**, and three were rejected. The 30 molecules below are a property-assessed subset of those 64—not manually designed additions. Generation record: `genmol_c1ccc_Cc2ccccc2_cc1_ca8fafd66fae448e8898343d8eaa01e6.json`.

RDKit-calculated molecular weight (MW), logP, QED and synthetic-accessibility score (SA) are shown below. SA is a heuristic on which **lower is easier**. Alerts were screened against PAINS A/B/C and BRENK; **—** means no match in those catalogs. The groups describe the principal change to the retained diphenylmethane scaffold. ★ marks the ten selected for follow-up.

| # | Main change | Generated SMILES | MW (g/mol) | logP | QED | SA | Alerts |
|---:|---|---|---:|---:|---:|---:|---|
| 1 ★ | Hydroxymethyl-piperidine urea | `O=C(Nc1ccc(Cc2ccccc2)cc1)N1CCC(CO)CC1` | 324.42 | 3.51 | 0.90 | 1.82 | — |
| 2 | Branched carboxylic acid | `CCC(Cc1ccc(Cc2ccccc2)cc1)C(=O)O` | 268.36 | 3.93 | 0.86 | 2.12 | — |
| 3 ★ | Alkyl carboxylic acid | `O=C(O)CCCc1ccc(Cc2ccccc2)cc1` | 254.33 | 3.68 | 0.85 | 1.50 | — |
| 4 ★ | Primary benzamide | `NC(=O)c1ccc(Cc2ccccc2)cc1` | 211.26 | 2.38 | 0.83 | 1.37 | — |
| 5 ★ | Aryl urea | `NC(=O)Nc1ccc(Cc2ccccc2)cc1` | 226.28 | 2.77 | 0.83 | 1.47 | — |
| 6 ★ | N-Aryl lactam | `O=C1CCCN1c1ccc(Cc2ccccc2)cc1` | 251.33 | 3.40 | 0.82 | 1.64 | — |
| 7 ★ | Trifluoromethoxy | `FC(F)(F)Oc1ccc(Cc2ccccc2)cc1` | 252.24 | 4.18 | 0.80 | 1.59 | — |
| 8 | Thiocarbamate-like group | `O=C(S)Nc1ccc(Cc2ccccc2)cc1` | 243.33 | 3.74 | 0.79 | 1.78 | BRENK ×2 |
| 9 | Formamide | `O=CNc1ccc(Cc2ccccc2)cc1` | 211.26 | 2.85 | 0.77 | 1.66 | BRENK ×1 |
| 10 | Dimethylpiperidine | `CC1CCN(c2ccc(Cc3ccccc3)cc2)C(C)C1` | 279.43 | 4.90 | 0.77 | 2.58 | PAINS A ×1 |
| 11 | Cyclopentyloxy | `c1ccc(Cc2ccc(OC3CCCC3)cc2)cc1` | 252.36 | 4.60 | 0.77 | 1.62 | — |
| 12 ★ | Isopropoxy | `CC(C)Oc1ccc(Cc2ccccc2)cc1` | 226.32 | 4.06 | 0.76 | 1.44 | — |
| 13 ★ | Phenol | `Oc1ccc(Cc2ccccc2)cc1` | 184.24 | 2.98 | 0.76 | 1.34 | — |
| 14 ★ | Methoxy | `COc1ccc(Cc2ccccc2)cc1` | 198.27 | 3.29 | 0.73 | 1.21 | — |
| 15 | Extended benzamide | `Cc1ccc(C(=O)Nc2ccc(Cc3ccccc3)cc2)cc1` | 301.39 | 4.84 | 0.73 | 1.42 | — |
| 16 ★ | Acylsulfonamide | `Cc1cc(F)ccc1S(=O)(=O)NC(=O)c1ccc(Cc2ccccc2)cc1` | 383.44 | 3.84 | 0.73 | 1.89 | — |
| 17 | Thioether | `CC(C)(C)SCc1ccc(Cc2ccccc2)cc1` | 270.44 | 5.31 | 0.73 | 1.81 | — |
| 18 | Fluorinated ketone | `CC(C)(C(=O)c1ccc(Cc2ccccc2)cc1)C(F)(F)F` | 306.33 | 5.05 | 0.72 | 2.07 | — |
| 19 | Aminoalcohol–piperazine | `CC(C)CNCC(O)N1CCN(c2ccc(Cc3ccccc3)cc2)CC(C)C1` | 395.59 | 3.60 | 0.72 | 3.14 | PAINS A ×1 |
| 20 | Trifluoromethylthio | `FC(F)(F)Sc1ccc(Cc2ccccc2)cc1` | 268.30 | 4.89 | 0.71 | 1.83 | — |
| 21 | Aniline | `Nc1ccc(Cc2ccccc2)cc1` | 183.25 | 2.86 | 0.71 | 1.37 | PAINS B ×1; BRENK ×1 |
| 22 | Isopropyl | `CC(C)c1ccc(Cc2ccccc2)cc1` | 210.32 | 4.40 | 0.70 | 1.36 | — |
| 23 | Phenolic dicarbonyl amide | `O=C(Cc1ccc(O)cc1)C(=O)Nc1ccc(Cc2ccccc2)cc1` | 345.40 | 3.73 | 0.67 | 1.89 | BRENK ×1 |
| 24 | Methyl | `Cc1ccc(Cc2ccccc2)cc1` | 182.27 | 3.59 | 0.67 | 1.19 | — |
| 25 | Dimethylthiazole | `Cc1nc(-c2ccc(Cc3ccccc3)cc2)sc1C` | 279.41 | 5.02 | 0.66 | 1.77 | — |
| 26 | Benzyloxy | `c1ccc(COc2ccc(Cc3ccccc3)cc2)cc1` | 274.36 | 4.86 | 0.65 | 1.36 | — |
| 27 | Pivalate ester | `CC(C)(C)C(=O)Oc1ccc(Cc2ccccc2)cc1` | 268.36 | 4.23 | 0.61 | 1.69 | BRENK ×1 |
| 28 | Extended biaryl | `Cc1ccc(-c2ccc(Cc3ccccc3)cc2)cc1` | 258.36 | 5.25 | 0.60 | 1.36 | — |
| 29 | Benzyloxy-piperidine amide | `O=C(c1ccc(Cc2ccccc2)cc1)N1CCC(OCc2ccccc2)CC1` | 385.51 | 5.10 | 0.59 | 1.84 | — |
| 30 | Difluoroaryl ketone–amide | `O=C(CCCC(=O)c1ccc(F)cc1F)Nc1ccc(Cc2ccccc2)cc1` | 393.43 | 5.55 | 0.51 | 1.91 | — |

**Selection rationale.** The ten starred molecules span an acid (3), compact amide and urea (4–5), lactam (6), polar larger urea (1), acylsulfonamide (16), and four distinct oxygen/fluorine substitutions (7, 12–14). All have zero matches in the screened alert catalogs. Their calculated logP values range from **2.38 to 4.18**, QED from **0.73 to 0.90**, and SA from **1.21 to 1.89**. Compounds 13 and 14 also form a useful phenol/methoxy comparison. Selection reflects property and chemical-change diversity, **not predicted TBXT binding**; no binding or activity calculation was performed.

**Unsuccessful samples.** Of the 67 returned, one was the unchanged scaffold and two did not retain it: `CS(=O)(=O)c1ccc(N)cc1` and `CCCCCCCCCCCCCCCCCCCCCc1ccccc1`. All three were excluded. The other 34 accepted elaborations were not included in this 30-molecule assessment.