## TYK2 ligand comparison

**`lig_ejm_43` is the closest overall match to `lig_ejm_42`**, followed by `lig_ejm_31`. Rankings use the combined three-dimensional shape and pharmacophore score, not molecular weight, QED, synthetic accessibility, or fingerprint similarity.

| Rank | Compound ID | MW (g/mol) | QED | SA score ↓ | 3D shape | Pharmacophore | Fingerprint | Combined ↑ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| Ref. | lig_ejm_42 | 338.194 | 0.885 | 2.041 | — | — | — | — |
| 1 | lig_ejm_43 | 352.221 | 0.865 | 2.073 | 0.980 | 0.996 | 0.702 | **1.9759** |
| 2 | lig_ejm_31 | 324.167 | 0.906 | 2.011 | 0.978 | 0.981 | 0.750 | **1.9593** |
| 3 | lig_ejm_55 | 340.166 | 0.890 | 2.085 | 0.988 | 0.866 | 0.717 | 1.8535 |
| 4 | lig_ejm_46 | 350.205 | 0.876 | 2.038 | 0.982 | 0.853 | 0.717 | 1.8350 |
| 5 | lig_jmc_23 | 368.195 | 0.859 | 3.012 | 0.970 | 0.846 | 0.615 | 1.8158 |
| 6 | lig_ejm_54 | 353.209 | 0.782 | 2.100 | 0.967 | 0.849 | 0.745 | 1.8155 |
| 7 | lig_jmc_27 | 384.650 | 0.776 | 3.058 | 0.962 | 0.847 | 0.627 | 1.8090 |
| 8 | lig_jmc_28 | 364.232 | 0.853 | 2.864 | 0.963 | 0.843 | 0.647 | 1.8066 |
| 9 | lig_ejm_47 | 364.232 | 0.846 | 2.061 | 0.956 | 0.843 | 0.653 | 1.7997 |
| 10 | lig_ejm_45 | 364.232 | 0.827 | 2.131 | 0.951 | 0.837 | 0.714 | 1.7884 |
| 11 | lig_ejm_50 | 340.166 | 0.798 | 2.147 | 0.998 | 0.776 | 0.795 | 1.7744 |
| 12 | lig_ejm_48 | 378.259 | 0.805 | 2.081 | 0.923 | 0.839 | 0.653 | 1.7614 |

**Method.** Each supplied SDF conformer was rigidly overlaid on the supplied `lig_ejm_42` conformer, then scored separately for 3D shape and RDKit-default pharmacophore (“color”) feature overlap. **Combined = shape score + pharmacophore score** (maximum 2); higher is better. The separate fingerprint column is chirality-aware Morgan radius-2 Tanimoto similarity and does **not** enter that sum. MW, QED, and heuristic SA scores were calculated from the CSV molecular identities; lower SA scores indicate easier predicted synthesis.

All 13 SDFs matched their corresponding CSV identities, and **all 12 reference comparisons succeeded**. The reference has no ranked self-comparison, hence its similarity cells are blank. For example, `lig_ejm_50` has the highest shape score but weaker pharmacophore overlap, so it ranks eleventh overall.

These scores support **resemblance to the reference under this conformer-and-overlay method**. They do not establish a binding pose, stronger TYK2 binding, or greater potency; those questions require protein-aware assessment and experimental evidence.