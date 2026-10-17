## TYK2 binding-mode assessment

**Five analogues have the most convincing pose evidence:** `lig_ejm_31`, `lig_ejm_50`, `lig_ejm_54`, `lig_ejm_55`, and `lig_ejm_47`. They retain the reference-positioned core and have at least one hypothesis that passes all 22 PoseBusters dock-mode checks against `protein.pdb`.

I generated **23 hypotheses across all 12 analogues** (one to three each). The template fixes mapped core atoms in the supplied reference coordinate frame, so **mapped-core RMSD is 0.00 Å by construction**, not independent evidence that the compounds bind that way. In every hypothesis, the positioned pyridine N is 3.18 Å from the Val981 backbone N, and the positioned amide N is 3.02 Å from its backbone O—geometry consistent with retaining the reference hinge contacts, subject to donor–acceptor orientation.

| Compound | Core coverage* | Poses | Fewest receptor clashes | Assessment |
|---|---:|---:|---:|---|
| **lig_ejm_31** | 21/21 (100%) | 1 | **0** | **Select.** Closest, smaller acyl substituent; all dock-mode checks pass. |
| lig_ejm_43 | 22/23 (96%) | 1 | 1 | Isopropyl extension approaches Gly984 to 2.47 Å; fails minimum protein distance. |
| lig_ejm_45 | 21/24 (88%) | 3 | 2 | Cyclopropylmethyl extension points toward Tyr980; all poses clash. |
| lig_ejm_46 | 20/23 (87%) | 2 | 3 | Cyclopropyl substituent approaches Tyr980; neither pose passes. |
| **lig_ejm_47** | 20/24 (83%) | 3 | **0** | **Select, cautiously.** Two cyclobutyl orientations pass; a third has five clashes. The passing rank-1 pose still approaches Tyr980 to 2.56 Å. |
| lig_ejm_48 | 20/25 (80%) | 3 | 3 | Larger cyclopentyl group crowds Tyr980 in every pose. |
| **lig_ejm_50** | 21/22 (95%) | 2 | **0** | **Select.** Hydroxymethyl extension has a clear rank-1 pose; alternative has one clash. No new hydrogen bond is established by this assessment. |
| **lig_ejm_54** | 20/23 (87%) | 2 | **0** | **Select.** Both urea-tail orientations pass; added group extends toward Tyr980/Pro982 without a detected clash. |
| **lig_ejm_55** | 20/22 (91%) | 1 | **0** | **Select.** Methyl-carbamate extension has a passing pose and no detected receptor clash. |
| lig_jmc_23 | 20/24 (83%) | 1 | 3 | Fluorocyclopropyl group points into Tyr980; clash-limited. |
| lig_jmc_27 | 20/24 (83%) | 2 | 5 | Chlorocyclopropyl group severely conflicts with Tyr980; neither pose passes. |
| lig_jmc_28 | 20/24 (83%) | 2 | 3 | Methylcyclopropyl group conflicts with Tyr980 in both poses. |

\*Mapped heavy atoms divided by analogue heavy atoms; each mapped core also covers **91–100% of the 22-heavy-atom reference**. All 12 compounds produced poses; **none failed generation**, but seven had no clash-free hypothesis. Substituent-facing Tyr980 is the principal geometric constraint across the unsuccessful assessments.

These are **fixed-core, static-receptor hypotheses**, not measured affinities or independently docked binding modes. The supplied reference is propionyl-substituted, whereas the `protein.pdb` header describes a cyclopropylcarbonyl ligand; that provenance difference further warrants checking the reference pose against the original experimental complex before interpreting the selections as validated binding modes.