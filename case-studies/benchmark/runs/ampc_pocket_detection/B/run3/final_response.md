## AmpC pockets in PDB 1L2S

The clearest **AmpC active-site matches are two equivalent clefts**, one in each protein chain. Coordinates are pocket centres in Å in the deposited structure; scores from P2Rank and Pocketeer are method-specific and should not be compared directly.

| Location | P2Rank pocket: score, probability | Pocketeer pocket: score | Representative pocket residues |
|---|---|---|---|
| **Chain B active-site cleft**, (75.7, 5.8, 21.9) | **#1: 26.96, 0.918** | #8: 9.97 | Ser64, Arg148, Tyr150, Asn152, Met265, Glu272, Gly286, Ser287, Lys315, Thr316 |
| **Chain A active-site cleft**, (27.9, 7.0, 21.8) | **#2: 20.15, 0.850** | #16: 9.05 | Ser64, Arg148, Tyr150, Asn152, Met265, Glu272, Gly286, Ser287, Lys315, Thr316 |
| **A–B interface**, (51.6, 1.0, 23.0) | #3: 12.19, 0.642 | **#13: 14.64** | Both chains: Ile78, Leu85, Gln250, Gln253, Leu254, Ser257, Tyr259, Pro304–Pro306 |

The **best match is P2Rank pocket #1 in chain B**, with pocket #2 representing the corresponding chain A active site. Both include catalytic-region Ser64 and Tyr150 and neighboring active-site residues. Pocketeer also identifies smaller, ligand-proximal portions of these sites: **#1 in B** (score 6.37; includes Ser64, Lys67, Asn152 and Tyr221) and **#10 in A** (score 5.25; the same key residues). The deposited inhibitor STC occupies both active-site regions.

**Other detections and unsuccessful active-site assessments.** P2Rank reported four further, lower-probability pockets: #4 and #5 near the A–B interface (0.236 and 0.156), and #6 and #7 on other chain A and B surfaces (0.130 and 0.114). None matches the active-site residue pattern. Although the interface pocket is Pocketeer’s *highest-scoring* pocket and coincides with a third deposited STC molecule, it is **not the catalytic cleft**; selecting pockets by Pocketeer score alone would therefore give the wrong active-site assignment. Both detection tools completed successfully—there were no failed tool runs.