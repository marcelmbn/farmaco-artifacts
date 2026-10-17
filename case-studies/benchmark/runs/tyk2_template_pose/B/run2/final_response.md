## TYK2 reference-mode assessment

I generated **23 reference-core-constrained pose hypotheses** across all 12 analogues (one to three per compound) and checked their substituents against the receptor. Every generated pose places its mapped core at **0.0 Å RMSD** from the reference *by construction*; that value is not independent evidence of binding. The reference pyridine N and adjacent amide N are positioned 3.18 Å from the backbone N and 3.02 Å from the backbone O of **Val981**, respectively. Those putative hinge-contact distances are retained in every constrained hypothesis, but hydrogen-bond geometry and binding have not been established independently.

| Compound | Poses | Core coverage¹ | Best substituent assessment | Decision |
|---|---:|---:|---|---|
| **lig_ejm_31** | 1 | 21/22 | Shorter acyl group; no protein heavy-atom contact <2.7 Å | **Select** |
| lig_ejm_43 | 1 | 22/22 | Extra methyl points toward Gly984 backbone N, **2.47 Å** | Do not select |
| lig_ejm_45 | 3 | 21/22 | Cyclopropylmethyl extension collides with Tyr980; best minimum **1.73 Å** | Do not select |
| lig_ejm_46 | 2 | 20/22 | Cyclopropyl substituent approaches Tyr980 at **2.12 Å** | Do not select |
| **lig_ejm_47** | 3 | 20/22 | Cyclobutyl group has one short contact to Tyr980 OH, **2.56 Å**, in each of two equivalent best orientations; third pose is worse | **Conditional select** |
| lig_ejm_48 | 3 | 20/22 | Larger cyclopentyl group crowds Tyr980; best minimum **2.20 Å** | Do not select |
| **lig_ejm_50** | 2 | 21/22 | Hydroxyl-directed pose is clear of clashes (new O minimum **3.91 Å**); alternative clashes with Tyr980 | **Select** |
| **lig_ejm_54** | 2 | 20/22 | Both ethylurea orientations clear of <2.7 Å contacts; new-atom minima **3.44/3.35 Å** | **Select** |
| **lig_ejm_55** | 1 | 20/22 | Methoxycarbonyl group clear of <2.7 Å contacts; new-atom minimum **3.38 Å** | **Select** |
| lig_jmc_23 | 1 | 20/22 | Fluorocyclopropyl group collides with Tyr980, minimum **1.88 Å** | Do not select |
| lig_jmc_27 | 2 | 20/22 | Chlorocyclopropyl orientations clash; minima **0.70/1.72 Å** | Do not select |
| lig_jmc_28 | 2 | 20/22 | Methylcyclopropyl orientations clash; minima **1.31/2.08 Å** | Do not select |

¹ Mapped heavy atoms out of the reference’s 22 heavy atoms. All 12 assessments generated poses; none failed computationally. Contacts quoted are minimum **new-substituent–protein heavy-atom** distances. A distance below 2.7 Å is a clash-screening flag, not a full energy calculation.

**Prioritize `lig_ejm_31`, `lig_ejm_50`, `lig_ejm_54`, and `lig_ejm_55`** for reference-mode follow-up: their proposed substituent orientations leave the fixed hinge geometry intact without a flagged receptor clash. **`lig_ejm_47` is a fifth, lower-confidence choice**: it retains a plausible orientation but its 2.56 Å carbon–Tyr980 OH contact needs receptor relaxation or experimental confirmation. The other seven have short contacts in every sampled orientation, so retaining the reference mode would require appreciable local rearrangement or a different substituent pose. These are ligand-template hypotheses, not receptor-relaxed docking results or affinity predictions.