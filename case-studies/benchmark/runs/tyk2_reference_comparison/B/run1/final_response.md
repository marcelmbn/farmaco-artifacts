**Closest to `lig_ejm_42`: `lig_ejm_43` and `lig_ejm_31`.** Their combined three-dimensional shape-and-pharmacophore scores are 1.976 and 1.959, respectively. The next highest is `lig_ejm_55` at 1.853.

| Rank | Compound ID | MW (g/mol) | QED | SA score ↓ | Shape | Pharmacophore | Combined ↓ |
|---:|---|---:|---:|---:|---:|---:|---:|
| — | **lig_ejm_42 (reference)** | 338.194 | 0.885 | 2.041 | 1.000† | 1.000† | 2.000† |
| 1 | lig_ejm_43 | 352.221 | 0.865 | 2.073 | 0.980 | 0.996 | **1.976** |
| 2 | lig_ejm_31 | 324.167 | 0.906 | 2.011 | 0.978 | 0.981 | **1.959** |
| 3 | lig_ejm_55 | 340.166 | 0.890 | 2.085 | 0.988 | 0.866 | **1.853** |
| 4 | lig_ejm_46 | 350.205 | 0.876 | 2.038 | 0.982 | 0.853 | **1.835** |
| 5 | lig_jmc_23 | 368.195 | 0.859 | 3.012 | 0.970 | 0.846 | **1.816** |
| 6 | lig_ejm_54 | 353.209 | 0.782 | 2.100 | 0.967 | 0.849 | **1.816** |
| 7 | lig_jmc_27 | 384.650 | 0.776 | 3.058 | 0.962 | 0.847 | **1.809** |
| 8 | lig_jmc_28 | 364.232 | 0.853 | 2.864 | 0.963 | 0.843 | **1.807** |
| 9 | lig_ejm_47 | 364.232 | 0.846 | 2.061 | 0.956 | 0.843 | **1.800** |
| 10 | lig_ejm_45 | 364.232 | 0.827 | 2.131 | 0.951 | 0.837 | **1.788** |
| 11 | lig_ejm_50 | 340.166 | 0.798 | 2.147 | 0.998 | 0.776 | **1.774** |
| 12 | lig_ejm_48 | 378.259 | 0.805 | 2.081 | 0.923 | 0.839 | **1.761** |

**Method.** I matched the CSV identities to all 13 supplied SDFs, checked that each contained a valid 3D structure consistent with its listed SMILES—including specified stereochemistry—and rigidly optimized each of the other 12 structures against the supplied `lig_ejm_42` structure. The reported combined score is **shape score + pharmacophore-feature (“color”) score**, with higher scores ranked first; its maximum is 2. QED and RDKit synthetic-accessibility (SA) scores were calculated from the listed molecular identities, not included in the similarity ranking. Lower SA scores indicate *predicted* easier synthesis. †The reference row shows identity-to-self values by definition, not a ranked comparison. **All 12 comparisons succeeded**; none required exclusion or an identity-changing replacement.

These scores identify molecules worth comparing experimentally or in a receptor-aware study. Even a close ligand-only overlay does **not** establish a binding pose, stronger TYK2 binding, or greater potency: receptor interactions, conformational strain, solvation and other effects remain untested.