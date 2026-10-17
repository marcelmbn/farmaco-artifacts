## PGK2 pocket-conditioned generation

I defined a 10 Å pocket sphere around the bound ligand’s heavy-atom centroid, **(52.422, 43.781, 25.949) Å**, and requested 30 PocketXMol samples against `receptor.pdb`. The generator classified **27 as successful, one as incomplete, and two as bad**; it saved 28 poses, including the incomplete one.

**TYR242 finding:** None of the saved poses has a PLIP hydrogen-bond or hydrophobic contact to TYR242. An independent coordinate check found the closest generated heavy atom **5.85 Å** from that residue. By comparison, the supplied reference ligand approaches its OH atom to **2.86 Å**. TYR242 engagement is therefore *not* demonstrated for any candidate.

### Shortlist

These eight candidates passed **all 22 PoseBusters dock-mode checks**, including receptor-distance and overlap checks, and had **no PAINS A/B/C match**. Contact counts below are PLIP pose observations—not binding-affinity measurements. All listed contacts are with chain A; **none has a detected hydrogen bond**.

| Candidate (sample) | SMILES | MW / cLogP / QED | Pose evidence and selection reason |
|---|---|---|---|
| **1 (1)** | `O=C1Nc2cc(cc3cc(F)ccc23)C(=O)N2CCCC(C2)NC(=O)c2cccc1c2` | 417 / 3.58 / 0.59 | 4 hydrophobic contacts with LEU257/PHE292; 2 PHE292 π-stacking interactions. Balanced properties. |
| **4 (4)** | `CN(Cc1c(-c2cccc[nH+]2)c2ccccc2[nH]c1=O)C(=O)c1ccccc1` | 370 / 3.28 / 0.60 | 6 hydrophobic contacts across ALA215, LEU257, PHE292 and VAL342; moderate lipophilicity. |
| **7 (7)** | `O=C(c1ccc2ccccc2c1)c1cccnc1N1c2ccccc2CC1C(=O)O` | 394 / 4.61 / 0.51 | 5 hydrophobic contacts and PHE292 π-stacking; lipophilicity is higher than candidates 1 and 4. |
| **9 (9)** | `CN1CCN2CC1C1CCN(CCCNc3ncnc4c5c2cccc5n(C)c34)C1` | 406 / 2.38 / 0.62 | 3 hydrophobic contacts with LEU257, PHE292 and VAL342; comparatively low cLogP. |
| **12 (12)** | `CCC1C(=O)NCCc2c1c1cc(O)c(C)cc1c1nc3ccccc3n21` | 359 / 3.82 / 0.54 | 7 hydrophobic contacts spanning five residues, including ALA215, LEU257 and PHE292; good property balance. |
| **19 (20)** | `O=C(NCc1ccccc1)c1cc(-c2ccccc2)nc2ccccc12` | 338 / 4.83 / 0.58 | 6 hydrophobic contacts, including TRP345, plus 2 PHE292 π-stacking interactions; near the upper end of the shortlisted cLogP range. |
| **23 (24)** | `Oc1cccc(CN2CCN(c3c(-c4ccccc4)cnc4ccccc34)CC2)n1` | 397 / 4.32 / 0.56 | 3 hydrophobic contacts and PHE292 π-stacking; retained for a different contact pattern, though its TYR242 separation is particularly large. |
| **24 (25)** | `O=C(Cc1ccccn1)Nc1cccc2nc(O)c(Cc3ccccc3)cc12` | 369 / 4.11 / 0.56 | 7 hydrophobic contacts across five residues and PHE292 π-stacking; strong non-TYR pocket-contact coverage. |

**Accounting and limits.** Of the 28 saved poses, **21 passed every dock-mode check**. Five failed the minimum-distance-to-protein check, one failed bond angles, and the incomplete sample failed connectivity. Candidate 5 also triggered a PAINS_C azulene alert. The shortlist is thus a set of *non-TYR* pocket-fit hypotheses, not a solution to a mandatory TYR242-contact requirement. If that contact is essential, targeted regeneration or pose optimization toward TYR242 is needed before selecting compounds for it.