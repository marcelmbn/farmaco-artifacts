## PGK2 pocket-conditioned generation

I used the bound ligand in `reference_ligand.sdf` to center a 12.5 Å generation region at **(52.42, 43.78, 25.95) Å** in `receptor.pdb`. Of **30 requested samples, 29 yielded distinct, RDKit-readable molecules and poses**; sample 19 produced no SDF. None of the 29 matched a PAINS filter, while 15 matched a Brenk structural alert.

For the nine candidates below, PoseBusters passed all **12 molecule-only checks**. A separate receptor-distance screen found **no heavy-atom van der Waals overlaps greater than 0.65 Å**. The reported TYR242 distances are between ligand carbon and the tyrosine ring; proximity alone is not proof of a hydrophobic interaction.

| Pose file | Candidate SMILES | MW / logP / QED | TYR242 pose evidence | Selection reason |
|---|---|---:|---|---|
| `1.sdf` | `NCc1cc2ccccc2nc1Nc1ccnc(-c2cccnc2)n1` | 328 / 3.3 / 0.60 | Ring C–C **3.90 Å** | Best lipophilicity balance; contacts also near PHE292 and LEU257. |
| `3.sdf` | `c1ccc(N2CCCCC2c2nc(-c3cnc4ccccn34)no2)cc1` | 345 / 4.1 / 0.56 | Ring C–C **4.18 Å** | Numerous close protein contacts without a screened alert. |
| `8.sdf` | `O=c1c2ccccc2nc(NCCc2ccccc2)n1Cc1ccccc1` | 355 / 4.1 / 0.57 | Ring C–C **3.88 Å** | Moderate properties and TYR242 proximity, although fewer close contacts overall. |
| `17.sdf` | `CCNc1cccc2[nH]c(-c3ccccc3N3N=C(c4ccccc4)CN3)nc12` | 382 / 4.4 / 0.48 | Ring C–C **4.05 Å** | PLIP identifies a **GLY313 hydrogen bond** (donor–acceptor 3.08 Å), plus LEU257 contacts and PHE292 π-stacking. |
| `24.sdf` | `CC(=O)N(c1ccccc1)c1cc(-c2ccccc2Cl)[nH]c1N1CCN(C)CC1` | 409 / 4.8 / 0.68 | Ring C–C **3.96 Å** | High QED and contacts near PHE292, LEU257 and VAL342; somewhat lipophilic. |
| `26.sdf` | `COc1ccccc1-c1nc(Nc2ccccc2)c2ncnc(N3CCCC3)c2n1` | 398 / 4.4 / 0.53 | **PLIP hydrophobic contact, 3.79 Å** | Strong pocket-contact pattern; PLIP also finds PHE292 π-stacking. |
| `27.sdf` | `CN1C=C(C(CC(=O)N2CCCCCC2)c2ccccc2)Nc2ccccc21` | 376 / 5.0 / 0.82 | Ring C–C **3.81 Å** | Highest QED in this shortlist; lipophilicity needs attention. |
| `28.sdf` | `c1ccc(-c2nc3[nH]c4ccccc4c3c(-c3ccccc3)[nH+]2)cc1` | 322 / 4.9 / 0.50 | **PLIP hydrophobic contact, 3.64 Å** | Eight PLIP hydrophobic contacts, including TYR242; charged form warrants follow-up. |
| `29.sdf` | `Cc1nc2ccc3c(c2c2c1=C(Nc1ccccn1)N=C2CC1CCCCC1)=CC=N3` | 408 / 4.4 / 0.70 | Ring C–C **4.25 Å; no confirmed TYR contact** | Favorable QED and additional pocket contacts; retained as a property-balanced alternative. |

Pose files are under `run_1389f270/sbdd_pxm_20261014_065822/sbdd_pxm_20261014_065822_SDF/`. **No selected pose showed a plausible TYR242 hydrogen bond**; the closest ligand N/O-to-TYR242-OH distance across these candidates was 4.2 Å. The clearest *confirmed* TYR242 hydrophobic contacts are poses `26.sdf` and `28.sdf`. Other shortlisted TYR242 entries are geometric contact hypotheses.

The remaining successful samples were deprioritized for structural alerts, higher lipophilicity, weaker pocket/property balance, or a combination. These are generated-pose assessments—not measured binding affinities—and the PoseBusters results were molecule-only checks, not receptor-conditioned validation.