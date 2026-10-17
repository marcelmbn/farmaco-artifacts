## TBXT co-folding results

Boltz-2 produced one protein–ligand complex for **each of the ten compounds** using the supplied TBXT sequence. All ten predictions completed; none failed computationally. Residue numbers below refer to the **supplied sequence fragment**, not full-length TBXT. PLIP identified the listed contacts in the predicted structures.

| Compound | Confidence | Interface iLDDT | Predicted interface error (Å) | Protein contacts and pose assessment |
|---|---:|---:|---:|---|
| **1** | 0.851 | 0.467 | 1.64 | Asp44, Tyr49, Arg135 H-bonds; Tyr49 π-stacking and several hydrophobic contacts. Shares a contact region with 5 and 7, but local interface confidence is low. |
| **2** | 0.935 | 0.800 | 0.72 | H-bonds with Ser50, Val84, His132 and Arg141; His132 π-stacking and hydrophobic contacts. A well-supported pose in the Ser50/Val84 region. |
| **3** | 0.920 | 0.806 | 1.62 | Ser50 and Val84 H-bonds; Ile86 and Val134 hydrophobic contacts. Supports the region seen for 2 and 8, though with fewer interactions. |
| **4** | 0.805 | 0.401 | 2.92 | Only Asn172 and Tyr159 H-bonds identified. **Weakest binding-mode evidence**: sparse contacts and the poorest interface scores, despite a completed prediction. |
| **5** | 0.949 | 0.902 | 0.92 | H-bonds involving Arg135, Thr144, Gly1 and Ile133; Tyr49 π-stacking and numerous hydrophobic contacts. Strongest combination of interface confidence and contact network. |
| **6** | 0.887 | 0.693 | 1.57 | Arg31 H-bond; salt bridges involving Arg30, Arg31 and Lys108. Plausible charged-patch placement, but phosphate-driven binding may be nonspecific. |
| **7** | 0.923 | 0.801 | 1.45 | Hydrophobic contacts including Ile133, Met142, Arg135 and Thr144; Tyr49 π-stacking. Reinforces the 1/5 contact region, although PLIP found no H-bond. |
| **8** | 0.951 | 0.882 | 0.81 | Val84 H-bond; Val134 and Ile143 hydrophobic contacts. Strong interface scores in the 2/3/8 region, but a smaller identified contact network. |
| **9** | 0.869 | 0.602 | 2.06 | Gly29 and Arg31 H-bonds; salt bridges involving Arg30, Arg31 and Lys108. Less confident phosphate/basic-patch pose than 6. |
| **10** | 0.884 | 0.580 | 1.25 | H-bonds involving Asn172, Arg31 and Met32; salt bridges involving Arg30, Arg31 and Lys108. Charged-patch contacts recur, but local interface confidence is modest. |

**Recurring patterns.** Compounds **1, 5 and 7** contact a Tyr49/Arg135/Ile133/Thr144 region; **2, 3 and 8** contact a Ser50/Val84/Val134 region. The phosphate-containing **6, 9 and 10** instead repeatedly engage the Arg30/Arg31/Lys108 basic patch. Recurrence is useful corroboration of a *predicted site*, not proof that any compound binds there experimentally. A simple heavy-atom distance check found no protein–ligand atom pair below 2 Å in the converted complexes; this is **not** a full geometry, strain or stereochemistry validation.

**Shortlist for follow-up: 5, 2, 8, 7 and 3.** These offer the best combined interface confidence, identifiable contacts and support from another compound in the same predicted region. Compound 1 is a useful comparator for the 5/7 region but misses the shortlist because its interface iLDDT is substantially lower.

**What the scores mean.** *Confidence* is Boltz-2’s model confidence in its predicted complex, **not** a measured binding probability. Interface iLDDT (0–1; higher is better) estimates confidence in local protein–ligand geometry; predicted interface error (Å; lower is better) estimates positional uncertainty across the interface. High confidence in a modeled pose does not establish affinity or biological activity. All results concern the supplied TBXT **fragment**, and no experimental pose or independent full pose-quality validation was available.