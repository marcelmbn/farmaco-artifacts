## AmpC binding pockets in PDB 1L2S

Two independent detectors, **P2Rank and Pocketeer**, identify matching clefts at the active sites of chains A and B. Coordinates are pocket centers in Å; the tools’ scores are not directly comparable.

| Location | P2Rank rank, score (probability) | Pocketeer rank, score; volume | Representative pocket residues |
|---|---|---|---|
| **Chain B active-site cleft** (≈75, 6, 21) | **#1, 26.96 (0.918)** | #2, 9.965; **2,413 Å³** | B:Ser64, Tyr150, Asn152, Lys315, Thr316, Ala318; Pocketeer places Asn152 in an adjoining pocket |
| **Chain A active-site cleft** (≈28, 7, 22) | **#2, 20.15 (0.850)** | #3, 9.051; **2,175 Å³** | A:Ser64, Tyr150, Asn152, Lys315, Thr316, Ala318 |
| **A–B interface** (≈51, 0, 23) | #3, 12.19 (0.642) | **#1, 14.643; 3,711 Å³** | A/B:78–85, 250, 253–259, 303–309 |

Pocketeer also detects **adjoining active-site pockets containing Lys67**: B pocket #5 (score 6.373; 1,626 Å³) and A pocket #8 (score 5.247; 1,273 Å³). Thus no single reported pocket contains every characteristic active-site residue, but the paired cleft-and-adjoining-pocket detections cover **Ser64, Lys67, Tyr150, Asn152, Lys315, Thr316 and Ala318**.

**Best match:** P2Rank **#1**, the chain B active-site cleft, is the highest-ranked prediction that matches AmpC’s known catalytic region; P2Rank #2 is its chain A counterpart. The [1L2S crystal structure](https://www.rcsb.org/structure/1L2S) contains an STC inhibitor at each active site and another at the A–B interface. Pocketeer ranks the larger *interface* pocket first, so its top score alone should not be taken to identify the catalytic site.

**Unsuccessful assessments:** None—both pocket detectors completed. The biological function of the other, lower-ranked pockets was not established by these assessments.