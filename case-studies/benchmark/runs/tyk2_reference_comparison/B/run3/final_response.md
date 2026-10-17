**Closest to `lig_ejm_42`: `lig_ejm_43` and `lig_ejm_31`.** They have the highest combined three-dimensional shape and pharmacophore-feature scores among the 12 other supplied ligands.

| Rank | Compound ID | MW (g/mol) | QED | SA score ↓ | Shape | Pharmacophore | Combined ↑ |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | lig_ejm_43 | 352.221 | 0.865 | 2.073 | 0.9799 | 0.9959 | **1.9759** |
| 2 | lig_ejm_31 | 324.167 | 0.906 | 2.011 | 0.9782 | 0.9811 | **1.9593** |
| 3 | lig_ejm_55 | 340.166 | 0.890 | 2.085 | 0.9878 | 0.8657 | **1.8535** |
| 4 | lig_ejm_46 | 350.205 | 0.876 | 2.038 | 0.9816 | 0.8534 | **1.8350** |
| 5 | lig_jmc_23 | 368.195 | 0.859 | 3.012 | 0.9699 | 0.8459 | **1.8158** |
| 6 | lig_ejm_54 | 353.209 | 0.782 | 2.100 | 0.9666 | 0.8489 | **1.8155** |
| 7 | lig_jmc_27 | 384.650 | 0.776 | 3.058 | 0.9615 | 0.8475 | **1.8090** |
| 8 | lig_jmc_28 | 364.232 | 0.853 | 2.864 | 0.9633 | 0.8434 | **1.8066** |
| 9 | lig_ejm_47 | 364.232 | 0.846 | 2.061 | 0.9563 | 0.8435 | **1.7997** |
| 10 | lig_ejm_45 | 364.232 | 0.827 | 2.131 | 0.9514 | 0.8370 | **1.7884** |
| 11 | lig_ejm_50 | 340.166 | 0.798 | 2.147 | 0.9984 | 0.7760 | **1.7744** |
| 12 | lig_ejm_48 | 378.259 | 0.805 | 2.081 | 0.9227 | 0.8387 | **1.7614** |
| Reference | lig_ejm_42 | 338.194 | 0.885 | 2.041 | — | — | — |

**Method.** I checked that each CSV identity matched its supplied SDF structure, then compared each of the 12 supplied 3D conformers with `lig_ejm_42.sdf` using an optimized rigid overlay and RDKit-default pharmacophore features. The **combined score is shape score + pharmacophore (“color”) score**; each component ranges from 0 to 1, so the combined score ranges from 0 to 2. Molecular weight, QED, and estimated synthetic-accessibility (SA) score were calculated from the supplied SMILES; lower SA scores indicate easier predicted synthesis. All 12 comparisons succeeded. The reference was not ranked against itself.

These scores support **geometric and feature resemblance to the reference conformer**, not stronger TYK2 binding. They do not assess receptor contacts, conformational preferences in the binding site, affinity, or potency.