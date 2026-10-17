## PGK2 pocket-conditioned generation

I centered a 12 Å generation pocket on the heavy-atom centroid of `reference_ligand.sdf` and used `receptor.pdb` to generate **30 samples**. Two samples (5 and 15) were reported unsuccessful and produced no SDF. The remaining **28 were distinct, RDKit-sanitizable molecules**. None had a protein–ligand heavy-atom pair closer than 2.5 Å in the supplied pose.

The ten selections below balance pocket contacts with molecular properties. All ten had no PAINS or Brenk alert and passed **12/12 molecule-only PoseBusters checks**. Although receptor-conditioned validation was requested, that tool reported *mol* mode; the receptor-clash assessment is therefore the separate distance check, not a PoseBusters dock-mode pass. Pose IDs are zero-based SDF filenames.

| Pose | Candidate SMILES | MW; logP; QED | Pose evidence and selection reason |
|---|---|---|---|
| `1.sdf` | `O=c1[nH]c(-c2ccccc2-c2cc3ccccc3[nH]2)nc2ccc(O)cc12` | 353; 4.4; 0.44 | TYR242 aromatic-side-chain C contact at **4.2 Å**; 8 nearby protein residues. Polar functionality offsets some lipophilicity. |
| `2.sdf` | `Oc1ccccc1-c1nc2c3c(cccc3c1-c1ccccc1)OCC2` | 339; 5.2; 0.55 | TYR242 C contact **4.2 Å**; 12 nearby residues; ligand O–GLY239 N **3.0 Å** is a possible H bond. Lipophilicity needs improvement. |
| `4.sdf` | `c1ccc(-c2nc3ccccc3nc2Nc2cccc3c2CCNCC3)cc1` | 366; 4.7; 0.55 | TYR242 C contact **4.0 Å**; 8 nearby residues. Alert-free, with moderate predicted properties. |
| `11.sdf` | `CN1CCc2cc(-n3c(NCc4ccccc4)nc4ccccc43)ncc21` | 355; 4.0; 0.60 | TYR242 C contact **3.9 Å**; 8 nearby residues. One of the better property balances. |
| `14.sdf` | `O=C1Nc2ccccc2Nc2c(ccc3c2CCC3)C1c1ccccc1` | 340; 5.0; 0.65 | TYR242 C contact **4.1 Å**; 7 nearby residues. Good QED, but borderline lipophilicity. |
| `17.sdf` | `O=C1N=c2ccccc2=C1C=C(Cc1ccccc1)c1ccccc1` | 323; 3.3; 0.72 | TYR242 C contact **3.8 Å**; 9 nearby residues. Strongest QED and lower logP in this set. |
| `20.sdf` | `Cc1ccc(-c2ccnc3ccc(-c4ccc(O)cc4)cc23)c2ncnn12` | 352; 4.6; 0.50 | TYR242 C contact **3.7 Å**; 11 nearby residues. Particularly good pocket coverage. |
| `21.sdf` | `CS(=O)(=O)N1CCOc2cccc(c2)-c2cccc(O)c2OCc2ccccc21` | 411; 3.8; 0.66 | TYR242 C contact **3.9 Å**; 9 nearby residues. Favorable polarity/logP balance despite higher MW. |
| `24.sdf` | `Oc1ccccc1-c1cccc2nc(Nc3ccccc3)cnc12` | 313; 4.7; 0.57 | TYR242 C contact **3.7 Å**; 9 nearby residues; ligand O–GLY239 N **3.4 Å** is a possible H bond. Lowest MW selected. |
| `29.sdf` | `Oc1cccc(Nc2nc(-c3ccccc3)c3nc4ccccc4c-3[nH]2)c1` | 352; 5.2; 0.42 | TYR242 C contact **4.0 Å**; 7 nearby residues. Retained as a polar-scaffold alternative, with logP a clear liability. |

The TYR242 evidence is **hydrophobic proximity to its aromatic side chain**, not a confirmed interaction energy. No generated pose showed a ligand N/O within 3.5 Å of TYR242 OH, so **none supports a TYR242 hydrogen-bond assignment**. The two GLY239 distances are hydrogen-bond *possibilities* based on atom distance alone. These generated poses and property estimates do not establish binding affinity.