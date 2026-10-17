## AmpC synthesis-supported analogue search

PrexSyn completed for **all ten seeds** in `seed_ligands.csv`; none failed. I retained **two distinct, non-parent analogues per seed (20 total)**, below the five-per-seed and 50-total limits. Every retained hit has a proposed route and building-block identifiers. Similarity is the PrexSyn-reported score; **SA** is the RDKit synthetic-accessibility score (**lower is easier**). Neither score establishes AmpC activity or that a route will work experimentally.

| Parent seed | Candidate | Candidate SMILES | Similarity | MW | cLogP | SA |
|---|---|---|---:|---:|---:|---:|
| Z6615179000 | A01 | `COC(=O)[C@@H](CCSCCSC(F)(F)F)NS(=O)(=O)c1cccc(Cl)c1O` | 0.898 | 468 | 3.24 | 3.37 |
|  | A02 | `COC(=O)C(C)OC(=O)[C@H](CCSC(F)(F)F)NS(=O)(=O)c1cccc(Cl)c1O` | 0.869 | 480 | 2.44 | 3.55 |
| Z2940604667 | A03 | `Cc1nc(-c2ccc(CNS(=O)(=O)c3cc(Br)cc(Cl)c3O)o2)cs1` | 0.810 | 464 | 4.31 | 2.62 |
|  | A04 | `Cc1nc(-c2ccc(CNS(=O)(=O)c3cc(Cl)cc(Cl)c3Cl)o2)cs1` | 0.803 | 438 | 5.15 | 2.55 |
| Z6615022370 | A05 | `CC(NS(=O)(=O)c1cnn(C)c1C(=O)O)c1nc(-c2ccc(-c3ccccc3)cc2)cs1` | 0.964 | 469 | 3.95 | 2.97 |
|  | A06 | `CC(NS(=O)(=O)c1cnn(C)c1C(=O)O)c1nc(-c2ccc(Br)cc2)cs1` | 0.836 | 471 | 3.04 | 3.09 |
| Z6615022372 | A07 | `CS(=O)Cc1ccccc1NS(=O)(=O)c1cccc(Cl)c1O` | 0.827 | 360 | 2.72 | 2.92 |
|  | A08 | `Cc1c(CS(C)=O)cccc1NS(=O)(=O)c1cccc(Cl)c1C` | 0.808 | 372 | 3.64 | 2.87 |
| Z6615022373 | A09 | `Cn1ncc(S(=O)(=O)NC2CCSc3ccc(Br)cc32)c1C(=O)O` | 0.781 | 432 | 2.40 | 3.28 |
|  | A10 | `Cn1ncc(C(=O)O)c1S(=O)(=O)NC1CCSc2ccc(Cl)cc21` | 0.769 | 388 | 2.29 | 3.24 |
| Z6615022375 | A11 | `Cn1ncc(S(=O)(=O)NC2CC(C)(C)Oc3cc(F)ccc32)c1C(=O)O` | 0.873 | 383 | 1.84 | 3.31 |
|  | A12 | `Cn1ncc(S(=O)(=O)N[C@H]2CC3(CCCC3)Oc3ccc(F)cc32)c1C(=O)O` | 0.806 | 409 | 2.37 | 3.78 |
| Z6615019960 | A13 | `CC(Cc1ccc(NCc2ccc(NS(=O)(=O)c3cc(Cl)cc(Cl)c3O)cc2)cc1)C(=O)O` | 0.895 | 509 | 5.38 | 2.75 |
|  | A14 | `CC(Cc1ccc(Nc2ccc(CNS(=O)(=O)c3cc(Cl)cc(Cl)c3O)cc2)cc1)C(=O)O` | 0.797 | 509 | 5.18 | 2.77 |
| Z6615022384 | A15 | `O=C1CCCCN1Cc1ccc(NS(=O)(=O)c2cccc(Cl)c2O)cc1` | 0.960 | 395 | 3.36 | 2.20 |
|  | A16 | `O=C1CCCN1Cc1cccc(NS(=O)(=O)c2cccc(Cl)c2O)c1` | 0.852 | 381 | 2.97 | 2.25 |
| Z6615022388 | A17 | `Cn1ncc(S(=O)(=O)NC2CSc3ccc(Br)cc32)c1C(=O)O` | 0.781 | 418 | 2.01 | 3.36 |
|  | A18 | `CC1CSc2ccc(Br)cc2C1Nc1cnn(C)c1C(=O)O` | 0.727 | 382 | 3.78 | 3.76 |
| Z6615022393 | A19 | `CC(=O)Nc1ccc(F)c(NS(=O)(=O)c2cccc(Cl)c2O)c1F` | 0.870 | 377 | 3.08 | 2.44 |
|  | A20 | `CC(=O)Nc1ccc(Cl)cc1Nc1c(F)ccc(NS(=O)(=O)c2cccc(Cl)c2O)c1F` | 0.790 | 502 | 5.48 | 2.59 |

### Proposed steps and building blocks

**EN300 identifiers are the building blocks named by PrexSyn**, not verified stock or purchased reagents. Reaction numbers are PrexSyn template indices. Arrows show the proposed sequence; convergent branches are joined with `+`.

