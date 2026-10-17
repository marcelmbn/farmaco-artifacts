## PGK2 pocket-conditioned generation

I centered a 12 Å pocket sphere on the heavy-atom centroid of the bound `reference_ligand.sdf` pose in `receptor.pdb` and requested **30 new molecules**. PocketXMol returned 30 distinct SMILES and 30 poses; it reported **no incomplete or unsuccessful samples**. All 30 passed RDKit validity assessment and all 22 PoseBusters dock-mode checks, including receptor-clash checks. PLIP found protein contacts for every pose.

**TYR242:** Six poses had a PLIP-classified *hydrophobic* contact with chain A TYR242: candidates **3, 20, 23, 24, 26 and 29** (3.74–3.95 Å). **None had a TYR242 hydrogen bond.**

### Selected candidates

All eight below passed the structural-alert screen and PoseBusters dock-mode checks. Contact counts and residue assignments describe the *generated poses*, not measured affinity.

| ID | SMILES | Pose evidence and selection reason |
|---|---|---|
| **23** | `Oc1ccc(-c2nnc(-c3nn4c5ccccc5cc4c4ccccc34)o2)cc1` | **TYR242 hydrophobic, 3.93 Å**; 12 hydrophobic contacts and PHE292 π-stacking. Strong contact coverage; cLogP **5.06** merits solubility follow-up. |
| **29** | `Oc1ccc2c(c1)Oc1c(-c3ccc4ccccc4n3)oc3c(O)ccc-2c13` | **TYR242 hydrophobic, 3.74 Å**; GLU344 hydrogen bond and PHE292 π-stacking. Multiple contact types, but cLogP **5.83** and QED **0.38** make it a property-optimization candidate. |
| **25** | `CN1CCCC1CNC(=O)C(c1ccccc1)n1c(=O)c2ccccc2n(C)c1=O` | Five hydrophobic contacts, including LEU257 and TRP345; cLogP **1.50**, QED **0.70**. Strongest property balance among the selected poses; no TYR242 contact. |
| **1** | `CC(CCCO)NC(=O)C(c1ccc(F)cc1)c1ccc2ccccc2c1` | Six hydrophobic contacts across ALA215, LEU257, PHE292 and VAL342; QED **0.65**, cLogP **4.39**. Good property/contact compromise; no TYR242 contact. |
| **19** | `O=c1c(N2CCc3ccccc3C2)nc2c(-c3ccccc3)ncc3c2n1CC3` | Five hydrophobic contacts and PHE292 π-stacking; QED **0.53**, cLogP **3.58**. Less lipophilic alternative; no TYR242 contact. |
| **13** | `O=c1nc(N(CCc2ccccc2)c2ccccc2)[nH]c2ccccc12` | PHE292 π-stacking plus three hydrophobic contacts; QED **0.59**, cLogP **4.30**. Property-balanced, though contact coverage is narrower; no TYR242 contact. |
| **6** | `O=C(NCc1ccccc1)C1Nc2c(cnc3ccccc23)-c2ncccc21` | Three hydrophobic contacts at ALA215, LEU257 and VAL342; QED **0.57**, cLogP **4.08**. Lower-contact, alert-free backup; no TYR242 contact. |
| **18** | `O=C(Cc1c(-c2ccccc2)oc2[nH]c3ccccc3c12)Nc1ccccc1` | Seven hydrophobic contacts and PHE292 π-stacking. Retained for pose coverage, but cLogP **5.76** and QED **0.42** weaken its property profile; no TYR242 contact. |

**Accounting for the other samples:** All 30 were successfully generated and passed pose-validity/clash checks, so none was excluded for a failed sample or detected receptor clash. Eleven of 30 triggered at least one non-PAINS structural alert; **none triggered a PAINS alert**. The other TYR242-contacting poses were not shortlisted: **3** had high predicted AMES and hERG scores, **20** had high predicted hERG and cLogP, **24** triggered an NIH alert, and **26** triggered a polycyclic-aromatic-hydrocarbon alert. Selection favors contact evidence *alongside* tractable properties rather than contact count alone.

These are computational pose and property hypotheses. PoseBusters passing does not establish binding, and the ADMET scores and PLIP contacts require experimental follow-up.