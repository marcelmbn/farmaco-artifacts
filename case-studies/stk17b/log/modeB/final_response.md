I loaded `Reductive_Amination_Ligands.csv` and confirmed it contains **256 ligand SMILES**.

However, I could **not complete Boltz-2 predictions for all 256 ligands** because the Boltz-2 workflow began returning:

> `MSA Search failed with status 429`

after several successful predictions. I will not fabricate a full 256-ligand ranking. Below is the completed Boltz-2 ranking for the successfully processed ligands, followed by PLIP interaction analysis for the top five completed poses.

## Completed Boltz-2 ranking

Ranked by **predicted pIC50 descending** and, equivalently here, lower `binding_affinity` is better.

| Rank | SMILES | Boltz-2 binding_affinity | predicted_pIC50 | binding_probability | confidence | ipTM | complex_plDDT | complex_ipLDDT |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1c[nH]nc1-c1ccccc1` | 0.4297 | 7.5979 | 0.1206 | 0.9090 | 0.9635 | 0.8954 | 0.8914 |
| 2 | `COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1cccc(NS(C)(=O)=O)c1` | 0.5391 | 7.4487 | 0.0791 | 0.8959 | 0.9336 | 0.8864 | 0.8477 |
| 3 | `COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1c[nH]c2ncncc12` | 0.5781 | 7.3954 | 0.2197 | 0.9111 | 0.9752 | 0.8951 | 0.9021 |
| 4 | `COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1cccn1S(=O)(=O)c1ccc(C)cc1` | 0.6406 | 7.3102 | 0.1729 | 0.8980 | 0.9469 | 0.8857 | 0.8527 |
| 5 | `COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1ccccc1N1CCN(C)CC1` | 1.1250 | 6.6495 | 0.1572 | 0.8974 | 0.9634 | 0.8809 | 0.8052 |
| 6 | `COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1cnc(N)nc1` | 1.2500 | 6.4790 | 0.0850 | 0.9082 | 0.9716 | 0.8923 | 0.8881 |

## Top-five interaction analysis

PLIP was run on the top five completed Boltz-2 poses.

### Rank 1  
SMILES: `COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1c[nH]nc1-c1ccccc1`

**Detected interactions:** 2 H-bonds, 6 hydrophobic contacts  
**π–π stacking:** none detected  
**Salt bridges:** none detected  

Key contacts:
- **H-bond:** Lys41 backbone donor → ligand acceptor, D–A 3.81 Å
- **Hinge H-bond:** **Ala111 backbone NH → ligand acceptor**, D–A 3.03 Å, angle 170.3°  
  - This is the clearest kinase hinge-like interaction among the completed poses.
- Hydrophobic contacts:
  - Leu37, multiple contacts
  - Ala58
  - Tyr110
  - Asp177

**Hinge assessment:** favorable; canonical-style backbone H-bond to **Ala111**.

---

### Rank 2  
SMILES: `COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1cccc(NS(C)(=O)=O)c1`

**Detected interactions:** 2 H-bonds, 5 hydrophobic contacts  
**π–π stacking:** none detected  
**Salt bridges:** none detected  

Key contacts:
- **H-bond:** Asp177 backbone donor → ligand acceptor, D–A 3.81 Å
- **Hinge H-bond:** ligand donor → **Ala111 backbone carbonyl**, D–A 3.52 Å
- Hydrophobic contacts:
  - Leu37
  - Ala58
  - Ile92
  - Leu163
  - Val176

**Hinge assessment:** favorable; ligand engages **Ala111 backbone carbonyl**, consistent with hinge recognition.

---

### Rank 3  
SMILES: `COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1c[nH]c2ncncc12`

**Detected interactions:** 1 H-bond, 3 hydrophobic contacts  
**π–π stacking:** none detected  
**Salt bridges:** none detected  

Key contacts:
- **H-bond:** ligand donor → Glu109 backbone carbonyl, D–A 3.84 Å
- Hydrophobic contacts:
  - Val45
  - Ala58
  - Leu163

**Hinge assessment:** partial/near-hinge; Glu109 is adjacent to the hinge region, but no Ala111 hinge H-bond was detected.

---

### Rank 4  
SMILES: `COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1cccn1S(=O)(=O)c1ccc(C)cc1`

**Detected interactions:** 0 H-bonds, 6 hydrophobic contacts  
**π–π stacking:** none detected  
**Salt bridges:** none detected  

Key hydrophobic contacts:
- Val45
- Leu37
- Ala58
- Tyr110
- Leu163
- Val176

**Hinge assessment:** weak; no backbone hinge H-bond detected despite hydrophobic packing near Tyr110/Ala111 region.

---

### Rank 5  
SMILES: `COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1ccccc1N1CCN(C)CC1`

**Detected interactions:** 1 H-bond, 5 hydrophobic contacts, 1 salt bridge  
**π–π stacking:** none detected  
**Salt bridge:** ligand tertiary amine with Glu115, distance 4.94 Å  

Key contacts:
- **Hinge H-bond:** **Ala111 backbone NH → ligand acceptor**, D–A 3.58 Å
- **Salt bridge:** Glu115 carboxylate ↔ ligand tertiary amine
- Hydrophobic contacts:
  - Leu37
  - Val45
  - Leu108
  - Leu163

**Hinge assessment:** favorable; retains an Ala111 backbone H-bond and adds a Glu115 salt-bridge-like interaction.

## Summary

Among the completed Boltz-2 predictions, the strongest predicted ligand was:

`COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1c[nH]nc1-c1ccccc1`

It had the best predicted pIC50, lowest Boltz affinity value, and a strong **Ala111 hinge backbone H-bond**.

Across the top completed poses:
- **Hinge H-bonds to Ala111** were observed for ranks **1, 2, and 5**.
- **No π–π stacking** was detected by PLIP in the top five completed poses.
- **One salt bridge** was detected, in rank 5, involving **Glu115** and the ligand tertiary amine.
- Recurrent hydrophobic pocket contacts included **Leu37, Val45, Ala58, Tyr110, Leu163, Val176, and Asp177**.

A full 256-ligand ranked table could not be produced in this run because Boltz-2 returned repeated MSA rate-limit errors.