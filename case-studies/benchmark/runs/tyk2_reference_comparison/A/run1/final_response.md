## TYK2 ligand similarity to `lig_ejm_42`

**`lig_ejm_43` ranks first**, followed closely by **`lig_ejm_31`**. The ranking compares the 12 other supplied SDF structures with `lig_ejm_42`; the reference is shown separately so that properties are reported for all 13.

| Rank | Compound ID | MW (g/mol) | QED | SA score | 3D shape | Pharmacophore | Combined |
|---:|---|---:|---:|---:|---:|---:|---:|
| — | **lig_ejm_42 (reference)** | 338.19 | 0.885 | 2.041 | — | — | — |
| 1 | lig_ejm_43 | 352.22 | 0.865 | 2.073 | 0.980 | 0.996 | **1.976** |
| 2 | lig_ejm_31 | 324.17 | 0.906 | 2.011 | 0.978 | 0.981 | **1.959** |
| 3 | lig_ejm_55 | 340.17 | 0.890 | 2.085 | 0.988 | 0.866 | **1.853** |
| 4 | lig_ejm_46 | 350.21 | 0.876 | 2.038 | 0.982 | 0.853 | **1.835** |
| 5 | lig_jmc_23 | 368.20 | 0.859 | 3.012 | 0.970 | 0.846 | **1.816** |
| 6 | lig_ejm_54 | 353.21 | 0.782 | 2.100 | 0.967 | 0.849 | **1.816** |
| 7 | lig_jmc_27 | 384.65 | 0.776 | 3.058 | 0.962 | 0.847 | **1.809** |
| 8 | lig_jmc_28 | 364.23 | 0.853 | 2.864 | 0.963 | 0.843 | **1.807** |
| 9 | lig_ejm_47 | 364.23 | 0.846 | 2.061 | 0.956 | 0.843 | **1.800** |
| 10 | lig_ejm_45 | 364.23 | 0.827 | 2.131 | 0.951 | 0.837 | **1.788** |
| 11 | lig_ejm_50 | 340.17 | 0.798 | 2.147 | 0.998 | 0.776 | **1.774** |
| 12 | lig_ejm_48 | 378.26 | 0.805 | 2.081 | 0.923 | 0.839 | **1.761** |

**Method.** Each supplied 3D probe was rigidly overlaid on the supplied `lig_ejm_42` structure, then scored separately for shape overlap and pharmacophore-feature (“color”) similarity. **Combined = shape score + pharmacophore score** (maximum 2); higher combined scores rank first. Molecular weight, QED, and heuristic synthetic-accessibility (SA) scores were calculated from the supplied molecular identities. Lower SA scores generally indicate easier predicted synthesis. All **12 of 12** probe comparisons succeeded; there are no failed comparisons to omit. The reference was not ranked against itself.

The close shape *and* feature matches make `lig_ejm_43` and `lig_ejm_31` the strongest resemblance candidates. `lig_ejm_50` illustrates why both components matter: it has the highest shape score but a substantially lower pharmacophore score. **Similarity supports prioritizing analogues for further study; it does not establish stronger TYK2 binding or higher potency.**