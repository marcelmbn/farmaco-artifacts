## AmpC pockets in PDB 1L2S

I removed waters and ligands before running P2Rank and Pocketeer. Coordinates are pocket centers in the PDB frame, in Å; scores are **method-specific pocket scores**, not binding affinities.

| Location | P2Rank center; score (probability) | Representative lining residues | Pocketeer corroboration |
|---|---|---|---|
| **Chain B active-site cleft** | **(75.7, 5.8, 21.9); 26.96 (0.918)** | Ser64, Arg148, Tyr150, Met265, Glu272, Gly286, Ser287, Lys315, Thr316 | Pocket 8: center (74.5, 5.9, 19.6), score 9.97 |
| **Chain A active-site cleft** | **(27.9, 7.0, 21.8); 20.15 (0.850)** | Ser64, Arg148, Tyr150, Met265, Glu272, Gly286, Ser287, Lys315, Thr316 | Pocket 16: center (27.9, 7.1, 23.1), score 9.05 |
| **A–B interface** | (51.6, 1.0, 23.0); 12.19 (0.642) | Both chains: Ile78, Leu85, Gln253, Leu254, Ser257, Tyr259, Pro304, Pro306 | Pocket 13: center (51.5, −0.2, 22.3), score **14.64** |

**Best active-site match:** P2Rank pocket 1 in chain B, with pocket 2 representing the same cleft in chain A. Both contain the expected AmpC catalytic-region residues Ser64, Tyr150, Glu272 and Lys315, and lie near an observed STC inhibitor molecule in their respective chains. Pocketeer also detects smaller adjacent regions containing Ser64 and Lys67 (pockets 1 and 10). Although Pocketeer scores the A–B interface highest, that site does **not** match the catalytic cleft; a third STC molecule is present at the interface in the deposited structure.

**Unsuccessful active-site assessments:** P2Rank’s remaining pockets—4 and 5 near the interface (scores 5.13 and 3.94), and 6 and 7 on more distant chain surfaces (3.53 and 3.27)—lack the catalytic-residue pattern and are poorer active-site matches. Neither detection run failed; these are unsuccessful *active-site assignments*, not computational errors.