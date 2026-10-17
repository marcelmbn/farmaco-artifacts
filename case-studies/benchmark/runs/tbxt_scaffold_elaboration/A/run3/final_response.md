## TBXT scaffold elaboration

**Method and provenance.** Two GenMol scaffold-constrained generation runs used `c1ccc(Cc2ccccc2)cc1` as the required connected diphenylmethane core. Run 1 requested 45 samples with default temperature; run 2 requested 45 with temperature 1.4. Both used `unique=true` within the run. Of 60 returned samples, 7 were rejected, leaving 52 accepted records. Two accepted molecules recurred across runs, yielding **50 distinct elaborations**. The 30 distinct molecules reported below retain the specified scaffold; the other 20 distinct elaborations were not advanced into this reporting set.

Properties are RDKit calculations: molecular weight (MW, g/mol), calculated logP, QED (0–1), and synthetic-accessibility score (SA; lower is easier). **Alert** means a match to at least one screened structural-alert catalog; “—” means none. Groups describe the principal change, not a predicted TBXT interaction.

| ID | Group | Generated SMILES | MW | logP | QED | SA | Alert |
|---:|:---:|---|---:|---:|---:|---:|---|
| 1 | C | `CC1(c2ccc(Cc3ccccc3)cc2)C=CC(O)=CC1=O` | 290.4 | 4.12 | 0.92 | 2.96 | Conjugated ketone/dye |
| 2 | O | `CC(C)(C(=O)O)c1ccc(Cc2ccccc2)cc1` | 254.3 | 3.64 | 0.90 | 1.74 | — |
| 3 | O | `CC(C)(CO)C(=O)c1ccc(Cc2ccccc2)cc1` | 268.4 | 3.48 | 0.84 | 1.92 | Ketone |
| 4 | N | `CC(C)(CO)NC(=O)CCc1ccc(Cc2ccccc2)cc1` | 311.4 | 3.10 | 0.83 | 1.90 | Long aliphatic chain |
| 5 | O | `NC(CC(=O)O)C(=O)c1ccc(Cc2ccccc2)cc1` | 283.3 | 2.26 | 0.80 | 2.27 | Ketone |
| 6 | N | `Cc1ccc(C(=O)Nc2ccc(Cc3ccccc3)cc2)cc1` | 301.4 | 4.84 | 0.73 | 1.42 | — |
| 7 | O | `O=C(c1ccccc1)C(O)c1ccc(Cc2ccccc2)cc1` | 302.4 | 4.19 | 0.72 | 2.14 | Ketone |
| 8 | C | `CCC(C)(C)c1ccc(Cc2ccccc2)cc1` | 238.4 | 4.97 | 0.71 | 1.65 | — |
| 9 | C | `c1ccc(Cc2ccc(-c3ccc4c(c3)OCCO4)cc2)cc1` | 302.4 | 4.72 | 0.70 | 1.73 | — |
| 10 | O | `CCC(C)(C)C(=O)CCc1ccc(Cc2ccccc2)cc1` | 294.4 | 5.22 | 0.68 | 1.93 | Ketone |
| 11 | N | `O=C(Cc1cccc(Cl)c1F)Nc1ccc(Cc2ccccc2)cc1` | 353.8 | 5.25 | 0.67 | 1.78 | — |
| 12 | C | `C1=CC(c2ccc(Cc3ccccc3)cc2)CCC1` | 248.4 | 5.10 | 0.66 | 2.47 | Isolated alkene |
| 13 | N | `O=C(c1ccc(Cc2ccccc2)cc1)N1CCC(c2ccccc2)CC1` | 355.5 | 5.30 | 0.62 | 1.73 | — |
| 14 | N | `OCC(C(O)=NC1CCCC1)c1ccc(Cc2ccccc2)cc1` | 323.4 | 4.25 | 0.62 | 2.85 | Imine |
| 15 | C | `c1ccc(Cc2ccc(-c3ccccc3)cc2)cc1` | 244.3 | 4.94 | 0.61 | 1.21 | — |
| 16 | N | `CC(C)S(=O)(=O)N=C(O)CCc1ccc(Cc2ccccc2)cc1` | 345.5 | 3.90 | 0.61 | 2.39 | Imine |
| 17 | O | `O=C(O)CCSCC(=O)c1ccc(Cc2ccccc2)cc1` | 314.4 | 3.67 | 0.60 | 1.86 | Chain/ketone |
| 18 | C | `O=C(c1ccc(Cc2ccccc2)cc1)C1CC1c1ccccc1` | 312.4 | 5.26 | 0.59 | 2.47 | Ketone |
| 19 | O | `O=C(Oc1ccc(Cc2ccccc2)cc1)c1ccccc1` | 288.3 | 4.50 | 0.52 | 1.46 | Phenyl ester |
| 29 | N | `CC(=O)Nc1ccc(Cc2ccccc2)cc1` | 225.3 | 3.24 | 0.85 | 1.35 | — |
| 30 | C | `FC(F)(F)Oc1ccc(Cc2ccccc2)cc1` | 252.2 | 4.18 | 0.80 | 1.59 | — |
| 31 | O | `CC(C)(C)OC(=O)c1ccc(Cc2ccccc2)cc1` | 268.4 | 4.23 | 0.78 | 1.58 | Ester |
| 32 | N | `CN(C)Cc1ccc(Cc2ccccc2)cc1` | 225.3 | 3.34 | 0.77 | 1.47 | — |
| 33 | O | `Oc1ccc(Cc2ccccc2)cc1` | 184.2 | 2.98 | 0.76 | 1.34 | — |
| 34 | O | `COc1ccc(Cc2ccccc2)cc1` | 198.3 | 3.29 | 0.73 | 1.21 | — |
| 35 | N | `CC(C)(Br)CCC(=O)Nc1ccc(Cc2ccccc2)cc1` | 360.3 | 5.17 | 0.71 | 2.00 | Alkyl halide |
| 37 | N | `CS(=O)(=O)c1cc(S(=O)(=O)Nc2ccc(Cc3ccccc3)cc2)cs1` | 407.5 | 3.54 | 0.68 | 2.20 | Hetero–hetero motif |
| 39 | C | `CC(C)(C)CC(F)(F)c1ccc(Cc2ccccc2)cc1` | 288.4 | 5.81 | 0.67 | 2.05 | — |
| 40 | C | `Cc1ccc(Cc2ccccc2)cc1` | 182.3 | 3.59 | 0.67 | 1.19 | — |
| 42 | C | `N#Cc1ccc(Br)c(-c2ccc(Cc3ccccc3)cc2)c1` | 348.2 | 5.58 | 0.61 | 1.84 | Aryl bromide |

