## PGK2 pocket-conditioned generation

I centered a 12 Å generation pocket at **(52.42, 43.78, 25.95) Å**, the heavy-atom centroid of `reference_ligand.sdf` in `receptor.pdb`. The bound reference provides a useful interaction benchmark: PLIP identifies a **TYR242 hydrogen bond at 2.86 Å**.

PocketXMol attempted **30 samples**: 25 were reported successful, one was incomplete and disconnected, and four were reported bad. I assessed the returned structures for RDKit validity and properties, PAINS/BRENK alerts, heavy-atom receptor distances, and protein contacts. The eight candidates below are priorities for follow-up, **not predicted potency rankings**. All eight are single-fragment, RDKit-valid structures with no PAINS/BRENK matches; none has a ligand–receptor heavy-atom pair below 2.5 Å in its generated pose.

| Sample | Candidate SMILES | MW; cLogP; QED | Pose evidence and selection reason |
|---|---|---|---|
| **23** | `Oc1cccc(CNC(c2ccccn2)c2ccc3ccccc3n2)c1` | 341; 4.2; 0.57 | **TYR242 hydrophobic contact, 3.78 Å**; PLIP also finds LEU257, PHE292, VAL342 and TRP345 contacts. Strongest combination of TYR contact, pocket coverage and properties. |
| **28** | `O=c1c2nc3ccccc3c-2c(Nc2ccccc2)[nH]n1-c1ccccc1` | 351; 4.0; 0.56 | **TYR242 hydrophobic contact, 3.71 Å**; eight PLIP hydrophobic contacts, including PHE292 and LEU257. Good fit without an alert. |
| **10** | `CC(=O)N(Cc1cccnc1)c1cc(-c2cnc3ccccn23)cc(C(C)C)n1` | 385; 4.5; 0.51 | PLIP finds PHE292 stacking and a *weak/geometrically marginal* LEU257 hydrogen bond (donor–acceptor 3.91 Å). No close TYR242 contact; retained for complementary pocket interactions. |
| **4** | `O=c1c2nc3ccccc3n2c2ccccc2n1Cc1ccccn1` | 326; 3.2; 0.50 | **TYR242 hydrophobic contact, 3.89 Å**; eight PLIP hydrophobic contacts overall. Moderate size and lipophilicity. |
| **11** | `C1=CC=C2C=CNC(C(c3ccccc3)c3cccc[nH+]3)=C2C=C1` | 311; 4.1; 0.91 | **TYR242 hydrophobic contact, 3.98 Å**, plus PHE292, LEU257 and VAL342 contacts. Attractive calculated QED, but its **+1 charge** warrants protonation/solubility review. |
| **24** | `O=C(Nc1nc(Nc2ccccn2)c2ccccc2n1)c1ccccc1F` | 359; 4.2; 0.57 | **TYR242 hydrophobic contact, 3.92 Å**; also contacts LEU257. Its polar groups offer an optimization handle, although PLIP found no hydrogen bond in this pose. |
| **8** | `O=c1nc2ncccnc-2n1CC(Cn1cccn1)c1ccccc1` | 332; 1.8; 0.56 | Lower lipophilicity and no alerts; the pose has a PHE292 stacking interaction. Fewer PLIP contacts and **no TYR242 contact** make it a property-led alternative. |
| **19** | `C1=Nc2c(CNc3ccc[nH+]c3NC3CCNCC3)cccc2Nc2ccccc21` | 400; 4.1; 0.41 | Five PLIP hydrophobic contacts and no close receptor clash. Lower-priority, chemically distinct option: **+1 charge**, lower QED and no TYR242 contact. |

**TYR242 finding:** PLIP supports hydrophobic—not hydrogen-bond—contacts for samples **23, 28, 4, 11 and 24**. No selected generated pose reproduces the reference ligand’s TYR242 hydrogen bond. These are unrefined generated poses; contact geometry and calculated properties should be checked experimentally or with further pose refinement before inferring binding.