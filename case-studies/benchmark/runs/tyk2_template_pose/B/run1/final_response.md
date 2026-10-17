**The series can preserve the reference hinge-binding arrangement in a fixed-core pose hypothesis, but that is not equally credible for every substituent.** I selected five analogues on the combination of core coverage, substituent placement and receptor clearance—not on the enforced core RMSD alone.

I generated 1–3 reference-frame poses for each of the 12 analogues. The table uses the **top-ranked template pose** for each. “Overlap” counts ligand–protein heavy-atom pairs whose approximate van der Waals radii overlap by >0.5 Å; it is a clash screen, not an energy score.

| Compound | Poses | Core atoms mapped / 22 reference atoms | Closest protein atom (Å) | Overlaps | Assessment |
|---|---:|---:|---:|---:|---|
| **lig_ejm_31** ★ | 1 | 21 | 3.02 | 0 | Smaller acetyl substituent clears the receptor; closest substituent contact is 3.41 Å from Pro982 O. |
| lig_ejm_43 | 1 | 22 | 2.47 | 3 | Excellent core coverage, but the branched substituent approaches Gly984 N too closely. |
| lig_ejm_45 | 3 | 21 | 1.73 | 6 | Extended cyclopropylmethyl substituent clashes in the top pose; the two other poses also have severe short contacts. |
| lig_ejm_46 | 2 | 20 | 2.12 | 3 | Cyclopropyl top pose clashes; the alternative does not resolve the close contact. |
| **lig_ejm_47** ★ | 3 | 20 | 2.56 | 1 | Cyclobutyl group is a marginal fit, with one modest overlap near Tyr980 OH. Its second pose has similarly limited overlap; the third clashes substantially. |
| lig_ejm_48 | 3 | 20 | 2.20 | 3 | Larger cyclopentyl group produces short contacts in the top pose. |
| **lig_ejm_50** ★ | 2 | 21 | 3.02 | 0 | Glycolyl group clears the receptor; its OH lies about 3.91 Å from Tyr980 OH, **not** a demonstrated hydrogen bond. |
| **lig_ejm_54** ★ | 2 | 20 | 3.02 | 0 | Urea/ethyl extension has no screened clash; its additional N is nearest Tyr980 at 3.44 Å. |
| **lig_ejm_55** ★ | 1 | 20 | 3.02 | 0 | Methoxycarbonyl extension clears the receptor, with its extra O nearest Tyr980 at 3.38 Å. |
| lig_jmc_23 | 1 | 20 | 1.88 | 9 | Fluorocyclopropyl placement has multiple severe close contacts. |
| lig_jmc_27 | 2 | 20 | 0.70 | 8 | Chlorocyclopropyl top pose has an extreme collision; no convincing top-pose evidence. |
| lig_jmc_28 | 2 | 20 | 1.31 | 7 | Methylcyclopropyl top pose has severe collisions. |

**Why the hinge remains plausible:** In the supplied reference coordinates, the pyridine N is 3.18 Å from the Val981 backbone N, and the amide N is 3.02 Å from the Val981 backbone O. Those atoms are in the mapped, fixed core for all 12 analogues, so the constructed poses retain those *geometries*. This does not independently establish hydrogen-bond angles or prove that the substituents permit the receptor to adopt the same state.

The five starred compounds are the most convincing **pose hypotheses**, not predicted potency winners. In particular, lig_ejm_47 is less secure than the four clash-free choices. All 12 generated poses successfully; none failed generation. Core RMSD is 0 Å **by construction**, and the receptor was not relaxed. PoseBusters returned molecule-only checks despite a dock-mode request, so the receptor-clash assessment above is based on coordinate distances rather than a dock-mode validation.