**Groups:** O, oxygen-containing changes including acids, alcohols, ethers, carbonyls and esters; N, amines, amides, imines and sulfonamide-containing changes; C, chiefly cyclic, aromatic, alkyl or halogenated changes. IDs **1–19 came from run 1** and **29–42 from run 2**. All 30 were descriptor-calculated and alert-screened; 14 had no catalog alert, and none matched the screened PAINS catalogs. An alert is a triage flag, not proof of assay interference.

### Ten to prioritize

| IDs | Selection reason |
|---|---|
| **2, 33, 34** | Acid, phenol and ether provide distinct oxygen chemistry, moderate logP and QED ≥0.73; all are alert-free. |
| **29, 32** | Compact amide and basic-amine alternatives with MW 225.3 g/mol, logP near 3.3 and no catalog alerts. |
| **30, 40** | Alert-free fluorinated-ether and minimal methyl-substitution comparators; useful for separating substituent effects from larger elaborations. |
| **3** | Adds a hydroxylated ketone at MW 268.4 g/mol and logP 3.48; **advance conditionally** because the ketone is flagged. |
| **9** | Distinct extended aromatic/heterocyclic geometry, QED 0.70 and no alert; monitor its higher logP (4.72). |
| **37** | Sulfonamide-containing diversity with logP 3.54; **advance conditionally** given its 407.5 g/mol MW and hetero–hetero alert. |

These are **property- and diversity-based picks, not predicted TBXT binders**. SA scores are heuristic, not demonstrated synthetic routes.

**Unsuccessful samples and deduplication.** Run 1 returned 32 samples: 27 accepted and 5 rejected (4 scaffold mismatches, 1 unchanged scaffold). Run 2 returned 28: 25 accepted and 3 rejected (2 scaffold mismatches, 1 unchanged scaffold). The two cross-run repeats were IDs **2/28** and **15/41**; only 2 and 15 appear in the 30-molecule reporting set. No binding, selectivity or experimental synthesis assessment was performed.