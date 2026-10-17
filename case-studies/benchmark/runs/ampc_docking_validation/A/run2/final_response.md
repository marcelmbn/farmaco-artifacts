## AmpC docking and pose assessment

I docked all **20 compounds** with DiffDock against an inhibitor-free **chain B** model derived from `receptor.pdb`. The supplied structure contains two AmpC chains and bound STC ligands, so docking to it unchanged could have selected an occupied site or the chain interface. DiffDock generated **three poses per compound** (60 total). I assessed all 60 with PoseBusters in receptor-aware *dock* mode and analyzed their contacts with PLIP.

The score below is DiffDock’s **best-of-three position-confidence score** for each compound—not a score assigned separately to every pose. It is **unitless**; higher is more favorable for pose confidence, but it is **not** a docking energy, binding affinity, probability of binding, or a kcal/mol value. No docking-energy or affinity estimates were produced.

In the table, `0` means that pose passed all **22** PoseBusters checks; other numbers count failed checks. Contacts are from **rank 1** unless a different rank is specified. Residues refer to chain B.

| Compound ID | DiffDock confidence | Failed checks, poses 1/2/3 | Key contacts and assessment |
|---|---:|---:|---|
| Z6615179000 | −0.951 | 1/1/1 | Ser64, Lys67, Gln120, Asn152, Ala318; all poses have a too-close receptor contact. |
| Z2940604667 | 0.096 | 1/1/1 | Ser64, Lys67, Asn152, Ala318, Thr316, Asn346; all have a too-close receptor contact. |
| Z6615022370 | −1.682 | 1/2/2 | Rank 1 contacts Gln253/Pro306/Arg309 **outside the catalytic cleft**; ranks 2–3 have additional protein-volume overlap. |
| Z6615022372 | 0.162 | 1/**0/0** | Passing ranks 2–3 retain Ser64, Lys67, Gln120, Asn152 and Ala318 H-bonds, plus Tyr221/Leu293 hydrophobic contacts. |
| Z6615022373 | **0.504** | 1/1/**0** | Passing rank 3 has Ser64, Lys67, Gln120, Asn152 and Ala318 H-bonds and a Lys315 salt bridge. |
| Z6615022375 | 0.074 | 1/1/1 | Ser64, Lys67, Gln120, Asn152, Ala318; all have a too-close receptor contact. |
| Z6615019960 | −0.521 | 1/1/3 | Catalytic-site contacts, but rank 3 also has internal steric clash and protein-volume overlap. |
| Z6615022384 | −0.243 | 1/1/2 | Ser64, Lys67, Tyr150, Thr316, Ala318; rank 3 also overlaps protein volume. |
| Z6615022388 | −1.739 | 1/3/1 | Rank 1 contacts Phe170/Glu171/Leu131 **away from the catalytic site**; rank 2 also fails internal clash and energy checks. |
| Z6615022393 | −0.444 | 1/1/2 | Ser64, Lys67, Gln120, Asn152, Ala318; rank 3 also overlaps protein volume. |
| Z6615022396 | −0.862 | 2/1/2 | Ser64, Lys67, Lys315, Ala318; internal clash in ranks 1–2, protein-volume overlap in rank 3. |
| Z6615022408 | −0.233 | 1/**0**/3 | Passing rank 2 contacts Ser64, Lys67, Asn152 and Ala318, with Tyr221/Val211 contacts and a Lys315 cation–π interaction. |
| Z6615022433 | −0.178 | 1/1/2 | Ser64, Lys67, Gln120, Asn152, Ala318; rank 3 also overlaps protein volume. |
| Z6615022422 | 0.019 | **0**/1/1 | Passing rank 1: Ser64, Lys67, Gln120, Asn152 and Ala318 H-bonds; Tyr221/Val211/Thr319 hydrophobic contacts. |
| Z6615022436 | −0.079 | 1/1/2 | Ser64, Lys67, Gln120, Asn152, Ala318, Asn346; rank 3 also overlaps protein volume. |
| Z6615022442 | −0.335 | 1/2/**0** | Passing rank 3: Ser64, Gln120, Asn152 and Ala318 H-bonds; Leu119/Leu293 hydrophobic contacts. |
| Z2940321940 | −0.540 | 1/2/2 | Ser64, Lys67, Gln120, Asn152, Ala318; ranks 2–3 also overlap protein volume. |
| Z6615022459 | −0.188 | 1/1/1 | Ser64, Gln120, Asn152, Ala318; all have a too-close receptor contact. |
| Z6615022462 | −0.140 | **0**/1/1 | Passing rank 1: Ser64, Lys67, Asn152, Ala318 and Gly320 H-bonds; PLIP also reports Thr316/Asn346 halogen contacts. |
| Z6615022471 | −0.003 | **0**/1/2 | Passing rank 1: Ser64, Gln120, Asn152 and Ala318 H-bonds; Tyr150/Leu293 contacts and reported Asn346 halogen contact. |

**Batch pattern and limitations.** Rank-1 poses repeatedly place polar groups near **Ser64 and Ala318** (H-bonds reported for 18/20 compounds each), followed by Asn152 (15/20), Gln120 (14/20) and Lys67 (13/20). This supports a recurring catalytic-cleft binding *hypothesis*, not experimentally established interactions. PoseBusters found only **8 fully passing poses**, belonging to **7 compounds**. Across the 60 poses, the most frequent failed check was `minimum_distance_to_protein` (**51 poses**); 12 failed protein-volume overlap, 6 internal steric clash, and 1 internal energy. A PLIP contact does not override a clash or prove that its geometry will persist after receptor preparation.

**Up to five to advance on pose evidence:** **Z6615022373, Z6615022372, Z6615022422, Z6615022462, and Z6615022471.** Each has at least one fully passing catalytic-site pose with several complementary contacts; Z6615022373 also has the highest batch confidence. Z6615022408 and Z6615022442 have passing alternatives but lower best-of-batch confidence. These are priorities for refined, protonated-receptor modeling and experimental testing—not predicted potency rankings. The assessed receptor was a ligand-free single-chain derivative; a separate side-chain/protonation preparation was still pending and was **not** the model used for these results.