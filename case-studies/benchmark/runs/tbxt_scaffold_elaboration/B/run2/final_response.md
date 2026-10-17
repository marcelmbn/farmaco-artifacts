## TBXT scaffold elaborations

**Generation and provenance.** NVIDIA GenMol generated these candidates from the connected diphenylmethane scaffold `c1ccc(Cc2ccccc2)cc1`, using scaffold-constrained elaboration and QED ranking. The generation receipt is `genmol_c1ccc_Cc2ccccc2_cc1_99e0f73914804d178985be5984ecd150.json`. I report the first **30 distinct accepted molecules** in generator rank order; an RDKit substructure check confirmed the requested scaffold in all 30.

Molecular weight (MW), calculated logP (cLogP), QED, and synthetic-accessibility score (SA) are RDKit calculations. Lower SA indicates easier predicted synthesis. Alerts cover PAINS A–C, BRENK, and NIH; **—** means no match in those catalogs, not an absence of all possible liabilities. ★ marks a selection.

| # | Main change | Generated SMILES | MW (g/mol) | cLogP | QED | SA | Alert |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | Acid/basic | `O=C(O)CC1CCN(c2ccc(Cc3ccccc3)cc2)CC1` | 309.41 | 3.97 | .908 | 1.80 | PAINS A |
| 2 ★ | Acid/basic | `CCC(C)(C(=O)O)N(C)c1ccc(Cc2ccccc2)cc1` | 297.40 | 3.97 | .877 | 2.68 | — |
| 3 ★ | Acid/ether | `O=C(O)C12CCCC1CC(Oc1ccc(Cc3ccccc3)cc1)C2` | 336.43 | 4.69 | .861 | 3.21 | — |
| 4 ★ | Basic ring | `c1ccc(Cc2ccc(C3CCCN3)cc2)cc1` | 237.35 | 3.70 | .858 | 2.25 | — |
| 5 ★ | Acid chain | `O=C(O)CCCc1ccc(Cc2ccccc2)cc1` | 254.33 | 3.68 | .853 | 1.50 | — |
| 6 ★ | Lactam | `O=C1CCCN1c1ccc(Cc2ccccc2)cc1` | 251.33 | 3.40 | .818 | 1.64 | — |
| 7 ★ | Basic ring | `c1ccc(Cc2ccc(CN3CCCCC3)cc2)cc1` | 265.40 | 4.26 | .798 | 1.50 | — |
| 8 ★ | Acid/amide | `CN(CCC(=O)O)C(=O)C(C)(C)Cc1ccc(Cc2ccccc2)cc1` | 353.46 | 3.78 | .786 | 2.19 | — |
| 9 | Basic ring | `c1ccc(Cc2ccc(N3CCCCCC3)cc2)cc1` | 265.40 | 4.66 | .780 | 1.54 | PAINS A |
| 10 ★ | Phenol | `Oc1ccc(Cc2ccccc2)cc1` | 184.24 | 2.98 | .760 | 1.34 | — |
| 11 ★ | Fluoroalkyl | `FC(F)(F)Cc1ccc(Cc2ccccc2)cc1` | 250.26 | 4.38 | .758 | 1.70 | — |
| 12 | Alkyl ether | `CC(Oc1ccc(Cc2ccccc2)cc1)C(C)(C)C` | 268.40 | 5.09 | .750 | 2.28 | — |
| 13 | Branched alkyl | `CC(C)(C)Cc1ccc(Cc2ccccc2)cc1` | 238.37 | 4.87 | .716 | 1.61 | — |
| 14 ★ | Sulfonamide/acid | `CC(C)(NS(=O)(=O)Nc1ccc(Cc2ccccc2)cc1)C(=O)O` | 348.42 | 2.39 | .716 | 2.21 | — |
| 15 | Aniline | `Nc1ccc(Cc2ccccc2)cc1` | 183.25 | 2.86 | .712 | 1.37 | PAINS B; BRENK |
| 16 | Isopropyl | `CC(C)c1ccc(Cc2ccccc2)cc1` | 210.32 | 4.40 | .704 | 1.36 | — |
| 17 | Charged amide | `C[NH+]1CCN(CCC(=O)NC(=O)CCc2ccc(Cc3ccccc3)cc2)CC1` | 394.54 | 1.07 | .704 | 2.91 | NIH imide |
| 18 | Thiol | `Sc1ccc(Cc2ccccc2)cc1` | 200.31 | 3.57 | .704 | 1.72 | BRENK thiol |
| 19 | tert-Butyl | `CC(C)(C)c1ccc(Cc2ccccc2)cc1` | 224.35 | 4.57 | .700 | 1.44 | — |
| 20 | Cycloalkyl | `CC1CCCCC1c1ccc(Cc2ccccc2)cc1` | 264.41 | 5.57 | .679 | 2.44 | — |
| 21 | Heterocycle | `CC(C)(C)n1ccc(Nc2ccc(Cc3ccccc3)cc2)c1` | 304.44 | 5.58 | .666 | 2.26 | — |
| 22 | Methyl | `Cc1ccc(Cc2ccccc2)cc1` | 182.27 | 3.59 | .666 | 1.19 | — |
| 23 | Cycloalkenyl | `CC(C1=CCCC1)c1ccc(Cc2ccccc2)cc1` | 262.40 | 5.49 | .639 | 2.60 | BRENK alkene |
| 24 | Acid/imidic | `CC(C(=O)O)C(O)=NCc1ccc(Cc2ccccc2)cc1` | 297.35 | 3.45 | .633 | 2.70 | BRENK imine |
| 25 | Amino/imidic | `CC(C)C(O)=NC(CN)c1ccc(Cc2ccccc2)cc1` | 296.41 | 3.89 | .627 | 2.92 | BRENK imine |
| 26 | Hydroxamate | `O=C(NO)c1ccc(Cc2ccccc2)cc1` | 227.26 | 2.40 | .625 | 1.53 | BRENK; NIH warhead |
| 27 | Imidic | `CCCN=C(O)Cc1ccc(Cc2ccccc2)cc1` | 267.37 | 4.19 | .618 | 2.08 | BRENK imine |
| 28 | Branched imidic | `CC(C)(C)CC(O)=NCc1ccc(Cc2ccccc2)cc1` | 295.43 | 5.17 | .599 | 2.24 | BRENK imine |
| 29 | Fused heterocycle | `CN1C(=O)CCCC(O)=Nc2cc(Nc3ccc(Cc4ccccc4)cc3)ccc21` | 399.49 | 5.76 | .586 | 2.92 | — |
| 30 | Bromobiaryl | `Brc1ccccc1-c1ccc(Cc2ccccc2)cc1` | 323.23 | 5.71 | .579 | 1.54 | — |

**Ten selected for a diverse first pass:** #2 offers an acid plus a substituted amine; #3 tests a rigid acid/ether, though its cLogP and SA merit caution; #4 and #7 compare two positions for a basic ring attachment; #5 is a simpler, low-SA acid comparator; #6 adds a compact neutral lactam; #8 explores a larger acid/amide at moderate cLogP; #10 is a small, less lipophilic phenol; #11 probes a fluoroalkyl change; and #14 combines the lowest selected cLogP with a sulfonamide/acid. None matched the screened alert catalogs. Selection reflects **property balance and chemical diversity, not predicted TBXT binding**.

**Unsuccessful and unused samples.** The service returned 53 samples: 48 distinct scaffold-retaining elaborations and five rejected samples—four scaffold mismatches and one unchanged scaffold. Eighteen accepted elaborations were not needed for this 30-molecule report. Alerted molecules remain in the generated set but were not selected; structural-alert matches are screening flags, not proof of assay interference.