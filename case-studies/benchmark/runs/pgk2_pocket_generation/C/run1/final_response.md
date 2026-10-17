PocketXMol generated **30 unique, valid molecules** from the pocket defined by `receptor.pdb` and the bound `reference_ligand.sdf`. All 30 poses had no receptor heavy-atom contact below 2.2 Å. PoseBusters passed 29; sample 21 failed aromatic-ring flatness and was excluded.

Using a 4.5 Å ligand-to-TYR242 aromatic-carbon cutoff, **21 poses have a hydrophobic TYR242 contact**. None has a geometrically compatible hydrogen bond to TYR242 within 3.5 Å. The reference ligand does have a possible 2.86 Å hydrogen bond to its OH group.

| Rank | Sample | SMILES | TYR242 contact | Selection reason |
|---:|---:|---|---|---|
| 1 | 10 | `NC1=c2ccccc2=C2C(c3ccccc3)=NN=c3ccccc3=C2N1` | None by cutoff | QED 0.672, logP 0.31; 7 contacted residues |
| 2 | 12 | `Nc1cc2c(cn1)[nH]c1ccc(N3CCN[C@@H](c4cccc[nH+]4)C3)cc12` | None by cutoff | 10 residues; 96% of ligand heavy atoms contact protein |
| 3 | 20 | `CN(c1ccc2[nH]cnc2c1)S(=O)(=O)c1ccc(-n2cn[nH+]c2)cc1` | Hydrophobic, 4.46 Å | QED 0.598, logP 1.39 |
| 4 | 25 | `C1=c2ccccc2=c2nnc3ccc(-c4ccc5ccccc5n4)c(n23)=C1` | Hydrophobic, 3.65 Å | 10 residues; logP 2.81 |
| 5 | 23 | `Nc1[nH]c2ccccc2c1C1=NC(c2ccccc2O)=C2[NH+]=c3ccccc3=C12` | Hydrophobic, 3.96 Å | 8 residues; logP 1.19 |
| 6 | 13 | `N#Cc1cccc(-c2cnc(N3CCN(c4ccc(F)c(F)c4)CC3)c3ccccc23)n1` | None by cutoff | 8 residues; logP 4.77 |
| 7 | 26 | `Oc1ccc(-c2nn(-c3ccnc4ccccc34)c3ccccc23)cc1` | None by cutoff | 81% ligand contact coverage; logP 4.95 |
| 8 | 06 | `Cc1cccc2nc3c(nc12)Sc1cccnc1N1CCN(CC1)c1ccccc1-3` | Hydrophobic, 4.01 Å | No structural alert; logP 4.79 |
| 9 | 02 | `O=c1[nH]c2ccccc2cc1Cc1ccccc1-c1nc2ccccc2o1` | None by cutoff | No structural alert; logP 4.93 |
| 10 | 22 | `c1ccc(Nc2ncc(-c3ccccc3)nc2Oc2ccccc2)cc1` | Hydrophobic, 3.90 Å | 10 residues and no alert; **logP 5.68 is a liability** |

All ten pass PoseBusters and have no PAINS or Brenk catalog alert. These are pose and property leads, not measured PGK2 binders.

The [full report](workspace/analysis/report.md) gives each selected pose’s nearest protein contacts, properties, and selection rationale, plus a disposition for **all 30 samples**. The [candidate data](workspace/analysis/all_candidates.csv), [PoseBusters results](workspace/analysis/posebusters.csv), and 30 SDF poses in `samples/` are saved alongside it. PocketXMol reported **zero unsuccessful, incomplete, or missing samples**; the other 20 were excluded during triage.