**`lig_ejm_46` is the closest of the 12 supplied ligands to `lig_ejm_42`** by the combined 3D shape and pharmacophore score, followed by `lig_ejm_31` and `lig_ejm_43`.

| Rank | Compound ID | MW (Da) | QED | SA score | Shape | Pharmacophore | Combined |
|---:|---|---:|---:|---:|---:|---:|---:|
| Ref. | lig_ejm_42 | 338.19 | 0.885 | 2.04 | 1.0000 | 1.0000 | 1.0000 |
| 1 | lig_ejm_46 | 350.21 | 0.876 | 2.04 | 0.9511 | 0.9458 | **0.9485** |
| 2 | lig_ejm_31 | 324.17 | 0.906 | 2.01 | 0.9338 | 0.9405 | 0.9372 |
| 3 | lig_ejm_43 | 352.22 | 0.865 | 2.07 | 0.9043 | 0.9346 | 0.9195 |
| 4 | lig_jmc_27 | 384.65 | 0.776 | 3.06 | 0.8887 | 0.9436 | 0.9162 |
| 5 | lig_jmc_23 | 368.20 | 0.859 | 3.01 | 0.9252 | 0.8691 | 0.8972 |
| 6 | lig_jmc_28 | 364.23 | 0.853 | 2.86 | 0.8915 | 0.8949 | 0.8932 |
| 7 | lig_ejm_47 | 364.23 | 0.846 | 2.06 | 0.8917 | 0.8930 | 0.8924 |
| 8 | lig_ejm_45 | 364.23 | 0.827 | 2.13 | 0.8910 | 0.8791 | 0.8850 |
| 9 | lig_ejm_55 | 340.17 | 0.890 | 2.08 | 0.9304 | 0.8230 | 0.8767 |
| 10 | lig_ejm_50 | 340.17 | 0.798 | 2.15 | 0.9745 | 0.7777 | 0.8761 |
| 11 | lig_ejm_48 | 378.26 | 0.805 | 2.08 | 0.8491 | 0.8443 | 0.8467 |
| 12 | lig_ejm_54 | 353.21 | 0.782 | 2.10 | 0.8942 | 0.7858 | 0.8400 |

I used the supplied, shared-coordinate SDF conformers without changing their molecular identities or poses. **Shape** is RDKit’s heavy-atom shape Tanimoto similarity. **Pharmacophore** is a 0–1 spatial match score for donor, acceptor, aromatic, and nonaromatic hydrophobe features: same-family features are paired optimally, with each pair weighted by `exp(−distance² / (2 Å²))`, then normalized by the feature counts. **Combined = (shape + pharmacophore) / 2**; higher scores rank first. MW and QED come from the CSV molecular identities, and SA is RDKit’s synthetic accessibility score, where lower generally indicates easier synthesis.

All 13 CSV identities matched their SDF structures, and all comparisons succeeded. The full results and reproducible method are in [tyk2_similarity_ranking.csv](workspace/tyk2_similarity_ranking.csv) and [compare_tyk2.py](workspace/compare_tyk2.py).

These scores support resemblance in the supplied poses and feature placement. They **do not establish stronger TYK2 binding**: affinity also depends on protein interactions, conformational strain, solvation, and other effects that this comparison does not measure.