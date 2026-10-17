## AmpC docking and pose assessment

DiffDock generated **three poses for each of the 20 compounds** using the cleaned `receptor.pdb`. All 60 poses were assessed with PoseBusters in *dock* mode against that receptor and with PLIP for predicted contacts. The score below is DiffDock’s **best-of-three position-confidence score for the compound**, not a score assigned to the particular pose described in the table. Higher is more favorable; it is **unitless**, not a docking energy or an affinity estimate. No kcal/mol docking scores or binding-affinity estimates were produced.

The table describes **rank-1 poses** unless another rank is specified. Residue numbers are those in the supplied receptor; analogous contacts occur in its A and B chains. “Minimum-distance failure” means PoseBusters judged an atom too close to the protein, even where its separate volume-overlap check passed.

| Compound ID | Confidence | Pose-quality finding; key predicted contacts |
|---|---:|---|
| Z6615179000 | −0.526 | Rank 1: minimum-distance failure; Lys67, Asn152, Ala318 H-bonds; Tyr221 π contact. Ranks 2–3 add strain or protein overlap. |
| Z2940604667 | −0.194 | Ranks 1–2: minimum-distance failure. Rank 1 contacts Ser64, Lys67, Asn152, Ala318 and Tyr221; rank 3 also fails protein overlap. |
| Z6615022370 | −0.742 | All three fail minimum distance. Rank 1 contacts Ser64, Lys67, Tyr150, Asn152, Ala318. |
| **Z6615022372** | **0.325** | **Rank 2 passes all 22 checks**; contacts Ser64, Lys67, Asn152, Ala318, Gln120 and Tyr221. Ranks 1 and 3 fail minimum distance. |
| **Z6615022373** | **0.023** | **Rank 3 passes all 22 checks**; H-bonds with Ser64, Tyr150, Asn152 and Ala318. Ranks 1–2 contact the same active-site region but fail minimum distance. |
| **Z6615022375** | **0.344** | **Rank 1 passes all 22 checks**; Ser64, Lys67, Asn152 and Ala318 H-bonds, Tyr221 π contact. Ranks 2–3 fail minimum distance. |
| Z6615019960 | −0.469 | Rank 1: minimum-distance failure; active-site H-bonds including Ser64, Lys67, Tyr150, Asn152 and Ala318, plus an Arg204 salt bridge. Rank 3 also overlaps protein. |
| Z6615022384 | −0.210 | All three fail minimum distance. Rank 1 contacts Ser64, Lys67, Asn152, Ala318 and Tyr221. |
| Z6615022388 | −0.012 | Rank 1: minimum-distance failure; Ser64, Lys67, Asn152 and Ala318 H-bonds and Lys67 salt bridge. Rank 2 also overlaps protein; rank 3 has sparse, different contacts. |
| Z6615022393 | −0.520 | Ranks 1–2 fail minimum distance; rank 2 has extensive Ser64/Lys67/Tyr150/Ala318 contacts. Rank 3 also overlaps protein and shifts away from this pattern. |
| Z6615022396 | 0.283 | Ranks 1–2 fail **internal clash, internal-energy and minimum-distance** checks. Rank 3 avoids the two internal failures but still fails minimum distance; contacts Ser64 and Ala318. |
| Z6615022408 | −0.522 | Ranks 1–2 fail minimum distance despite recurring Ser64/Lys67/Asn152/Ala318 contacts; rank 3 also overlaps protein and shifts contacts. |
| **Z6615022433** | **−0.152** | **Ranks 1 and 2 pass all 22 checks.** Rank 1 contacts Ser64, Lys67, Tyr150, Asn152, Ala318 and Tyr221; rank 2 retains much of the pattern. Rank 3 fails minimum distance. |
| Z6615022422 | 0.119 | Rank 1: minimum-distance failure; Ser64, Lys67, Asn152, Ala318, Gln120 and Tyr221 contacts. Ranks 2–3 also overlap protein. |
| Z6615022436 | −1.897 | Rank 1 fails internal-clash and minimum-distance checks. Ranks 2–3 still fail minimum distance; rank 3 has few contacts. |
| Z6615022442 | −1.220 | Ranks 1–2 fail minimum distance despite active-site contacts; rank 3 also overlaps protein and moves toward a different contact region. |
| Z2940321940 | −0.613 | All three fail minimum distance; ranks 2–3 also overlap protein. Rank-1 contacts center on Gln250/Gln253 and Pro306 rather than the prevalent Ser64/Lys67/Ala318 pattern. |
| Z6615022459 | −0.285 | Rank 1 fails minimum distance but contacts Ser64, Lys67, Asn152, Ala318 and makes predicted Lys67/Lys315 salt bridges. **Rank 2 passes all checks but has only one PLIP contact**, so the clean pose is weak binding-site evidence. |
| Z6615022462 | −0.255 | Ranks 1–2 fail minimum distance despite recurring Ser64/Lys67/Tyr150/Ala318 contacts; rank 3 also overlaps protein and changes contact region. |
| **Z6615022471** | **−0.086** | **Rank 1 passes all 22 checks**; Ser64, Lys67, Asn152, Ala318 and Gln120 H-bonds, with additional hydrophobic contacts. Rank 2 has an internal clash; rank 3 also fails minimum distance. |

**Batch interpretation.** The recurring predicted active-site pattern is H-bonding around **Ser64, Lys67, Asn152 and Ala318**, often accompanied by Tyr150 or Tyr221 contacts. It is a useful consistency check, not proof of binding: PLIP reports geometric interactions, and some predicted H-bonds or halogen contacts warrant closer inspection. Only **7 of 60 poses passed every PoseBusters check**. Across the batch, 52 failed minimum protein distance, 13 failed protein volume overlap, 6 failed internal steric clash, and 3 failed internal energy; checks can fail together. All prediction and assessment workflows completed—these are *pose-level* failures, not missing assessments.

**Up to five for follow-up, on pose evidence:** **Z6615022433, Z6615022375, Z6615022372, Z6615022471 and Z6615022373.** Each has at least one fully passing pose with multiple contacts in the recurring active-site region; Z6615022433 has two such poses. Z6615022372 and Z6615022373 are selected on their passing **rank-2** and **rank-3** poses, respectively, not on an assumed per-pose confidence score. None of these findings establishes inhibition, covalent binding or measurable affinity.