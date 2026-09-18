## Interaction-profile analysis: AmpC cocrystal ligands

I analyzed the four ligands with final AmpC cocrystal structures:

| PDB | Crystal ligand | Catalog ID | Dataset No. | Ki, µM | Original DOCK score | Global rank |
|---|---|---:|---:|---:|---:|---:|
| 9C81 | A1AU0 | Z4462773688 | 1145 | 322.96 | -72.00 | 1,544,474 |
| 9C6P | A1AUT | Z6615017509 | 131 | 0.86 | -88.08 | 2,216 |
| 9C84 | A1AU1 | Z6615020275 | 321 | 1.31 | -85.98 | 6,607 |
| 9DHL | A1AU5 | Z6615017782 | 397 | 0.95 | -85.43 | 8,574 |

Docking was run against **1L2S**, the original docking receptor. The cocrystal structures were used only as retrospective experimental references.

## Ligand RMSD and pose quality

Heavy-atom RMSD was computed against the closest equivalent crystallographic ligand copy in chains A/B.

| PDB reference | Ligand | Published original docking RMSD, Å | This redocking rank-1 RMSD, Å | Best RMSD among 5 generated poses, Å | PoseBusters ligand-geometry flags |
|---|---|---:|---:|---:|---|
| 9C81 | Z4462773688 | 5.61 | 1.75 | 0.95 | Pass, 12/12 |
| 9C6P | Z6615017509 | 3.14 | 2.00 | 0.27 | Pass, 12/12 |
| 9C84 | Z6615020275 | 0.79 | 0.24 | 0.24 | Pass, 12/12 |
| 9DHL | Z6615017782 | 0.97 | 2.20 | 0.47 | Pass, 12/12 |

PoseBusters did not flag ligand-internal geometry problems for the rank-1 docked poses: bond lengths, bond angles, aromatic flatness, internal clash, valence, and internal-energy checks passed.

## Recurring crystallographic AmpC interaction pattern

Across the four cocrystal structures, the ligands bind in the canonical AmpC β-lactamase active site. Recurring contacts include:

- **Ser64**: catalytic/oxyanion-region contact, often backbone-mediated.
- **Lys67**: polar contact to sulfonamide/carboxylate/acceptor groups.
- **Gln120 / Asn152**: frequent hydrogen bonds to ligand polar atoms.
- **Tyr150 / Tyr221**: aromatic or π-stacking contacts depending on ligand.
- **Ala318 / Gly320 region**: backbone hydrogen bonds in the oxyanion-hole region.
- **Thr316**: often participates in halogen or polar contacts.
- **Leu119 / Leu293 / Ala318**: hydrophobic pocket contacts.

These residues match the expected AmpC active-site region identified in the pocket-detection analysis.

## Crystal versus docked interaction fingerprints

### 9C81 / Z4462773688

**Crystal contacts:**

- H-bonds: **Gln120, Asn152, Gly320, Ala318**
- Hydrophobic: **Leu119, Leu293, Ala318**
- Water bridges: **Ser212, Tyr221, Gly321**

**Docked rank-1 contacts:**

- H-bonds: **Tyr150, Ala318**
- Hydrophobic: **Tyr221, Leu119, Leu293**
- Salt bridges: **Lys67, Lys315**

**Assessment:**

- The docked pose is in the active-site region and recovers some hydrophobic contacts.
- However, it misses the main crystal H-bond network to **Gln120/Asn152/Gly320**.
- The pose instead forms salt-bridge-like contacts to **Lys67/Lys315**, suggesting a shifted polar-anchor geometry.
- This is a weak ligand experimentally, Ki ~323 µM, and the published original docking pose was poor, RMSD **5.61 Å**.

**Conclusion:** active-site localization is recovered, but the crystallographic interaction pattern is not well reproduced.

---

### 9C6P / Z6615017509

**Crystal contacts:**

- H-bonds: **Lys67, Asn152, Ser64, Ala318**
- Hydrophobic: **Leu119, Tyr150**
- π-stacking: **Tyr150**
- Halogen contact: **Thr316**

**Docked rank-1 contacts:**

- H-bonds: **Gly320, Gln120, Asn152, Lys67, Ser64, Ala318**
- π-stacking: **Tyr221**
- Halogen contact: **Asn346**

**Assessment:**

- The docked pose recovers the main AmpC polar interaction network very well:
  - **Ser64**
  - **Lys67**
  - **Asn152**
  - **Ala318**
  - **Gln120/Gly320 region**
- The main difference is the aromatic/halogen orientation:
  - Crystal: π/halogen contacts with **Tyr150/Thr316**
  - Docked: π/halogen contacts shifted to **Tyr221/Asn346**
- Published original docking RMSD was **3.14 Å**, consistent with a pose that places the ligand in the correct site but imperfectly orients substituents.
- In this redocking, the rank-1 pose was moderate, RMSD **2.00 Å**, but a lower-ranked generated pose reached **0.27 Å**.

**Conclusion:** activity was recovered; the binding site and core polar interactions were recovered, but top-pose ranking did not always select the best crystallographic pose.

