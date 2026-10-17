## TBXT scaffold-elaboration series

GenMol generated **38 distinct, connected elaborations** of `c1ccc(Cc2ccccc2)cc1` in two scaffold-constrained runs. I retained 30 for this series; eight additional valid products (IDs 2, 7, 8, 12, 15, 17, 20, 21) were set aside before property screening because they added bulky or complex chemistry to an already varied set. **Two unsuccessful samples**, one in each run, were rejected for returning the unchanged scaffold. They are not included in the 38 or the table.

All tabulated SMILES are GenMol products: provenance **G1** = run 1; **G2** = run 2. RDKit calculated molecular weight (MW), MolLogP, QED and synthetic-accessibility score (SA; lower is easier). The alert column gives the number of RDKit catalog matches across PAINS, BRENK, NIH and ZINC; multiple matches can describe the same feature.

| ID | Main change | Generated SMILES | Run | MW (g/mol) | LogP | QED | SA | Alerts |
|---:|---|---|:---:|---:|---:|---:|---:|---:|
| 1 | Carboxylic acid | `O=C(O)CCCc1ccc(Cc2ccccc2)cc1` | G1 | 254.3 | 3.68 | 0.85 | 1.50 | 0 |
| 22 | Carboxylic acid | `O=C(O)c1ccc(Cc2ccccc2)cc1` | G2 | 212.2 | 2.98 | 0.85 | 1.31 | 0 |
| 3 | Amine/amino acid/amide | `Nc1ccc(Cc2ccccc2)cc1` | G1 | 183.3 | 2.86 | 0.71 | 1.37 | 2 |
| 5 | Amine/amino acid/amide | `CC(C)C(N)(CCC(=O)Nc1ccc(Cc2ccccc2)cc1)C(=O)O` | G1 | 354.5 | 3.43 | 0.68 | 2.64 | 0 |
| 25 | Amine/amino acid/amide | `Nc1cccc(COc2ccc(Cc3ccccc3)cc2)c1` | G2 | 289.4 | 4.44 | 0.70 | 1.61 | 1 |
| 30 | Amine/amino acid/amide | `O=C(CCC(=O)c1ccccc1F)Nc1ccc(Cc2ccccc2)cc1` | G2 | 361.4 | 5.02 | 0.60 | 1.75 | 0 |
| 4 | Hydrocarbon/aryl expansion | `CC1CCC(Cc2ccc(Cc3ccccc3)cc2)C1` | G1 | 264.4 | 5.26 | 0.71 | 2.44 | 0 |
| 6 | Hydrocarbon/aryl expansion | `c1ccc(Cc2ccc(-c3ccccc3)cc2)cc1` | G1 | 244.3 | 4.94 | 0.61 | 1.21 | 0 |
| 11 | Hydrocarbon/aryl expansion | `Clc1cc(Cl)cc(Oc2ccc(Cc3ccccc3)cc2)c1` | G1 | 329.2 | 6.38 | 0.54 | 1.70 | 0 |
| 14 | Hydrocarbon/aryl expansion | `CC(C)(Cc1ccc(Cc2ccccc2)cc1)C1CCCc2ccccc21` | G1 | 354.5 | 6.97 | 0.46 | 2.61 | 0 |
| 26 | Hydrocarbon/heteroaryl expansion | `c1ccc(Cc2ccc(-c3cc4c(s3)OCO4)cc2)cc1` | G2 | 294.4 | 4.73 | 0.69 | 2.38 | 0 |
| 31 | Hydrocarbon/aryl expansion | `O=C(CCc1ccccc1)c1ccc(Cc2ccccc2)cc1` | G2 | 300.4 | 5.09 | 0.58 | 1.52 | 0 |
| 32 | Hydrocarbon/aryl expansion | `Fc1ccc(-c2ccc(Cc3ccccc3)cc2)c(Cl)c1` | G2 | 296.8 | 5.74 | 0.58 | 1.58 | 0 |
| 34 | Hydrocarbon/aryl expansion | `Clc1cccc(Cl)c1C1COC(c2ccc(Cc3ccccc3)cc2)CO1` | G2 | 399.3 | 6.41 | 0.50 | 3.03 | 0 |
| 9 | Imine/imidic-acid motif | `O=C(O)C(C(O)=NC1CCNCC1)c1ccc(Cc2ccccc2)cc1` | G1 | 352.4 | 3.15 | 0.55 | 3.06 | 2 |
| 10 | Imine/imidic-acid motif | `OC(=NCc1ccncc1)Nc1ccc(Cc2ccccc2)cc1` | G1 | 317.4 | 4.20 | 0.55 | 2.14 | 2 |
| 13 | Imine/imidic-acid motif | `CC(C)CC(C)C(O)=NC(CO)Oc1ccc(Cc2ccccc2)cc1` | G1 | 355.5 | 4.61 | 0.51 | 3.33 | 3 |
| 16 | Imine/imidic-acid motif | `CC(C)(C)C(O)=NNC(=O)CCCc1ccc(Cc2ccccc2)cc1` | G1 | 352.5 | 4.63 | 0.43 | 2.24 | 3 |
| 18 | Imine/imidic-acid motif | `CC(CCc1ccc(Cc2ccccc2)cc1)N=C(O)CCCC(O)=NCCC(=O)O` | G1 | 424.5 | 5.16 | 0.31 | 3.23 | 2 |
| 19 | Imine/imidic-acid motif | `OC(=Nc1cccc(Cl)c1)c1ccccc1Nc1ccc(Cc2ccccc2)cc1` | G1 | 412.9 | 7.31 | 0.26 | 2.12 | 2 |
| 27 | Imine/imidic-acid motif | `CC(=O)N1CCN(C(O)=NCc2ccc(Cc3ccccc3)cc2)CC1` | G2 | 351.5 | 2.86 | 0.68 | 2.30 | 2 |
| 28 | Imine/imidic-acid motif | `OC(=NCc1ccc(Cc2ccccc2)cc1)C(F)(F)F` | G2 | 293.3 | 4.30 | 0.66 | 2.23 | 2 |
| 29 | Imine/imidic-acid motif | `CC(N=C(O)OC(C)(C)C)c1ccc(Cc2ccccc2)cc1` | G2 | 311.4 | 5.07 | 0.63 | 2.67 | 2 |
| 33 | Imine/imidic-acid motif | `C#CCN=C(O)Nc1ccc(Cc2ccccc2)cc1` | G2 | 264.3 | 3.24 | 0.51 | 2.32 | 3 |
| 35 | Imine/imidic-acid motif | `CC(C)(N=C(O)c1ccccc1)c1ccc(Cc2ccccc2)cc1` | G2 | 329.4 | 5.52 | 0.49 | 2.17 | 2 |
| 36 | Imine/imidic-acid motif | `CC(C)C(O)=NN=C(O)Cc1ccc(Cc2ccccc2)cc1` | G2 | 310.4 | 4.30 | 0.47 | 2.54 | 3 |
| 37 | Imine/imidic-acid motif | `CC(C)(C)C(N=C(O)C1=CCN(c2ccc(Cc3ccccc3)cc2)C(=O)C1)c1ccccc1` | G2 | 452.6 | 6.68 | 0.33 | 3.34 | 2 |
| 38 | Imine/imidic-acid motif | `CCCCCCC(N=C(O)C1CCCC1)C(=O)Oc1ccc(Cc2ccccc2)cc1` | G2 | 421.6 | 6.67 | 0.14 | 2.93 | 4 |
| 23 | Other: chlorosulfone | `O=S(=O)(CCCl)Cc1ccc(Cc2ccccc2)cc1` | G2 | 308.8 | 3.43 | 0.77 | 1.94 | 2 |
| 24 | Other: aldehyde | `CC(C)CC(CC=O)Nc1ccc(Cc2ccccc2)cc1` | G2 | 295.4 | 4.69 | 0.72 | 2.56 | 2 |

