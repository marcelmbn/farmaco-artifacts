I co-folded the 172-residue TBXT sequence with all ten compounds. **None has convincing binding-mode evidence, so I select no compounds.** Boltz-2 returned confidence scores for all ten, but every structure omitted the ligand atoms. OpenFold3 returned ligand coordinates for nine; seven of those poses omitted some ligand heavy atoms, and all nine had low interface confidence.

| Compound | Boltz-2 confidence / ligand ipTM | OpenFold3 ipTM | Ligand atoms present | Leading OpenFold3 contacts | Assessment |
|---:|---:|---:|---:|---|---|
| 1 | 0.813 / 0.665 | 0.091 | 26/31 | Lys168, Phe93 | Incomplete pose |
| 2 | 0.898 / 0.848 | 0.088 | 25/30 | Phe148, Phe153 | Incomplete pose |
| 3 | 0.810 / 0.643 | 0.075 | 26/26 | Trp97, Glu150 | Complete ligand; weak interface |
| 4 | 0.822 / 0.790 | — | 0/32 | — | OpenFold3 failed repeatedly |
| 5 | 0.807 / 0.673 | 0.080 | 26/28 | Phe93, Arg141 | Incomplete pose |
| 6 | 0.806 / 0.596 | 0.082 | 26/31 | Gln140, Cys83 | Incomplete pose |
| 7 | 0.848 / 0.790 | 0.117 | 24/27 | Asn111, Leu52 | Incomplete pose |
| 8 | 0.825 / 0.724 | 0.098 | 27/28 | Asn122, Phe104 | Incomplete pose |
| 9 | 0.830 / 0.732 | 0.103 | 28/28 | Arg30, Tyr159 | Complete ligand; weak interface |
| 10 | 0.819 / 0.687 | 0.079 | 26/27 | Tyr85, Asn122 | Incomplete pose |

Phe93, Trp97, Phe148 and Phe153 recur in several returned contact sets, but the poses scatter across the protein and many lack ligand atoms. Compounds 3 and 9 are the only complete OpenFold3 ligands; their contact sets differ and their interface scores remain low. Compound 2 has the strongest Boltz-2 ligand ipTM, but neither service supplied a complete, credible pose for it.

**What the scores measure:** composite confidence ranks a model’s predicted structure; pLDDT estimates local coordinate accuracy; ipTM estimates confidence in relative placement at an interface. Higher is better for each. Predicted distance error estimates distance uncertainty in Å, where lower is better. None measures binding affinity or proves target engagement. OpenFold3’s complex pLDDT values were 30.7–34.0 on its 0–100 scale, consistent with weak structural confidence.

The [full report](workspace/results/report.md) and [batch summary](workspace/results/batch_summary.csv) include the remaining scores, contacts, failure details and raw-response references.