---

### 9C84 / Z6615020275

**Crystal contacts:**

- H-bonds: **Asn152, Ser64, Ala318, Lys67**
- π-stacking: **Tyr221**
- Halogen contact: **Thr316**
- Additional polar contacts near **Gly320/Asn343** in one chain

**Docked rank-1 contacts:**

- H-bonds: **Ser64, Ala318, Asn152, Lys67**
- π-stacking: **Tyr221**
- Halogen contact: not recovered in rank-1 PLIP fingerprint

**Assessment:**

- This is the clearest successful pose.
- The rank-1 redocked pose has RMSD **0.24 Å** against the crystal pose.
- The key polar and aromatic interaction fingerprint is preserved:
  - **Ser64**
  - **Lys67**
  - **Asn152**
  - **Ala318**
  - **Tyr221 π-stacking**
- The main missing feature is the crystallographic **Thr316 halogen contact**, but the global pose is essentially correct.

**Conclusion:** docking recovered the binding mode very well.

---

### 9DHL / Z6615017782

**Crystal contacts:**

- H-bonds: **Ser64, Asn152, Lys67, Arg204, Ala318**
- Hydrophobic: **Leu119, Ala318**
- π-stacking: **Tyr150, Tyr221**
- Halogen contact: **Thr316**

**Docked rank-1 contacts:**

- H-bonds: **Asn152, Lys67, Ser64, Ala318**
- Hydrophobic: **Tyr221**
- π-stacking: not detected in rank-1 PLIP fingerprint
- Halogen contact: not detected

**Assessment:**

- The rank-1 redocked pose recovers the key polar anchor residues:
  - **Ser64**
  - **Lys67**
  - **Asn152**
  - **Ala318**
- However, it loses the crystallographic aromatic and halogen interaction pattern involving **Tyr150/Tyr221/Thr316**.
- Rank-1 RMSD was **2.20 Å**, but a lower-ranked generated pose reached **0.47 Å**.
- Thus, sampling produced a near-crystal pose, but confidence ranking did not select it.

**Conclusion:** active-site recognition was correct, but rank-1 pose selection was imperfect.

## Overall findings

### Binding mode recovered well

Best cases:

1. **9C84 / Z6615020275**
   - Rank-1 RMSD: **0.24 Å**
   - Recovers Ser64/Lys67/Asn152/Ala318/Tyr221 pattern.
   - Strong example of correct docking pose.

2. **9DHL / Z6615017782**
   - Published original RMSD: **0.97 Å**
   - This redocking found a near-crystal pose among alternatives: **0.47 Å**
   - Rank-1 pose was less accurate, indicating a scoring/ranking issue.

### Activity recovered but pose partly incorrect

1. **9C6P / Z6615017509**
   - Ki: **0.86 µM**
   - Published original RMSD: **3.14 Å**
   - Rank-1 redocking RMSD: **2.00 Å**
   - Key polar AmpC contacts were recovered, but aromatic/halogen geometry was shifted.
   - A near-perfect pose was sampled but ranked lower.

2. **9DHL / Z6615017782**
   - Ki: **0.95 µM**
   - Rank-1 redocking pose missed some crystallographic π/halogen contacts despite good activity.
   - Lower-ranked pose matched the crystal much better.

### Weak/incorrect-pose case

**9C81 / Z4462773688**

- Ki: **322.96 µM**
- Published original RMSD: **5.61 Å**
- Interaction fingerprint differed from the crystal pose.
- Docking localized the ligand to the active site but did not reproduce the crystallographic H-bond network.

## Key failure modes

1. **Correct pocket, wrong suborientation**
   - Ligands often docked in the AmpC active site but rotated or shifted substituents.

2. **Loss or displacement of halogen contacts**
   - Crystal halogen contacts to **Thr316** were often not reproduced.
   - Docked poses sometimes formed alternative halogen contacts, e.g. with **Asn346**.

3. **Aromatic-contact ambiguity**
   - Crystal π contacts involved **Tyr150** or **Tyr221**.
   - Docking sometimes switched which Tyr residue was contacted.

4. **Pose ranking failure**
   - For 9C6P and 9DHL, near-crystal poses were sampled but not ranked first.
   - This suggests the sampling engine can find the correct geometry, but scoring/confidence ranking can misprioritize poses.

5. **Polar-anchor rearrangement**
   - Some docked poses formed plausible but non-crystallographic polar interactions, e.g. extra salt bridges to **Lys67/Lys315** for 9C81.

## Bottom line

The AmpC active-site interaction pattern is substantially recovered for the potent ligands, especially **9C84** and partly **9DHL/9C6P**. The most conserved and successfully reproduced contacts are with **Ser64, Lys67, Asn152, and Ala318**.

However, docking is less reliable for fine pose details such as **Thr316 halogen bonding**, **Tyr150/Tyr221 aromatic geometry**, and ranking of multiple plausible poses. Thus, docking was effective at recognizing active-site binders, but not always sufficient to guarantee the experimentally correct binding mode as the top-ranked pose.