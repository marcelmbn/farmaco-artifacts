I continued the Boltz-2 screen and completed ligands **18–33** successfully. All returned `ok: true`.

Current completion status:

- Previously completed: ligands **1–17**
- Newly completed: ligands **18–33**
- Remaining: ligands **34–256**

Best new results from ligands 18–33:

| Ligand # | SMILES | Boltz-2 affinity | predicted pIC50 | binding probability | confidence |
|---:|---|---:|---:|---:|---:|
| 18 | `COc1ccc(NCc2cccc(NS(C)(=O)=O)c2)c(C(=O)Nc2ccc(Cl)cn2)c1` | -0.8828 | 9.3882 | 0.3672 | 0.4932 |
| 26 | `COc1ccc(NCc2ccc3nc(N)sc3c2)c(C(=O)Nc2ccc(Cl)cn2)c1` | -0.7734 | 9.2390 | 0.3789 | 0.4750 |
| 31 | `COc1ccc(NCc2cn(C)nc2C(F)(F)F)c(C(=O)Nc2ccc(Cl)cn2)c1` | -0.2109 | 8.4717 | 0.4082 | 0.4943 |
| 20 | `COc1ccc(NCc2c[nH]c3ncncc23)c(C(=O)Nc2ccc(Cl)cn2)c1` | -0.1133 | 8.3385 | 0.1934 | 0.4899 |
| 19 | `COc1ccc(NCc2ccccc2N2CCN(C)CC2)c(C(=O)Nc2ccc(Cl)cn2)c1` | 0.1328 | 8.0028 | 0.3047 | 0.4936 |

I cannot honestly claim ligands 34–256 are complete yet. The workflow requires one Boltz-2 call per ligand, and the remaining 223 calls still need to be run.