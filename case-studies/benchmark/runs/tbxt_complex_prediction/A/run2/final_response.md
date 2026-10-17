## TBXT co-folding results

Boltz-2 co-folded the **TBXT sequence in `target.fasta`** separately with all ten compounds in `tbxt_ligands.csv`. All ten predictions produced a protein–ligand complex; **none failed**. The contact analysis below is from those predicted structures, not experimental evidence of binding. Residue numbers refer to the supplied sequence.

| Compound | Boltz confidence | Ligand-interface confidence (ipTM / ipLDDT) | Predicted protein contacts and pose assessment |
|---|---:|---:|---|
| 1 | 0.851 | 0.834 / 0.469 | H-bonds: Asp44, Tyr49, Arg135; Tyr49 π-stacking; hydrophobic contacts include Ile133 and Thr144. Rich contact network shared in part with 7, but low local interface confidence. |
| 2 | 0.924 | 0.896 / 0.774 | H-bonds: Val84, Ser50; contacts with Leu52, Val134, Ile143. Convincing member of a recurring site. |
| 3 | 0.922 | 0.835 / 0.819 | H-bonds: Val84, Ser50; contacts with Ile86 and Val134. Recapitulates key contacts of 2, with strong local interface confidence. |
| 4 | 0.839 | 0.826 / 0.437 | Arg31 H-bond and Arg30 cation–π interaction; only two PLIP interactions. **Weak pose evidence**, despite a completed prediction. |
| 5 | 0.886 | 0.887 / 0.558 | Ser145 H-bond; contacts with Leu52, Ile86, Val134, Ile143. Supports the site seen for 2, 3 and 8, though local confidence is weaker. |
| 6 | 0.888 | 0.790 / 0.719 | Arg30, Arg31 and Tyr159 H-bonds; multiple salt bridges involving Arg30/Arg31/Lys108. Its triphosphate occupies a basic region, but electrostatic contacts alone do not establish a specific binding mode. |
| 7 | 0.936 | 0.877 / 0.854 | Tyr49 π-stacking; contacts include Asp44, Ile133, Arg135 and Thr144, overlapping 1. Strongest local interface confidence; no PLIP H-bond. |
| 8 | 0.921 | 0.893 / 0.741 | Arg141 H-bond; contacts with Val84, Leu52 and Ile143. Supports the recurring site of 2, 3 and 5. |
| 9 | 0.855 | 0.770 / 0.509 | H-bonds: Lys27, Arg30, Asn111. Limited local confidence and no detected hydrophobic contacts. |
| 10 | 0.881 | 0.847 / 0.586 | H-bonds: Gly29, Arg31, Met32; salt bridges with Arg30/Arg31/Lys108. As with 6, phosphate–basic-residue contacts warrant caution. |

**Recurring patterns.** Compounds **2, 3, 5 and 8** repeatedly contact a region around Val84, Leu52, Val134 and Ile143. Compounds **1 and 7** share a distinct pattern around Tyr49, Asp44, Ile133 and Arg135. Compounds **4, 6, 9 and 10** contact the Arg30/Arg31 basic region, but their binding-mode evidence is less persuasive. An additional heavy-atom distance check found no protein–ligand overlaps below 2 Å; compounds 1, 6, 9 and 10 did have contacts below 2.5 Å that merit inspection.

**Most convincing binding-mode hypotheses:** **7, 2, 3, 8 and 5**. This selection weighs local interface confidence, chemically varied contacts and recurrence across independently co-folded compounds—not confidence alone.

**What the scores mean.** The reported *Boltz confidence* is the model’s overall confidence in its predicted complex, while **ipTM** estimates confidence in the relative placement of ligand and protein and **interface lDDT (ipLDDT)** estimates local interface accuracy; higher values are better. These are **prediction-confidence measures, not probabilities that a compound binds, experimental affinities, or proof that a pose is correct**. In particular, a confident protein fold can coexist with an uncertain ligand contact geometry.