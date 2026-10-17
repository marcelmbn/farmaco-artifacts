## TYK2 binding-mode assessment

**Five analogues have a clash-free pose hypothesis with the reference core retained:** `lig_ejm_31`, `lig_ejm_47`, `lig_ejm_50`, `lig_ejm_54`, and `lig_ejm_55`. These are geometric hypotheses, not evidence of binding affinity.

I generated **25 poses across all 12 analogues** (one to three each) against the supplied receptor. The shared 20-heavy-atom dichlorobenzamide–pyridyl bis-amide core was fixed in the `lig_ejm_42` coordinate frame. It covers **20/22 reference heavy atoms**; its mapped RMSD is **0 Å by construction**, so that value does *not* independently validate the binding mode. In the reference complex, the pyridine N and amide NH form two modeled hinge hydrogen bonds with **Val981**. The corresponding contacts appear in each assessed analogue because the contacting core was constrained.

| Analogue | Poses | Core coverage* | Best assessed pose: receptor clashes | Substituent orientation and assessment |
|---|---:|---:|---:|---|
| **lig_ejm_31** | 1 | 95% | **0** | Small acetyl extension fits; nearest receptor distance 3.02 Å. **Select.** |
| lig_ejm_43 | 3 | 87% | 2 | Branched extension approaches Gly984 to 2.39 Å; no clash-free hypothesis. |
| lig_ejm_45 | 3 | 83% | 1 | Best *clash* result is pose 3, not pose 1; extension approaches Leu983 to 2.54 Å. Unresolved. |
| lig_ejm_46 | 2 | 87% | 3 | Cyclopropyl extension approaches Tyr980 to 2.12 Å; neither pose clears clashes. |
| **lig_ejm_47** | 3 | 83% | **0** in poses 1–2 | Cyclobutyl extension occupies the reference-side region; closest contact 2.56 Å at Tyr980. Pose 3 clashes. **Select, with less margin than the smaller extensions.** |
| lig_ejm_48 | 3 | 80% | 3 | Larger cyclopentyl extension approaches Tyr980 to 2.20 Å; all poses clash. |
| **lig_ejm_50** | 2 | 91% | **0** in pose 1 | Hydroxy-containing extension stays near the reference extension; nearest receptor distance 3.02 Å. Pose 2 has one clash. **Select.** |
| **lig_ejm_54** | 2 | 87% | **0** in both | Urea extension fits without a flagged clash; nearest distance 3.02 Å. A modeled additional Pro982 hydrogen bond merits checking. **Select.** |
| **lig_ejm_55** | 1 | 91% | **0** | Carbamate extension fits; nearest receptor distance 3.02 Å. **Select.** |
| lig_jmc_23 | 1 | 83% | 3 | Fluorocyclopropyl extension approaches Tyr980 to 1.88 Å; no acceptable sampled pose. |
| lig_jmc_27 | 2 | 83% | 5 | Chlorocyclopropyl extension clashes strongly; even the better pose reaches 1.72 Å near Gly984. |
| lig_jmc_28 | 2 | 83% | 3 | Methylcyclopropyl extension clashes in both poses; better pose reaches 2.08 Å near Pro982. |

\*Fraction of that analogue’s heavy atoms contained in the fixed 20-atom core. Clash counts are PoseBusters protein-pairwise clashes for the **least-clashing sampled pose**, not estimated energies.

All 12 compounds produced poses; **seven did not produce a clash-free pose** within the sampled, fixed-core hypotheses. Their hinge contacts alone do not rescue those steric conflicts. Conversely, the five selected poses warrant unconstrained refinement and experimental testing: fixing the core and sampling at most three alternatives cannot establish that their substituents—or the whole ligand—adopt these orientations in a bound complex.