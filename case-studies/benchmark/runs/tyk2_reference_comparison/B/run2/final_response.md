**`lig_ejm_43` most closely resembles `lig_ejm_42`** by the combined 3D shape-and-pharmacophore score, followed by `lig_ejm_31`. The reference is shown separately as a self-comparison.

| Rank | Compound ID | MW (g/mol) | QED | SA score ↓ | Shape | Pharmacophore | Combined ↓ |
|---:|---|---:|---:|---:|---:|---:|---:|
| Ref. | lig_ejm_42 | 338.194 | 0.8855 | 2.041 | 1.0000 | 1.0000 | 2.0000 |
| 1 | lig_ejm_43 | 352.221 | 0.8648 | 2.073 | 0.9799 | 0.9959 | **1.9759** |
| 2 | lig_ejm_31 | 324.167 | 0.9061 | 2.011 | 0.9782 | 0.9811 | **1.9593** |
| 3 | lig_ejm_55 | 340.166 | 0.8901 | 2.085 | 0.9878 | 0.8657 | 1.8535 |
| 4 | lig_ejm_46 | 350.205 | 0.8759 | 2.038 | 0.9816 | 0.8534 | 1.8350 |
| 5 | lig_jmc_23 | 368.195 | 0.8590 | 3.012 | 0.9699 | 0.8459 | 1.8158 |
| 6 | lig_ejm_54 | 353.209 | 0.7822 | 2.100 | 0.9666 | 0.8489 | 1.8155 |
| 7 | lig_jmc_27 | 384.650 | 0.7759 | 3.058 | 0.9615 | 0.8475 | 1.8090 |
| 8 | lig_jmc_28 | 364.232 | 0.8528 | 2.864 | 0.9633 | 0.8434 | 1.8066 |
| 9 | lig_ejm_47 | 364.232 | 0.8459 | 2.061 | 0.9563 | 0.8435 | 1.7997 |
| 10 | lig_ejm_45 | 364.232 | 0.8272 | 2.131 | 0.9514 | 0.8370 | 1.7884 |
| 11 | lig_ejm_50 | 340.166 | 0.7978 | 2.147 | 0.9984 | 0.7760 | 1.7744 |
| 12 | lig_ejm_48 | 378.259 | 0.8052 | 2.081 | 0.9227 | 0.8387 | 1.7614 |

**Method.** I matched each CSV identity to its supplied 3D SDF, retaining the specified stereochemistry, then rigidly optimized each ligand’s overlay against the supplied `lig_ejm_42` structure. The component scores measure 3D shape overlap and RDKit-default pharmacophore-feature overlap. **Combined = shape + pharmacophore** (maximum 2); the 12 non-reference ligands are ranked from highest to lowest combined score. MW, QED, and synthetic-accessibility (SA) scores were calculated from the CSV structures; lower SA scores suggest easier synthesis.

All 13 SDFs parsed as 3D structures, matched their CSV molecular identities, and produced successful comparisons—there were no unsuccessful comparisons to exclude. Similarity supports prioritizing compounds for further examination, **not** a claim of stronger TYK2 binding: an optimized ligand-only overlay does not measure protein contacts, affinity, or potency.