PocketXMol generated **30 samples** from the reference ligand’s PGK2 pocket. **23 were valid, unique molecules**; two were disconnected and five failed chemical validation. Of the valid poses, two had a receptor distance clash. The full [assessment](workspace/assessment.csv) accounts for every sample, including failures.

**No generated pose contacted TYR242** within the hydrogen bond or aromatic hydrophobic distance criteria. The closest valid pose was 5.19 Å away. The six shortlisted molecules are therefore provisional follow-up candidates, not TYR242-engaging designs:

| Rank | ID | SMILES | Pose evidence and reason |
|---:|---:|---|---|
| 1 | 26 | `NC1=Nc2cc(-n3cnc4ccccc43)ccc2N(Cc2ccccn2)C=N1` | 39 protein contact pairs within 4 Å; good calculated polarity and lipophilicity. |
| 2 | 0 | `O=C(c1ccc[nH+]c1-c1n[nH]cc1-c1ccccc1)N1CCOCC1` | 13 contact pairs; strongest predicted drug-likeness, though cationic. |
| 3 | 16 | `Nc1ncc([C@H](c2ccccc2)[C@H](Cc2cccc(O)c2)c2ccccc2)cn1` | 19 contact pairs; no structural alert, with cLogP near 5. |
| 4 | 29 | `c1cc2cc(c1)Cc1cnc(nc1)NCCCc1cncc(c1)CC2` | Compact, alert-free structure; 11 contact pairs. |
| 5 | 2 | `Cc1nc([C@H]2Cn3cnc4cc5c(C(=O)O)ccc(c5nc43)SCN2)cs1` | 13 contact pairs and favorable calculated properties; predicted AMES liability. |
| 6 | 12 | `Cn1cnc2c1N=Cc1ccccc1N2CC=Cc1cc(O)ccc1Cl` | 12 contact pairs and good predicted drug-likeness; predicted hERG liability. |

All six pass the pose geometry checks and have no detected PAINS or Brenk alert. Their poses are in [selected_candidates.sdf](workspace/selected_candidates.sdf); the [full report](workspace/PGK2_report.md) gives methods, properties, contact residues, and selection limits. No binding affinity was measured or predicted.