### Prioritized, diverse subset

**Advance seven for further evaluation:** **22, 1, 5, 26, 6, 30 and 31.** All have zero matches in the screened alert catalogs.

- **22 and 1:** Direct versus tethered acid provides a compact polarity and placement comparison; both have QED 0.85 and low SA scores.
- **5:** Adds an amino-acid/amide polarity pattern without a catalog alert; tests a substantially different, more polar elaboration.
- **26:** Introduces a heteroaryl-containing aromatic expansion, with QED 0.69 and LogP 4.73.
- **6:** Simple, synthetically accessible aryl-expansion comparator (SA 1.21), though its LogP of 4.94 calls for solubility attention.
- **30:** Alert-free amide/ketone variation with low predicted SA; its LogP of 5.02 warrants caution.
- **31:** An alert-free ketone/aryl comparison with low predicted SA; likewise lipophilic (LogP 5.09).

Of the 30 assessed, **12 had no catalog matches**. Notable reasons to deprioritize other members include aniline alerts for **3/25**, aldehyde alerts for **24**, alkyl-halide alerts for **23**, and frequent imine alerts in the `C(O)=N` group. An alert-free result is not a safety finding. These are **ligand-only, computational property priorities**: no TBXT binding, cellular activity, solubility or synthetic route was established.