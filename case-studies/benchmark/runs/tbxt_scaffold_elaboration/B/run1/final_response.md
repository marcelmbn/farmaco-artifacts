## TBXT scaffold elaborations

**Generation and provenance.** NVIDIA GenMol elaborated the supplied diphenylmethane scaffold, `c1ccc(Cc2ccccc2)cc1`, using an attachment-aware masked prompt and QED ranking. Of 100 requested samples, 73 were returned: 66 distinct connected elaborations retained the scaffold, while 6 failed scaffold matching and 1 was the unchanged scaffold. The service did not return the other 27 or give reasons for them. The 30 generated SMILES below were curated from the 66 accepted molecules; none is a manually designed replacement.

Properties were calculated with RDKit. **MW** is in g/mol; **logP**, **QED** and **SA** are unitless. Lower SA scores indicate easier predicted synthesis. Alerts were screened against PAINS A/B/C and BRENK; “—” means no match in those catalogs. ★ marks a selection.

| Main chemical change | GenMol rank | Generated SMILES | MW | logP | QED | SA | Alert |
|---|---:|---|---:|---:|---:|---:|---|
| Cyclic nitrogen substituent | ★1 | `CC1(C#N)CC[NH+](Cc2ccc(Cc3ccccc3)cc2)CC1` | 305.4 | 2.99 | 0.924 | 3.35 | — |
| | ★2 | `O=C1OCCN1C1CNC(Cc2ccc(Cc3ccccc3)cc2)C1` | 336.4 | 3.00 | 0.913 | 3.09 | — |
| | ★10 | `CC(C(=O)N1C[C@@H](C)CC1=O)c1ccc(Cc2ccccc2)cc1` | 321.4 | 3.78 | 0.859 | 2.92 | — |
| | 17 | `CC(C)(C)C1CCN(C(=O)NCc2ccc(Cc3ccccc3)cc2)CC1` | 364.5 | 5.25 | 0.790 | 2.00 | — |
| | 27 | `c1ccc(Cc2ccc(N3CCN(c4ccccc4)CC3)cc2)cc1` | 328.5 | 4.60 | 0.690 | 1.56 | anil_di_alk_E |
| | 29 | `CN1CCC(C(O)=NCCc2ccc(Cc3ccccc3)cc2)CC1` | 336.5 | 4.12 | 0.636 | 2.27 | imine_1; imine_2 |
| | 39 | `O=C(Nc1ccc(Cl)cc1)C1CCN(Cc2ccc(Cc3ccccc3)cc2)CC1` | 419.0 | 5.78 | 0.550 | 1.78 | — |
| Carboxylic-acid substituent | ★3 | `CC(Oc1ccc(Cc2ccccc2)cc1)C(=O)O` | 256.3 | 3.13 | 0.894 | 2.00 | — |
| | ★8 | `O=C(O)Cc1ccc(Cc2ccccc2)cc1` | 226.3 | 2.90 | 0.870 | 1.43 | — |
| | 11 | `O=C(O)CCCc1ccc(Cc2ccccc2)cc1` | 254.3 | 3.68 | 0.853 | 1.50 | — |
| Aryl-linked N, O or S functionality | ★4 | `CC(CS(C)(=O)=O)Nc1ccc(Cc2ccccc2)cc1` | 303.4 | 3.12 | 0.892 | 2.31 | — |
| | ★5 | `CC(C)(C)C(=O)Nc1ccc(Cc2ccccc2)cc1` | 267.4 | 4.26 | 0.884 | 1.60 | — |
| | 6 | `CN(C(N)=O)c1ccc(Cc2ccccc2)cc1` | 240.3 | 2.79 | 0.881 | 1.75 | — |
| | ★13 | `NC(=O)Nc1ccc(Cc2ccccc2)cc1` | 226.3 | 2.77 | 0.830 | 1.47 | — |
| | 15 | `NC(=O)C(=O)Nc1ccc(Cc2ccccc2)cc1` | 254.3 | 1.70 | 0.818 | 1.63 | diketo_group |
| | 19 | `O=CNc1ccc(Cc2ccccc2)cc1` | 211.3 | 2.85 | 0.774 | 1.66 | aldehyde |
| | ★20 | `Oc1ccc(Cc2ccccc2)cc1` | 184.2 | 2.98 | 0.760 | 1.34 | — |
| | 25 | `Nc1ccc(Cc2ccccc2)cc1` | 183.3 | 2.86 | 0.712 | 1.37 | aniline; anil_no_alk |
| | 28 | `O=C(O)Oc1ccc(Cc2ccccc2)cc1` | 228.2 | 3.33 | 0.647 | 1.55 | phenyl_carbonate |
| | 30 | `O=C(Oc1ccc(Cc2ccccc2)cc1)C(F)(F)F` | 280.2 | 3.75 | 0.632 | 1.77 | phenol_ester |
| Alkyl or alcohol substituent | 7 | `CC(C)(O)C(C)(C)c1ccc(Cc2ccccc2)cc1` | 268.4 | 4.33 | 0.875 | 2.05 | — |
| | 9 | `CC(C)(CO)Cc1ccc(Cc2ccccc2)cc1` | 254.4 | 3.84 | 0.859 | 1.83 | — |
| | ★12 | `CC(CO)(CCO)c1ccc(Cc2ccccc2)cc1` | 270.4 | 2.91 | 0.847 | 2.52 | — |
| | 14 | `OC(c1ccc(Cc2ccccc2)cc1)C(F)(F)C(F)(F)F` | 316.3 | 4.51 | 0.823 | 2.61 | Perfluorinated_chain |
| | 23 | `CC(C)(C)Cc1ccc(Cc2ccccc2)cc1` | 238.4 | 4.87 | 0.716 | 1.61 | — |
| | 24 | `c1ccc(Cc2ccc(CC3CCCC3)cc2)cc1` | 250.4 | 5.01 | 0.715 | 1.57 | — |
| Larger aryl, sulfur or bulky carbon substituent | 16 | `CC1CC=C(S(=O)(=O)c2ccc(Cc3ccccc3)cc2)CC1` | 326.5 | 4.76 | 0.812 | 2.75 | — |
| | 18 | `CC(c1ccc(Cc2ccccc2)cc1)C1CC(=O)C(C)(C)C1=O` | 320.4 | 4.57 | 0.774 | 3.19 | beta-keto/anhydride |
| | 33 | `Sc1ccccc1-c1ccc(Cc2ccccc2)cc1` | 276.4 | 5.23 | 0.622 | 1.75 | thiol_2 |
| | 34 | `c1ccc(Cc2ccc(-c3ccccc3)cc2)cc1` | 244.3 | 4.94 | 0.612 | 1.21 | — |

**Ten selected for follow-up:** ranks **1, 2, 3, 4, 5, 8, 10, 12, 13 and 20**. Ranks 1 and 2 sample distinct nitrogen-containing rings at logP ≈3; 3 and 8 provide different acid placements; 4 tests a polar sulfone-containing substituent; 5 is a comparatively accessible amide despite its higher logP; 10 adds a chiral lactam; 12 tests a diol without an alert; and 13 and 20 are small, comparatively accessible urea and phenol reference points. This is a **property-and-diversity shortlist, not a predicted TBXT potency ranking**; binding and experimental feasibility remain untested.