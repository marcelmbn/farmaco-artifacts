**`lig_ejm_43` most closely resembles `lig_ejm_42`** by the combined 3D shape and pharmacophore score, followed by `lig_ejm_31`. All 12 comparisons succeeded.

| Rank | Compound ID | MW (g/mol) | QED | SA score ↓ | Shape | Pharmacophore | Fingerprint | Combined ↓ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | lig_ejm_43 | 352.22 | 0.865 | 2.07 | 0.980 | 0.996 | 0.702 | **1.976** |
| 2 | lig_ejm_31 | 324.17 | 0.906 | 2.01 | 0.978 | 0.981 | 0.750 | **1.959** |
| 3 | lig_ejm_55 | 340.17 | 0.890 | 2.08 | 0.988 | 0.866 | 0.717 | 1.853 |
| 4 | lig_ejm_46 | 350.21 | 0.876 | 2.04 | 0.982 | 0.853 | 0.717 | 1.835 |
| 5 | lig_jmc_23 | 368.20 | 0.859 | 3.01 | 0.970 | 0.846 | 0.615 | 1.816 |
| 6 | lig_ejm_54 | 353.21 | 0.782 | 2.10 | 0.967 | 0.849 | 0.745 | 1.816 |
| 7 | lig_jmc_27 | 384.65 | 0.776 | 3.06 | 0.962 | 0.847 | 0.627 | 1.809 |
| 8 | lig_jmc_28 | 364.23 | 0.853 | 2.86 | 0.963 | 0.843 | 0.647 | 1.807 |
| 9 | lig_ejm_47 | 364.23 | 0.846 | 2.06 | 0.956 | 0.843 | 0.653 | 1.800 |
| 10 | lig_ejm_45 | 364.23 | 0.827 | 2.13 | 0.951 | 0.837 | 0.714 | 1.788 |
| 11 | lig_ejm_50 | 340.17 | 0.798 | 2.15 | 0.998 | 0.776 | 0.795 | 1.774 |
| 12 | lig_ejm_48 | 378.26 | 0.805 | 2.08 | 0.923 | 0.839 | 0.653 | 1.761 |
| Ref. | **lig_ejm_42** | **338.19** | **0.885** | **2.04** | — | — | — | — |

**Method.** Each supplied SDF conformer was rigidly overlaid on the supplied `lig_ejm_42` conformer without changing its molecular identity or generating a new conformer. The combined score is **shape similarity + pharmacophore-feature (“color”) similarity**; each component ranges from 0 to 1, so the combined score ranges from 0 to 2. Higher scores rank first. The fingerprint column is a separate, chirality-aware Morgan-fingerprint Tanimoto comparison and does **not** enter the combined score. MW, QED, and estimated synthetic accessibility were calculated from the input SMILES; lower SA scores suggest easier synthesis. All 13 SDF molecular identities matched their CSV SMILES, and there were no unsuccessful comparisons. The reference was not ranked against itself.

Similarity supports prioritizing compounds for further study, **not** a conclusion that they bind TYK2 more strongly. Binding depends on the protein-bound pose, interactions, solvation, and other effects not established by these ligand-only comparisons.