| Candidate | Proposed reaction steps; EN300 building blocks |
|---|---|
| A01 | Deprotect amino ester **84** → introduce sulfur-containing side chain **21** → sulfonamide formation **11**. `EN300-7418626`, `EN300-152317`, `EN300-197764`. |
| A02 | Deprotect amino acid **84** → sulfonamide formation **11** → ester formation **72**. `EN300-1073167`, `EN300-197764`, `EN300-181677`. |
| A03 | Couple aminomethyl heteroaryl fragment with bromochlorophenolic sulfonyl chloride **11**. `EN300-35420`, `EN300-282387`. |
| A04 | Proposed substitution **109** → sulfonamide formation **11**. `EN300-6485398`, `EN300-35420`. **Verify the substitution chemistry.** |
| A05 | Ester hydrolysis **85** and sulfonamide formation **11** → proposed aryl elaboration **95**. `EN300-109397`, `EN300-1603044`, `EN300-43675`. **Verify the final transformation.** |
| A06 | Ester hydrolysis **85** → sulfonamide formation **11**. `EN300-109397`, `EN300-1603044`. |
| A07 | Sulfonamide formation **11** from aminophenyl sulfoxide and phenolic sulfonyl chloride. `EN300-136073`, `EN300-197764`. |
| A08 | Sulfonamide formation **11** from substituted aniline and aryl sulfonyl chloride. `EN300-79669`, `EN300-39481`. |
| A09 | Ester hydrolysis **85** → sulfonamide formation **11**. `EN300-1603044`, `EN300-53646`. |
| A10 | Ester hydrolysis **85** → sulfonamide formation **11**, using a different pyrazole sulfonyl-chloride regioisomer. `EN300-276236`, `EN300-15422`. |
| A11 | Sulfonamide formation **11** → ester hydrolysis **85**. `EN300-1603044`, `EN300-100581`. |
| A12 | Ester hydrolysis **85** → sulfonamide formation **11**. `EN300-1603044`, `EN300-1705837`. |
| A13, A14 | Proposed deprotection **84** → sulfonamide formation **11**; separate precursor conversion **108** → coupling **9**. Both cite `EN300-83780`, `EN300-725114`, `EN300-1854103`. **The route lists both constitutional products: product selectivity is unresolved.** |
| A15 | Sulfonamide formation **11**. `EN300-27158732`, `EN300-197764`. |
| A16 | Sulfonamide formation **11**. `EN300-32021`, `EN300-197764`. |
| A17 | Ester hydrolysis **85** → sulfonamide formation **11**. `EN300-1603044`, `EN300-185430`. |
| A18 | Proposed aryl amination **9**. `EN300-83463`, `EN300-69956`; verify coupling feasibility. |
| A19 | Proposed deprotection **84** and precursor conversion **85** → acetylation **8** → sulfonamide formation **11**. `EN300-3145068`, `EN300-6771737`, `EN300-197764`. **The route lists alternative products; verify regioselectivity.** |
| A20 | Sulfonamide formation **11** → proposed elaboration **103**. `EN300-1228966`, `EN300-197764`, `EN300-59536`. **The route lists alternative products; verify product identity.** |

### Property and alert comparison; study selection

The seeds span **MW 374–446, cLogP 1.84–4.20 and SA 2.19–3.82**. Notable analogue shifts are A13/A14 (**MW 509; cLogP >5**), A20 (**MW 502; cLogP 5.48**), and the more flexible A01/A02 (**9–10 rotatable bonds**, versus seven for their seed). A15/A16 retain comparatively favorable size and SA (**MW 381–395; SA 2.20–2.25**).

Structural-alert screening flagged **all ten seeds and all 20 analogues** in at least one catalog; a flag is not proof of assay interference. The **PAINS-B `sulfonamide_A(43)`** flag occurs for seed Z2940604667 and A03, and for seed Z6615019960 and A13/A14. A01 adds a long-aliphatic-chain Brenk flag; A04 adds a halogenated-ring Brenk flag. Aryl-bromide alerts affect A03, A06, A09, A17 and A18. Many remaining hits share the broad ChEMBL MLSMR `Hetero_hetero` flag with their seeds.

**Prioritize 15 for further study:** **A02, A03, A05, A06, A07, A08, A09, A10, A11, A12, A15, A16, A17, A18 and A19.** Start with the shorter-route, moderate-property set **A06, A07, A10, A11, A15 and A16**. The others provide chemical-series coverage but warrant route or alert review; in particular, test A03 with interference controls, and confirm A05/A18/A19 chemistry before ordering. **Defer A01** (flexibility/chain alert), **A04** (lipophilicity and uncertain step), **A13/A14** (size, lipophilicity, PAINS and unresolved product selectivity), and **A20** (size, lipophilicity and ambiguous route). Thus seed **Z6615019960 is accounted for but has no prioritized candidate**.

No retained seed lacks route text and no search failed. These are computational route proposals and property filters, **not validated syntheses, building-block availability checks, or AmpC potency predictions**.