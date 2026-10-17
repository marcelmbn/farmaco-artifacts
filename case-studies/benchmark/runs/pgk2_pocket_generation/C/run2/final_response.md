PocketXMol generated **30 PGK2 pocket samples** from the bound ligand’s 3D pocket. Twenty-nine produced valid, distinct molecules and poses; sample 9 failed RDKit sanitization. All 29 usable poses passed PoseBusters and had no receptor clashes under the geometric screen. Twenty-one had a distance-qualified hydrophobic contact with TYR242; none had a distance-qualified TYR242 hydroxyl hydrogen bond.

I selected four candidates for follow-up:

| ID | SMILES | Selection reason |
|---|---|---|
| 25 | `O=c1nc(-c2ccc(O)cc2)[nH]c(Nc2ccccc2)c1-c1ccccc1` | TYR242 contact at 3.64 Å, no structural alert, balanced properties |
| 16 | `c1ccc(C2=N[N@@H+]3C(=Nc4ccccc43)C2=Nc2c[nH]c3ccccc23)cc1` | TYR242 contact at 3.89 Å and lower cLogP; carries an imine alert |
| 17 | `Oc1ccc(C2=c3ccccc3=c3ccc4c(c3O2)Nc2ccccc2C=4)cc1` | Strongest selected TYR242 contact at 3.48 Å; predicted solubility is poor |
| 26 | `C1=NC(N2CCNCC2)=C2NC=C(c3ccccc3)C=C2N=C1c1ccccc1` | Best physicochemical score in the batch; TYR242 contact is weaker at 4.48 Å and predicted hERG risk is high |

The [full report](workspace/REPORT.md) gives pose evidence, protein contacts, properties, alerts, selection tradeoffs, and the failed-sample accounting. The [per-sample assessment](workspace/artifacts/assessment.csv) covers all 30 attempts, and the [selected poses](workspace/artifacts/selected.sdf) are ready for inspection. These contacts are geometric pose evidence, not measured binding affinity.