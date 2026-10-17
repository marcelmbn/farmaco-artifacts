## AmpC docking and pose assessment

I generated **three DiffDock poses for each of the 20 compounds** and assessed all 60. The supplied `receptor.pdb` contains three bound STC ligands and waters, which confounded an initial docking and clash assessment. The results below are from **redocking against a cleaned, STC-free version** of that receptor, followed by PoseBusters checks against the cleaned protein and PLIP contact analysis.

DiffDock’s numbers are **unitless position-confidence scores**, shown in pose-rank order **1/2/3**; higher is better. They are *not* docking energies, binding free energies, affinities, or probabilities. No kcal/mol or affinity estimate was produced.

In the table, **PB failures** are counts of failed PoseBusters checks for ranks 1/2/3, out of 22 checks per pose. `V` denotes a protein-volume-overlap failure and `I` an internal steric-clash failure. An unmarked failure is the protein minimum-distance check. Contacts refer to **rank 1**; they are predicted noncovalent contacts, not proof of binding.

| Compound ID | DiffDock confidence 1/2/3 | PB failures 1/2/3 | Key rank-1 contacts and assessment |
|---|---:|---:|---|
| Z6615179000 | −0.99/−1.53/−3.93 | 1/1/2V | Ser64, Lys67, Asn152, Gln120, Ala318; rank 3 moves off-site. |
| Z2940604667 | −0.46/−0.49/−1.61 | 1/1/2V | Ser64, Lys67, Asn152, Ala318; rank 3 off-site. |
| Z6615022370 | −0.77/−0.93/−2.31 | 1/1/2V | Ser64, Lys67, Asn152, Gln120, Ala318; rank 3 off-site. |
| **Z6615022372** | **0.15/0.05/−0.33** | **1/1/2V** | Ser64, Lys67, Asn152, Gln120, Ala318, Tyr221; all three ranks retain active-site contacts, though rank 3 overlaps protein. |
| **Z6615022373** | **0.51/0.02/−2.47** | **0/1/1** | Ser64, Lys67, Asn152, Ala318; rank 1 passes all checks and all three ranks remain at the active site. |
| Z6615022375 | −0.14/−1.01/−1.16 | 1/1/1 | Ser64, Lys67, Asn152, Gln120, Ala318; active-site contacts across ranks. |
| Z6615019960 | −0.81/−0.96/−1.16 | 1/1/2V | Ser64, Lys67, Asn152, Gln120, Tyr150, Tyr221, Ala318; ranks 2–3 off-site. |
| Z6615022384 | 0.09/−0.41/−2.50 | 1/1/1 | Ser64, Lys67, Asn152, Gln120, Ala318, Tyr221; ranks 2–3 off-site. |
| Z6615022388 | 0.20/−0.18/−2.78 | 1/1/3VI | Ser64, Lys67, Asn152, Ala318; rank 3 also has an internal clash and is off-site. |
| Z6615022393 | 0.29/−2.33/−3.65 | 1/2V/2V | Ser64, Lys67, Asn152, Gln120, Ala318; rank 2 overlaps protein, rank 3 off-site. |
| **Z6615022396** | **−0.47/−1.81/−2.94** | **0/2V/2V** | Ser64, Lys67, Asn152, Tyr150, Tyr221, Ala318; rank 1 passes all checks and has extensive active-site contacts. |
| Z6615022408 | −0.28/−0.59/−1.16 | 2I/1/1 | Ser64, Lys67, Asn152, Ala318, Tyr221; rank 1 has an internal clash despite active-site contacts. |
| **Z6615022433** | **−0.07/−0.60/−0.61** | **0/1/2V** | Ser64, Lys67, Asn152, Gln120, Ala318; rank 1 passes all checks; all three ranks contact the active site. |
| Z6615022422 | −0.64/−0.82/−1.91 | 1/2I/0 | Ser64, Lys67, Asn152, Tyr150, Ala318; rank 2 has an internal clash; passing rank 3 is off-site. |
| Z6615022436 | −0.52/−1.84/−1.92 | 1/1/1 | Ser64, Lys67, Asn152, Ala318; rank 3 off-site. |
| Z6615022442 | −0.17/−1.27/−2.94 | 1/1/2V | Ser64, Lys67, Asn152, Tyr150, Tyr221, Ala318; rank 3 off-site. |
| Z2940321940 | 0.07/−1.17/−2.44 | 0/1/2V | Ser64, Lys67, Asn152, Gln120, Ala318; rank 1 passes, but ranks 2–3 are off-site. |
| **Z6615022459** | **−0.25/−0.99/−1.05** | **0/1/1** | Ser64, Lys67, Asn152, Tyr150, Ala318; rank 1 passes and all three ranks retain active-site contacts. |
| Z6615022462 | −0.46/−1.99/−2.98 | 1/3VI/2V | Ser64, Lys67, Gln120, Tyr150, Ala318; ranks 2–3 off-site with overlap failures. |
| Z6615022471 | 0.08/−3.03/−4.73 | 2I/3VI/2V | Ser64, Lys67, Asn152, Gln120, Ala318; rank 1 has an internal clash and ranks 2–3 are off-site. |

**Batch pattern and limitations.** Every rank-1 pose contacts the Ser64/Lys67/Ala318 active-site region; 19 of 20 also contact Asn152. Gln120, Tyr150 and Tyr221 recur less often. This common pattern is encouraging but is not independent evidence for 20 binders: DiffDock preferentially placed rank-1 poses in that pocket. Active-site contacts persist in **15/20 rank-2** and **6/20 rank-3** poses. Across all 60 cleaned-receptor poses, PoseBusters flags **54 minimum-distance failures, 17 protein-volume overlaps and 6 internal clashes**; only six poses pass every check. All docking and interaction analyses completed, but these **failed pose checks must not be treated as validated geometries**.

**Up to five for follow-up:** **Z6615022373, Z6615022433, Z6615022459, Z6615022396 and Z6615022372.** The first four have a rank-1 pose passing all PoseBusters checks and contacting the active site. Z6615022372 has comparatively favorable confidence and active-site contacts across all three ranks, but its rank-1 minimum-distance failure requires inspection. These are **pose-evidence priorities, not predicted potency rankings**; experimental binding and a more carefully prepared/relaxed receptor–ligand model would be needed to establish affinity or mechanism.