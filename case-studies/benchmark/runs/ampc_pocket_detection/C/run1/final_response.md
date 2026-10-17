P2Rank detected **seven pockets** in the ligand-free 1L2S AmpC dimer. The best match to the known active site is **pocket 1 on chain B**. Pocket 2 is the equivalent catalytic cleft on chain A. Coordinates are pocket centers in the deposited PDB frame, in Å.

| Pocket | Center (x, y, z) | P2Rank score | Probability | Key residues and assessment |
|---|---|---:|---:|---|
| 1 | 75.70, 5.76, 21.86 | 26.96 | 0.918 | B Ser64, Asn152, Tyr221, Gly317–Gly320; **best active-site match** |
| 2 | 27.85, 7.01, 21.77 | 20.15 | 0.850 | A Ser64, Asn152, Tyr221, Gly317–Thr319; equivalent active site |
| 3 | 51.63, 0.95, 23.03 | 12.19 | 0.642 | A/B interface near Gln250, Leu254, Ser257 and Pro306; noncatalytic inhibitor contact |
| 4 | 48.20, 13.55, 19.15 | 5.13 | 0.236 | Interface-facing region near A 103–108 and 300–304 |
| 5 | 55.83, 14.25, 23.62 | 3.94 | 0.156 | Interface-facing region near B 103–108 and 300–303 |
| 6 | 36.99, 5.08, 0.94 | 3.53 | 0.130 | A surface region near residues 127–164 and 216–219 |
| 7 | 65.50, 9.26, 43.42 | 3.27 | 0.114 | B surface region near residues 128–164 and 216–219 |

The deposited active-site records and bound inhibitor support pockets 1 and 2. Pocket 1 recovers **10 of 12** protein residues within 4 Å of its bound inhibitor; pocket 2 recovers **7 of 11**. Pocket 3 matches a third inhibitor copy at the chain interface, but that crystal contact alone does not establish a physiological binding site.

**Unsuccessful assessments:** Pockets 4–7 have no assigned pocket residue within 4 Å of any deposited inhibitor, so the structure does not validate them. An initial P2Rank run failed when Java tried to write to a read-only temporary directory; rerunning with a workspace temporary directory succeeded.

The [full report](workspace/pocket_report.md) lists every assigned residue, and the [prediction CSV](workspace/p2rank_AB/1L2S_protein_AB.pdb_predictions.csv) contains the raw P2Rank results. Scores are pocket predictions, not binding affinities.