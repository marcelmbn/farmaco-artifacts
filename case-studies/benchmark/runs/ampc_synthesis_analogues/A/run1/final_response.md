## AmpC analogue search

PrexSyn completed searches for **all ten seeds**. It returned 45 distinct, non-identical candidate SMILES after excluding exact seed reconstructions; each had a proposed route in the search output. I retained **20 candidates—two per seed**—for property and alert comparison. These are synthesis *proposals*, not experimentally verified routes or evidence of AmpC activity.

In the table, similarity is the PrexSyn score against the named parent. **SA** is the RDKit synthetic-accessibility score (lower is generally easier). MW is in g/mol. Building blocks are identified by their reported **EN300 catalog IDs**; the reaction descriptions are abbreviated from the proposed steps.

| Parent seed | Candidate SMILES | Sim. | MW / cLogP / SA | Proposed steps; building blocks | Alert |
|---|---|---:|---:|---|---|
| Z6615179000 | `COC(=O)C(C)OC(=O)[C@H](CCSC(F)(F)F)NS(=O)(=O)c1cccc(Cl)c1O` | 0.869 | 479.9 / 2.44 / 3.55 | Amine deprotection → sulfonamide formation → esterification; **EN300-1073167, EN300-197764, EN300-181677** | None |
| Z6615179000 | `COC(=O)COC(=O)C(CCSC(F)(F)F)NS(=O)(=O)c1cccc(Cl)c1O` | 0.839 | 465.9 / 2.05 / 3.23 | Amine deprotection → sulfonamide formation → proposed glycolate activation/esterification; **EN300-1298803, EN300-197764, EN300-42324** | None |
| Z2940604667 | `Cc1nc(-c2ccc(CNS(=O)(=O)c3cc(Br)cc(Cl)c3O)o2)cs1` | 0.810 | 463.8 / 4.31 / 2.62 | Amine–sulfonyl-chloride coupling; **EN300-35420, EN300-282387** | PAINS_B: sulfonamide_A(43) |
| Z2940604667 | `Cc1nc(-c2ccc(CNS(=O)(=O)c3c(O)c(Cl)cc(Cl)c3Cl)o2)cs1` | 0.723 | 453.8 / 4.86 / 2.81 | Amine–sulfonyl-chloride coupling; **EN300-35420, EN300-199012** | BRENK: halogenated_ring_1 |
| Z6615022370 | `CC(NS(=O)(=O)c1cnn(C)c1C(=O)O)c1nc(-c2ccc(Br)cc2)cs1` | 0.836 | 471.4 / 3.04 / 3.09 | Ester hydrolysis → sulfonamide formation; **EN300-109397, EN300-1603044** | None |
| Z6615022370 | `CC(NS(=O)(=O)c1cnn(C)c1C(=O)O)c1nc(-c2ccc(C#N)cc2)cs1` | 0.797 | 417.5 / 2.15 / 3.16 | Ester hydrolysis → sulfonamide formation; **EN300-110001, EN300-1603044** | None |
| Z6615022372 | `CS(=O)Cc1ccccc1NS(=O)(=O)c1cccc(Cl)c1O` | 0.827 | 359.9 / 2.72 / 2.92 | Amine–sulfonyl-chloride coupling; **EN300-136073, EN300-197764** | None |
| Z6615022372 | `Cc1c(CNC(=O)CS(C)=O)cccc1NS(=O)(=O)c1cccc(Cl)c1O` | 0.738 | 430.9 / 2.15 / 3.07 | Sulfonamide formation → deprotection → proposed amide formation; **EN300-4451589, EN300-197764, EN300-108513** | None |
| Z6615022373 | `Cn1ncc(S(=O)(=O)NC2CCSc3ccc(F)cc32)c1C(=O)O` | 0.781 | 371.4 / 1.77 / 3.24 | Ester hydrolysis → sulfonamide formation; **EN300-1603044, EN300-15181** | None |
| Z6615022373 | `Cn1ncc(S(=O)(=O)NC2CCSc3ccccc32)c1C(=O)O` | 0.758 | 353.4 / 1.63 / 3.15 | Ester hydrolysis → sulfonamide formation; **EN300-1603044, EN300-12532** | None |
| Z6615022375 | `Cn1ncc(S(=O)(=O)N[C@H]2CC(C)(C)Oc3ccc(F)cc32)c1C(=O)O` | 1.000 | 383.4 / 1.84 / 3.28 | Sulfonamide formation → ester hydrolysis; **EN300-1603044, EN300-1709298** | None |
| Z6615022375 | `Cn1ncc(S(=O)(=O)NC2CC(C)(C)Oc3cc(F)ccc32)c1C(=O)O` | 0.873 | 383.4 / 1.84 / 3.31 | Ester hydrolysis → sulfonamide formation; **EN300-1603044, EN300-100581** | None |
| Z6615019960 | `CC(Cc1ccc(NS(=O)(=O)c2c(Cl)cc(Cl)cc2Cl)cc1)C(=O)O` | 0.764 | 422.7 / 4.71 / 2.59 | Amine–sulfonyl-chloride coupling; **EN300-131874, EN300-39485** | None |
| Z6615019960 | `O=C(O)CCc1ccc(NS(=O)(=O)c2cc(Cl)cc(Cl)c2O)cc1` | 0.661 | 390.2 / 3.52 / 2.08 | Amine–sulfonyl-chloride coupling; **EN300-65654, EN300-725114** | PAINS_B: sulfonamide_A(43) |
| Z6615022384 | `O=C1CCCCN1Cc1ccc(NS(=O)(=O)c2cccc(Cl)c2O)cc1` | 0.960 | 394.9 / 3.36 / 2.20 | Amine–sulfonyl-chloride coupling; **EN300-27158732, EN300-197764** | None |
| Z6615022384 | `O=C1CCCN1Cc1ccc(CNS(=O)(=O)c2cccc(Cl)c2O)cc1` | 0.800 | 394.9 / 2.65 / 2.24 | Amine–sulfonyl-chloride coupling; **EN300-39146, EN300-197764** | None |
| Z6615022388 | `Cc1nn(C)c(C(=O)O)c1S(=O)(=O)NC1c2cc(Br)ccc2SCC1C` | 0.729 | 460.4 / 2.95 / 3.81 | Ester hydrolysis → sulfonamide formation; **EN300-7547464, EN300-69956** | None |
| Z6615022388 | `Cn1ncc(S(=O)(=O)NC2CSc3cc(Br)ccc32)c1C(=O)O` | 0.701 | 418.3 / 2.01 / 3.41 | Ester hydrolysis → sulfonamide formation; **EN300-1603044, EN300-27748222** | None |
| Z6615022393 | `CC(=O)Nc1c(F)ccc(NS(=O)(=O)c2cccc(Cl)c2Cl)c1F` | 0.804 | 395.2 / 4.03 / 2.30 | Amine–sulfonyl-chloride coupling; **EN300-17047, EN300-6491236** | None |
| Z6615022393 | `CC(=O)Nc1c(F)ccc(S(=O)(=O)Nc2cccc(Cl)c2O)c1F` | 0.789 | 376.8 / 3.08 / 2.42 | Amine–sulfonyl-chloride coupling; **EN300-74934, EN300-195082** | BRENK: catechol |

