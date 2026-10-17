## AmpC 1L2S binding pockets

The **best active-site matches** are two equivalent catalytic clefts, one in each protein chain. P2Rank ranks them first and second; Pocketeer detects the same regions but divides each cleft into adjacent pockets.

| Location | P2Rank pocket: rank, center (Å), score / probability | Pocketeer match: rank, score, volume | Active-site residues detected |
|---|---|---|---|
| **Chain B catalytic cleft** | `pocket1`: **1**, (75.70, 5.76, 21.86), **26.96 / 0.918** | `8`: **2**, 9.97, 2,413 Å³; adjacent `1`: **5**, 6.37, 1,626 Å³ | P2Rank: Ser64, Tyr150, Asn152, Lys315, Thr316, Ala318. Adjacent Pocketeer pocket `1` also includes Lys67. |
| **Chain A catalytic cleft** | `pocket2`: **2**, (27.85, 7.01, 21.77), **20.15 / 0.850** | `16`: **3**, 9.05, 2,175 Å³; adjacent `10`: **8**, 5.25, 1,273 Å³ | The same six residues occur in P2Rank `pocket2`; adjacent Pocketeer pocket `10` includes Lys67. |
| **A/B interface cavity** | `pocket3`: **3**, (51.63, 0.95, 23.03), **12.19 / 0.642** | `13`: **1**, 14.64, 3,711 Å³ | Residues from both chains around 78–85, 250–259 and 303–309; **none** of the specified catalytic residues. |

**Comparison with the known active site:** Both chain clefts match the Ser64/Lys67/Tyr150/Asn152/Lys315/Thr316/Ala318 region. P2Rank finds six of these seven residues in each main pocket; Pocketeer’s adjacent pocket accounts for Lys67. The highest-scoring Pocketeer cavity, at the chain interface, is therefore **not** the best catalytic-site match.

**Unsuccessful or unavailable assessments:** Neither detector failed, but P2Rank pockets `4`–`7` had no specified catalytic-residue overlap, and the interface cavity did not match the catalytic site. Direct inhibitor-contact distances were not assessed; P2Rank pocket volumes were unavailable. Scores from the two methods are not directly comparable.