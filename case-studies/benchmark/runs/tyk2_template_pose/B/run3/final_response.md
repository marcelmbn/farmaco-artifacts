**Four analogues have convincing reference-frame pose hypotheses:** `lig_ejm_31`, `lig_ejm_50`, `lig_ejm_54` and `lig_ejm_55`. The other eight retain the mapped core but place at least one substituent in a receptor clash.

I generated 1–3 hypotheses per analogue by fixing a **20-heavy-atom shared core** to `lig_ejm_42.sdf` and sampling the remaining atoms. The core covers 20/22 reference heavy atoms; its mapped RMSD is **0.00 Å by construction**, not an independent docking result. This positioning preserves the reference hinge geometry: pyridine N–Val981 backbone N **3.18 Å** and ligand amide N–Val981 backbone O **3.02 Å**. The reference pose itself has a **3.02 Å** minimum receptor heavy-atom separation and no pairs below 2.7 Å.

| Compound | Hypotheses | Core coverage, analogue | Best receptor-compatible hypothesis: minimum separation; pairs <2.7 Å | Assessment |
|---|---:|---:|---|---|
| **lig_ejm_31** | 1 | 20/21 | **3.02 Å; 0** | **Select.** Smaller acetyl group points toward Pro982 without a clash. |
| lig_ejm_43 | 3 | 20/23 | 2.39 Å; 2 | Isopropyl branch crowds Gly984; none of the three resolves the clash. |
| lig_ejm_45 | 3 | 20/24 | 2.54 Å; 3 | Even the least-clashing sampled cyclopropylmethyl orientation crowds the receptor; other poses are worse. |
| lig_ejm_46 | 2 | 20/23 | 2.12 Å; 3 | Cyclopropyl group clashes near Tyr980. |
| lig_ejm_47 | 3 | 20/24 | 2.56 Å; 1 | Closest excluded case: a cyclobutyl carbon approaches Tyr980 OH; another orientation clashes more severely. |
| lig_ejm_48 | 3 | 20/25 | 2.20 Å; 3 | Larger cyclopentyl group encroaches on Tyr980. |
| **lig_ejm_50** | 2 | 20/22 | **3.02 Å; 0** | **Select.** Hydroxyacetyl group fits the reference-side space; its OH is **3.87 Å** from Tyr980 OH, so no new hydrogen bond is established. |
| **lig_ejm_54** | 2 | 20/23 | **3.02 Å; 0** | **Select.** Ethylurea extension has a clash-free sampled orientation. Its terminal N is **3.49 Å** from Pro982 O—a possible, unverified interaction. |
| **lig_ejm_55** | 1 | 20/22 | **3.02 Å; 0** | **Select.** Methyl carbamate fits without a short receptor contact. |
| lig_jmc_23 | 1 | 20/24 | 1.88 Å; 9 | Fluorocyclopropyl substituent clashes near Tyr980; no viable sampled alternative. |
| lig_jmc_27 | 2 | 20/24 | 1.72 Å; 6 | Chlorocyclopropyl substituent severely overlaps the Tyr980/Gly984 region. |
| lig_jmc_28 | 2 | 20/24 | 2.08 Å; 5 | Methylcyclopropyl substituent clashes near Pro982; the other pose is worse. |

Thus **all 12 analogues were assessed and all generated poses**, but only four have a sampled substituent orientation as clash-free as the reference under this fixed-receptor check. The hinge distances and zero core RMSD support *compatibility with an imposed reference mode*; they do not establish that the analogues will adopt it experimentally. Receptor relaxation or alternative binding modes could change the exclusions.