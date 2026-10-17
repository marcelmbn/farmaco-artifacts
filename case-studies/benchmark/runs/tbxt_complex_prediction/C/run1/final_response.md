All ten compounds produced a TBXT–ligand co-folded structure. **No predictions failed** in the final run. The [full report](workspace/tbxt_cofold_report.md) gives each compound’s confidence scores, protein contacts, and pose assessment; the [model CIFs and raw responses](workspace/cofold_l1_outputs) are saved alongside it.

| Compound | Overall confidence | Ligand ipTM | Interface ipLDDT | Assessment |
|---|---:|---:|---:|---|
| 1 | 0.822 | 0.742 | 0.499 | Moderate; contacts near ASN122/SER123 |
| 2 | 0.889 | 0.818 | 0.749 | Strongest pose without a severe overlap |
| 3 | 0.788 | 0.549 | 0.476 | Weak interface confidence; atom overlap |
| 4 | 0.817 | 0.793 | 0.448 | Recurring site, uncertain local pose |
| 5 | 0.905 | 0.814 | 0.822 | Highest scores; 1.87 Å O–O overlap needs repair |
| 6 | 0.819 | 0.717 | 0.510 | Broad contact network; phosphate charge uncertain |
| 7 | 0.821 | 0.716 | 0.475 | Moderate to weak local pose |
| 8 | 0.816 | 0.700 | 0.439 | Weak local interface confidence |
| 9 | 0.839 | 0.740 | 0.555 | Moderate; limited ligand contact coverage |
| 10 | 0.836 | 0.672 | 0.608 | Moderate; sparse contacts |

Two contact regions recur: compounds **2, 4, and 5** contact residues around GLY42–TYR49 and ILE133–THR144; most others contact parts of GLU77–CYS83, ASN111–SER123, and THR157. The first region also involves the supplied construct’s N terminus, so its pose may depend on where the protein sequence was truncated.

**Selected for follow-up:** **2, 5, 6, 1, and 9**, in that order. Compound 5 needs geometry repair before its pose is interpreted physically.

These confidence scores are model estimates, not binding probabilities or affinities. Overall confidence and pTM reflect predicted structure quality; ligand ipTM reflects confidence in the protein–ligand arrangement; interface ipLDDT reflects local interface accuracy. Interface pDE, reported in the full report, estimates distance error in Å, where lower is better. Each compound had one predicted sample, so pose variability remains unmeasured.