P2Rank detected **seven pockets** in the protein-only 1L2S crystal dimer. Coordinates are pocket centers in the deposited PDB frame, in Å. Scores rank predicted pockets; they are **not binding affinities**.

| Pocket | Center (x, y, z) | Score | Probability | Location and representative residues |
|---|---|---:|---:|---|
| 1 | 75.70, 5.76, 21.86 | 26.96 | 0.918 | Chain B catalytic cleft: Ser64, Asn152, Tyr221, Gly317–Gly320 |
| 2 | 27.85, 7.01, 21.77 | 20.15 | 0.850 | Chain A catalytic cleft: Ser64, Asn152, Tyr221, Gly317–Thr319 |
| 3 | 51.63, 0.95, 23.03 | 12.19 | 0.642 | A/B interface: residues 250, 253, 254, 257 and 306 from both chains |
| 4 | 48.20, 13.55, 19.15 | 5.13 | 0.236 | Peripheral interchain cleft near A105–108 and A300–304 |
| 5 | 55.83, 14.25, 23.62 | 3.94 | 0.156 | Peripheral interchain cleft near B105–108 and B300–303 |
| 6 | 36.99, 5.08, 0.94 | 3.53 | 0.130 | Chain A surface near residues 127–164 and 216–219 |
| 7 | 65.50, 9.26, 43.42 | 3.27 | 0.114 | Chain B surface near residues 128–164 and 216–219 |

**Best active-site match:** pocket 1. It overlaps 8 of the 9 protein residues in the PDB’s chain B inhibitor-binding site annotation, including catalytic-region Ser64. Pocket 2 is the equivalent chain A active site and overlaps 6 of its 8 annotated residues. Pocket 3 matches a separate crystallographic inhibitor site at the chain interface; its relevance in solution is uncertain.

**Unsuccessful assessments:** the initial P2Rank runs failed because Java tried to unpack a dependency into a read-only location. Redirecting Java’s temporary directory into the workspace resolved the failure. Pockets 4–7 did not match the annotated active sites or resolved inhibitor positions.

The [full report](workspace/pocket_report.md) includes every predicted pocket residue and ligand-proximity measurements.