**The series can retain the reference binding geometry in anchored pose hypotheses.** All 12 analogues share a 20-heavy-atom core with the bound ligand, and each yielded at least one receptor-frame pose. The core and Val981 hinge geometry were restrained to the reference, so this is evidence of geometric compatibility, not proof of binding or affinity.

| Analogue | Core coverage | Pose assessment |
|---|---:|---|
| **lig_ejm_31** | 20/21 | **Selected.** Reference-like methyl direction; no severe tail clash. |
| **lig_ejm_43** | 20/23 | **Selected.** One well-packed isopropyl orientation near Tyr980, Pro982 and Gly984; its alternative clashes with Pro982. |
| lig_ejm_45 | 20/24 | Cyclopropylmethyl fits sterically, but neither retained optimization converged. |
| **lig_ejm_46** | 20/23 | **Selected.** Compact cyclopropyl group fits near Tyr980 and Pro982. |
| **lig_ejm_47** | 20/24 | **Selected.** Cyclobutyl group fills the same region without a severe clash. |
| lig_ejm_48 | 20/25 | One cyclopentyl pose fits; an alternative clashes with Pro982. |
| **lig_ejm_50** | 20/22 | **Selected.** Hydroxymethyl attachment is close to the reference direction and clash-free; no clear new protein hydrogen bond appears. |
| lig_ejm_54 | 20/23 | A converged urea pose is clash-free, but the lowest-objective pose did not converge. |
| lig_ejm_55 | 20/22 | Clash-free carbamate pose, with a larger attachment shift from the reference. |
| lig_jmc_23 | 20/24 | One fluorocyclopropyl pose fits; two alternatives have severe overlaps. |
| lig_jmc_27 | 20/24 | One chlorocyclopropyl pose fits; the alternative has seven severe overlaps. |
| lig_jmc_28 | 20/24 | One methylcyclopropyl pose fits; the alternative has five severe overlaps. |

The [full report](workspace/binding_mode_report.md) gives contact distances and selection reasons. The [pose files](workspace/pose_hypotheses) contain 22 hypotheses across the 12 analogues; [pose_assessment.json](workspace/pose_assessment.json) records per-pose geometry and convergence.