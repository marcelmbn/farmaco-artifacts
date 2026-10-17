## TYK2 reference-mode assessment

**Five analogues have convincing pose *hypotheses*:** `lig_ejm_50`, `lig_ejm_54`, `lig_ejm_55`, `lig_ejm_47` and `lig_ejm_31`. Each has a hypothesis that preserves the reference hinge contacts and passes the receptor-clash and ligand-geometry checks. This is evidence of geometric compatibility, not predicted binding affinity.

The bound `lig_ejm_42` pose makes two hinge hydrogen bonds to **Val981**, at donor–acceptor distances of **3.18 and 3.02 Å**. I generated **23 hypotheses across all 12 analogues** (one to three each), keeping their matched core in the reference coordinate frame. The mapped-core RMSD is **0 Å by construction**; it is *not* independent evidence that the core would bind there. All hypotheses retain the two Val981 contacts because that region was fixed.

| Analogue | Poses | Matched core / reference¹ | Best pose²: protein clashes | Assessment |
|---|---:|---:|---:|---|
| **lig_ejm_50** | 2 | 21/22 | #1: **0** | **Select.** Hydroxyacetyl replacement fits without a detected clash; its alternative pose has one clash. |
| **lig_ejm_54** | 2 | 20/22 | #1 and #2: **0** | **Select.** Both sampled urea-substituent orientations pass; PLIP also identifies a Pro982 hydrogen bond in these hypotheses. |
| **lig_ejm_55** | 1 | 20/22 | #1: **0** | **Select.** Compact carbamate substituent fits; only one distinct hypothesis was obtained. |
| **lig_ejm_47** | 3 | 20/22 | #1 and #2: **0** | **Select.** Two cyclobutyl orientations fit; the third has five clashes. |
| **lig_ejm_31** | 1 | 21/22 | #1: **0** | **Select.** Shortened acetyl substituent retains the reference geometry without a detected clash, though it may forgo substituent contacts. |
| lig_ejm_43 | 1 | 22/22 | #1: 1 | Close geometric match, but its branched substituent fails the receptor minimum-distance check. |
| lig_ejm_45 | 3 | 21/22 | #1: 2 | Extended cyclopropyl-containing substituent clashes in every sampled orientation (2–4 clashes). |
| lig_ejm_46 | 2 | 20/22 | #1: 3 | Cyclopropyl substituent clashes in both orientations (3–4). |
| lig_ejm_48 | 3 | 20/22 | #1: 3 | Larger cyclopentyl substituent clashes in all three orientations. |
| lig_jmc_23 | 1 | 20/22 | #1: 3 | Fluorocyclopropyl orientation fails the receptor-distance check. |
| lig_jmc_27 | 2 | 20/22 | #2: 5 | Chlorocyclopropyl group clashes in both orientations (5–7). |
| lig_jmc_28 | 2 | 20/22 | #2: 3 | Methylcyclopropyl group clashes in both orientations (3–6). |

¹ Reference has 22 heavy atoms. Matched-core coverage is 91–100% of that reference, but includes atoms deliberately held fixed. ² Clash counts are PoseBusters protein pairwise clashes; the listed pose is the least-clashing one, with rank #1 preferred on a tie.

**Interpretation and limits.** All 12 assessments completed; none failed computationally. **Seven analogues had no clash-free hypothesis** in the sampled orientations, rather than being shown incapable of binding. Conversely, the seven clash-free *poses* belong to only the five selected analogues. Substituent fit distinguishes the series more than hinge retention does: the fixed-core method makes the Val981 interactions largely inevitable. The receptor was not relaxed, and these hypotheses have not established binding energies or experimentally confirmed modes.