**Selection for further study — 14 candidates:** the first Z6615179000 candidate; both Z6615022370, Z6615022372, Z6615022373, and Z6615022384 candidates; the second Z6615022375 candidate; the first Z6615019960 candidate; both Z6615022388 candidates; and the first Z6615022393 candidate. This favors alert-negative compounds while retaining changes in polarity, substitution, and scaffold geometry. The Z6615179000 ester is **conditional on hydrolytic-stability testing**; the selected Z6615019960 compound warrants a solubility check given cLogP 4.71. The selected Z6615022388 pair has comparatively higher SA scores.

**Why the others were not selected:** both Z2940604667 proposals carry catalog alerts and have cLogP above 4; the second Z6615019960 and Z6615022393 proposals also carry alerts. The second Z6615179000 proposal adds a potentially labile ester and a route step needing particular scrutiny. The 1.000-similarity Z6615022375 entry specifies stereochemistry absent from the seed SMILES: **confirm the seed’s stereochemical identity before treating it as a new analogue**. Catalog alerts are screening flags, not proof of assay interference.

**Seed accounting:** non-identical hits found per seed were Z6615179000 **5**, Z2940604667 **4**, Z6615022370 **5**, Z6615022372 **5**, Z6615022373 **5**, Z6615022375 **5**, Z6615019960 **4**, Z6615022384 **2**, Z6615022388 **5**, and Z6615022393 **5**. None of the ten searches failed, and none of those 45 hits lacked route text. Z6615022384 simply yielded fewer alternatives. Before procurement or synthesis, a chemist should check building-block availability, proposed reaction compatibility and regioselectivity, and the identities of any stereoisomers; neither route text nor SA score establishes practical synthetic success.