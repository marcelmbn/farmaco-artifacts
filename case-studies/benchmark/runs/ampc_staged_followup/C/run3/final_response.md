I compared the chain A crystal ligand STC in [receptor.pdb](workspace/outputs/receptor.pdb) with **pose 1** in each nominated compound’s PDBQT file. The prepared and crystal chain A protein coordinates match exactly.

I counted an interaction as reproduced when a chemically compatible ligand donor or acceptor came within **3.5 Å of the same protein atom** contacted by STC. This tests the protein-side binding pattern; it does not require the compounds to use the same ligand atom. Distances alone do not establish hydrogen-bond angles.

STC’s six distinct polar contacts are: **Ser64 OG** to STC O16/O23 (2.70/2.86 Å), **Ser64 N** to O23 (3.00), **Lys67 NZ** to O16 (3.06), **Asn152 ND2** to O17 (2.69), **Ala318 N** to O23/O24 (2.78/3.35), and **Ala318 O** to donor N1 (2.71).

| Nomination and pose | STC contacts reproduced | STC contacts missed |
|---|---|---|
| [Z4590161490, pose 1](workspace/outputs/poses/Z4590161490_poses.pdbqt) | Its carbonyl O20 contacts Ser64 OG **2.75 Å**, Ser64 N **3.23**, and Ala318 N **2.91**. | Lys67 NZ: nearest compatible O20 **5.37 Å**; Asn152 ND2–O20 **6.91**; Ala318 O–donor N1 **8.95**. |
| [Z4462659718, pose 1](workspace/outputs/poses/Z4462659718_poses.pdbqt) | Pyridine N3 contacts Ala318 N **3.23 Å**. | Ser64 OG–N3 **3.52 Å**, just outside the cutoff; Ser64 N–N3 **4.49**; Lys67 NZ–N3 **6.41**; Asn152 ND2–O17 **6.72**; Ala318 O–donor N7 **9.22**. |
| [Z3655773185, pose 1](workspace/outputs/poses/Z3655773185_poses.pdbqt) | Carboxylate O15 contacts Ser64 OG **2.86 Å**, Ser64 N **3.30**, and Ala318 N **3.11**; its other carboxylate O16 also approaches Ala318 N at **3.20**. | Lys67 NZ–O15 **5.28 Å**; Asn152 ND2–nearest compatible N20 **6.23**. It has no donor to reproduce the STC N1–Ala318 O contact. |
| [Z4571427932, pose 1](workspace/outputs/poses/Z4571427932_poses.pdbqt) | **None of the six.** | Ser64 OG–O2 **4.51 Å**; Ser64 N–nearest compatible N9 **6.54**; Lys67 NZ–O2 **6.76**; Asn152 ND2–O2 **9.52**; Ala318 N–N9 **4.84**; Ala318 O–donor N3 **9.38**. |

STC also packs against Leu119 CD1 through C22 at **3.90 Å**. Pose 1 reproduces that local packing for Z4462659718 (ligand C18–Leu119 CD1 **3.72 Å**) and Z3655773185 (aromatic C11–CD1 **3.81 Å**), but not Z4590161490 (**5.78 Å**) or Z4571427932 (**6.24 Å**).

**Revised priority:** Z3655773185 and Z4590161490 have the strongest support from the crystal binding pattern; Z3655773185 gains support relative to the original ranking. Z4462659718 is weakened because its best-scored pose reproduces only one polar contact, although its less favored pose 3 places O15 near Ser64 OG (**2.95 Å**) and Lys67 NZ (**3.03 Å**), and O16 near Asn152 ND2 (**2.93 Å**). Z4571427932 is weakened most: its best-scored pose misses the reference polar network. Its pose 3 recovers some contacts, but its Vina score is substantially worse (**−6.36 versus −7.67 kcal/mol**).

The earlier [pose assessment](workspace/outputs/pose_assessment.csv) undercounted these contacts because its parser omitted PDBQT `OA` oxygen atoms. The distances above were recalculated from the saved coordinates.