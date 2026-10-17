**lig_ejm_46 is the closest match** to `lig_ejm_42` by the combined 3D shape and pharmacophore score. All 13 CSV identities matched their SDF structures, and all 12 comparisons succeeded.

| Rank | Compound ID | MW (Da) | QED | SA score | Shape | Pharmacophore | Combined |
|---:|---|---:|---:|---:|---:|---:|---:|
| Ref. | lig_ejm_42 | 338.194 | 0.8855 | 2.0408 | 1.0000 | 1.0000 | 1.0000 |
| 1 | lig_ejm_46 | 350.205 | 0.8759 | 2.0383 | 0.9511 | 0.9994 | **0.9753** |
| 2 | lig_ejm_43 | 352.221 | 0.8648 | 2.0733 | 0.9043 | 0.9968 | 0.9505 |
| 3 | lig_ejm_47 | 364.232 | 0.8459 | 2.0609 | 0.8917 | 0.9975 | 0.9446 |
| 4 | lig_ejm_31 | 324.167 | 0.9061 | 2.0106 | 0.9338 | 0.9522 | 0.9430 |
| 5 | lig_jmc_23 | 368.195 | 0.8590 | 3.0119 | 0.9252 | 0.9560 | 0.9406 |
| 6 | lig_ejm_45 | 364.232 | 0.8272 | 2.1307 | 0.8910 | 0.9550 | 0.9230 |
| 7 | lig_jmc_28 | 364.232 | 0.8528 | 2.8638 | 0.8915 | 0.9544 | 0.9230 |
| 8 | lig_ejm_48 | 378.259 | 0.8052 | 2.0808 | 0.8491 | 0.9966 | 0.9229 |
| 9 | lig_jmc_27 | 384.650 | 0.7759 | 3.0579 | 0.8887 | 0.9555 | 0.9221 |
| 10 | lig_ejm_50 | 340.166 | 0.7978 | 2.1469 | 0.9745 | 0.8695 | 0.9220 |
| 11 | lig_ejm_55 | 340.166 | 0.8901 | 2.0849 | 0.9304 | 0.9086 | 0.9195 |
| 12 | lig_ejm_54 | 353.209 | 0.7822 | 2.0995 | 0.8942 | 0.9084 | 0.9013 |

The comparison uses the supplied SDF coordinates directly. Shape is RDKit’s 3D shape Tanimoto similarity. Pharmacophore similarity matches donor, acceptor, aromatic, and hydrophobe features one to one, weighting each match by its 3D separation with a 1 Å Gaussian. **Combined score = (shape similarity + pharmacophore similarity) / 2**; higher scores rank first. MW and QED use RDKit, and SA uses the RDKit synthetic accessibility scorer; lower SA scores indicate easier predicted synthesis.

These scores support resemblance to the reference’s supplied pose and feature arrangement. They **do not establish stronger TYK2 binding**: affinity also depends on protein interactions, solvation, conformational changes, and experimental conditions. The [ranking CSV](workspace/tyk2_similarity_ranking.csv) and [calculation script](workspace/tyk2_compare.py) preserve the inputs and comparison status.