## AmpC pockets in PDB 1L2S

Pocket detection used the protein-only structure, with waters and bound ligands removed. Coordinates below are pocket centres in the deposited PDB frame (Å). **P2Rank scores and probabilities are not comparable with Pocketeer scores.**

| P2Rank pocket | Centre (x, y, z) | Score; probability | Representative lining residues | Assessment |
|---|---|---|---|---|
| **1, chain B** | (75.70, 5.76, 21.86) | **26.96; 0.918** | Ser64, Tyr150, Asn152, Lys315, Thr316, Ala318 | **Best active-site match** |
| **2, chain A** | (27.85, 7.01, 21.77) | **20.15; 0.850** | Ser64, Tyr150, Asn152, Lys315, Thr316, Ala318 | Equivalent active site in the second protein chain |
| 3, A–B interface | (51.63, 0.95, 23.03) | 12.19; 0.642 | Gln253, Leu254, Ser257, Tyr259, Pro304, Pro306 | Interface pocket, **not** the catalytic site |
| 4 / 5, interface | (48.20, 13.55, 19.15) / (55.83, 14.25, 23.62) | 5.13; 0.236 / 3.94; 0.156 | Leu107, His108, Trp260, residues 300–303 | Lower-confidence, noncatalytic pockets |
| 6 / 7, chains A / B | (36.99, 5.08, 0.94) / (65.50, 9.26, 43.42) | 3.53; 0.130 / 3.27; 0.114 | Trp93, Leu131, Leu157, Leu216 | Lower-confidence pockets away from the active sites |

**Independent Pocketeer assessment:** It detected 16 cavities. Its chain-B pocket **8**, centred at **(74.54, 5.92, 19.62)**, scored **9.97** and includes Ser64, Tyr150, Lys315, Thr316 and Ala318. Chain-A pocket **16**, at **(27.90, 7.11, 23.07)**, scored **9.05** and covers the equivalent region. Pocketeer also divided the ligand-facing portions of these sites into separate pockets: **B pocket 1** (score **6.37**; Ser64, Lys67, Asn152, Ala318) and **A pocket 10** (score **5.25**; the corresponding residues).

The active-site assignment is supported by the bound inhibitor in the original 1L2S structure: interaction analysis identifies contacts with **Ser64, Lys67, Asn152 and Ala318** in both chains. Thus **P2Rank pocket 1 is the strongest single prediction**, with pocket 2 its chain-A counterpart.

**Unsuccessful active-site matches:** Pocketeer’s *highest-scoring* cavity, pocket **13** (score **14.64**, centre **51.48, −0.17, 22.29**), corresponds instead to the A–B interface and P2Rank pocket 3. An additional crystallographic inhibitor molecule contacts that interface, so it is a detected ligand-binding region—but **not AmpC’s catalytic pocket**. The other lower-ranked pockets likewise do not reproduce the defining active-site residues. Direct text-file inspection of the PDB was blocked; the structure-specific pocket and interaction analyses completed successfully.