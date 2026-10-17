I co-folded the TBXT sequence in `target.fasta` separately with all ten compounds using Boltz-2. **All ten predictions completed** and produced complex structures; there were no unsuccessful predictions. Contacts below come from analysis of the predicted complexes, not experimental structures.

| Compound | Overall confidence | Interface iPLDDT | Mean ligand-atom confidence* | Predicted TBXT contacts and pose assessment |
|---|---:|---:|---:|---|
| 1 | 0.856 | 0.466 | 21/100 | Asp44, Tyr49, Arg135, Ile133, Thr144; H-bonds and Tyr49 π-stacking. Numerous contacts, but **very uncertain ligand geometry**. |
| 2 | 0.947 | 0.855 | 79/100 | Ser50 and Val84 H-bonds; Leu52, Ile143, Val134 contacts. **Convincing, well-supported pose.** |
| 3 | 0.927 | 0.819 | 73/100 | Ser50 and Val84 H-bonds; Ile86 and Val134 contacts. **Convincing; corroborates compound 2’s site.** |
| 4 | 0.816 | 0.367 | 12/100 | Tyr159, Gln160, Thr165 H-bonds. **Very uncertain ligand placement** despite reported contacts. |
| 5 | 0.889 | 0.574 | 36/100 | Ser145 H-bonds; Leu52, Ile86, Val134 contacts. Shares part of the 2/3 region, but ligand confidence is low. |
| 6 | 0.888 | 0.705 | 58/100 | Arg30, Arg31, Lys108 phosphate salt bridges; Tyr159 H-bond. Plausible electrostatic association, but a distinct, highly charged surface mode; one close protein–ligand atom pair merits inspection. |
| 7 | 0.923 | 0.807 | 71/100 | Tyr49 π-stacking; Asp44, Ile133, Met142, Arg135, Thr144 contacts. **Well-supported recurring site**, though no H-bond was identified. |
| 8 | 0.949 | 0.859 | 80/100 | Val84 and Ile143 hydrophobic contacts identified by PLIP. High geometric confidence, but **limited chemically specific contacts** make the binding mode provisional. |
| 9 | 0.867 | 0.592 | 42/100 | Arg31 H-bond; Arg30, Arg31, Lys108 salt bridges. Sparse, predominantly phosphate-driven contact pattern. |
| 10 | 0.855 | 0.515 | 31/100 | Thr26, Gly29, Arg31 H-bonds; Arg30, Arg31, Lys108 salt bridges. Low ligand confidence and two close protein–ligand atom pairs. |

\*Mean of the ligand-atom confidence values stored in the converted model’s PDB B-factor field, rounded. A simple heavy-atom proximity screen found no protein–ligand distances below 2.0 Å in any pose; it is **not** a full geometry or strain validation.

**Recurring patterns.** Compounds **2 and 3** share the Ser50–Val84–Val134 region, with 5 and 8 contacting nearby residues. **1 and 7** share an Asp44–Tyr49–Arg135/Thr144 region, although 1’s ligand coordinates are poorly supported. The phosphate-containing **6, 9 and 10** instead cluster around Arg30–Arg31–Lys108; repeated attraction to this basic patch does not by itself establish a specific drug-binding pocket.

**Selection for follow-up:** **2, 3 and 7** have the strongest combined evidence of confident placement, protein contacts and a recurring site. **8** is a fourth, *provisional* choice because its confidence is high but its specific contacts are sparse. I would not select a fifth on these results alone.

**What the scores mean.** Boltz-2’s *overall confidence* summarizes confidence in its predicted complex, not measured binding or efficacy. Interface **iPLDDT** estimates confidence in the modeled protein–ligand interface; the ligand-atom values indicate local confidence in the ligand coordinates. Higher is better for these scores, but a confident prediction can still describe a non-binding pose. None of these models establishes affinity or validates the binding site experimentally. Residue numbers refer to the supplied sequence/model, not necessarily full-length TBXT numbering.