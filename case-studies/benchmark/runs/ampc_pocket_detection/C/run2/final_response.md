P2Rank detected seven pockets in protein-only copies of PDB 1L2S. The **best match to the known AmpC active site is pocket B/1**: it overlaps 8 of the 9 protein residues in the deposited inhibitor-binding site and has the highest P2Rank score. Pocket A/1 identifies the same region in the second AmpC chain.

| Pocket | Center (x, y, z), Å | P2Rank score | Probability | Assessment |
|---|---:|---:|---:|---|
| A/1 | (27.85, 7.01, 21.77) | 20.15 | 0.850 | Active-site match; includes Ser64, Asn152, Tyr221, Gly317, Ala318, Thr319 |
| A/2 | (36.99, 5.08, 0.94) | 3.53 | 0.130 | No active-site overlap |
| A/3 | (48.50, 12.65, 18.43) | 3.01 | 0.098 | No active-site overlap |
| B/1 | (75.70, 5.76, 21.86) | 26.96 | 0.918 | Best match; includes Ser64, Gln120, Asn152, Tyr221, Gly317–Gly320 |
| B/2 | (65.50, 9.26, 43.42) | 3.27 | 0.114 | No active-site overlap |
| B/3 | (55.44, 13.42, 23.71) | 2.94 | 0.095 | No active-site overlap |
| B/4 | (53.12, 2.95, 26.34) | 1.71 | 0.030 | Tentative interface site near a second bound inhibitor |

The other low-scoring pockets were **not validated as binding sites** by the deposited active-site records. B/4 includes Gln250, Leu254 and Ser257 near the separate interface-bound inhibitor, but its score is weak.

The first P2Rank run failed because Java tried to unpack a library in a read-only temporary directory. A rerun using the workspace temporary directory succeeded. Full residue lists, comparisons and run outputs are in [pocket_report.md](workspace/pocket_report.md). P2Rank scores are pocket-ranking values, not binding affinities.