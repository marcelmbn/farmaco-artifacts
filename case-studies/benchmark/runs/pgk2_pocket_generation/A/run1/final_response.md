## PGK2 pocket-conditioned generation

I centered a 10 Å PocketXMol sampling sphere at **(52.422, 43.781, 25.949) Å**, the heavy-atom centroid of `reference_ligand.sdf`, and generated 30 samples against `receptor.pdb`. The reference ligand defined the pocket; it was not counted as a new molecule.

Of the 30 samples, **27 were reported successful, one incomplete, and two bad**. The 27 successful poses and the incomplete pose were persisted. All 28 persisted molecules passed RDKit descriptor calculation. In receptor-aware PoseBusters checks, all 28 passed the protein-distance and protein-overlap checks, while **26 passed every check**: one failed bond-angle geometry and the incomplete, disconnected sample failed connectivity. I excluded both from selection. PLIP assessed protein contacts for all 28 persisted poses.

### Selected poses

IDs below identify persisted ligands; the corresponding pose structure ID is ligand ID + 1. All six selected poses passed every PoseBusters check and had **no matches** in the screened structural-alert catalogs. Contact counts are PLIP observations, not binding-affinity estimates.

| ID | Candidate SMILES | MW; cLogP; QED | Pose evidence and selection reason |
|---|---|---|---|
| **9** | `O=C(CN1Cc2ccccc2C1=O)NC(c1ccccc1)c1ccccn1` | 357; 2.94; 0.76 | Five hydrophobic contacts plus PHE292 π-stacking; contacts also involve VAL342, LEU257 and TRP345. Best overall balance of contacts and properties. |
| **6** | `C1=CC=C2NC(Oc3ccccc3CNc3cc[nH+]cc3)=c3ccccc3=C2C=C1` | 393; 3.02; 0.70 | Nine hydrophobic contacts across PHE292, LEU314, VAL342, ALA215 and LEU257. Strong contact coverage, though its charged form merits confirmation. |
| **2** | `O=C(O)c1ncc2cc3ccccc3c(-c3cc(O)nc4ccccc34)nc1-2` | 367; 4.35; 0.48 | Five hydrophobic contacts with VAL342, LEU257 and PHE292; acceptable measured properties, but lower QED than IDs 9 and 6. |
| **11** | `c1ccc(Nc2cccc(C3NCCN3c3nnc4cc5c(cn34)OCO5)c2)nc1` | 401; 2.71; 0.54 | Four hydrophobic contacts involving ALA215, PHE292 and LEU257; moderate lipophilicity and no screened alerts. |
| **15** | `CCOc1ccccc1S(=O)(=O)c1ccc2c(Nc3ccccn3)cccc2c1` | 405; 5.21; 0.48 | Five contacts, including PHE292, LEU257 and VAL342. Retained as a lower-priority option: lipophilicity needs improvement. |
| **16** | `Oc1[nH+]c2cccc(Oc3c[nH+]c4ccccc4c3)c2cc1-c1nc2ccccc2[nH]1` | 406; 4.66; 0.45 | Seven contacts across seven reported residue types, including PHE292 and LEU257. Lower-priority because the doubly charged form and modest QED warrant scrutiny. |

**TYR242 finding:** PLIP identified **no hydrogen bond or hydrophobic contact to chain A TYR242 in any of the 28 persisted poses**. None of the selected molecules should be described as engaging TYR242. The observed contacts instead concentrate around residues including LEU257, PHE292 and VAL342. Achieving a TYR242 contact would require a further, explicitly directed design-and-pose iteration.

The other poses were not advanced because of weaker property/contact balance or alert findings. Notably, ID 19 had an **ASP375 hydrogen bond**, not a TYR242 bond, but its synthetic-accessibility score was relatively poor (5.33); ID 10 had ten PLIP interactions but triggered a dye-related alert. These are **generated pose hypotheses**, not experimentally validated binders.