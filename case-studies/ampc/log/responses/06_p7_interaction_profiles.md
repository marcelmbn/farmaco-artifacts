## Interaction-profile analysis: AmpC cocrystal ligands

Analyzed the four experimentally solved AmpC hit structures:

| Cocrystal | Catalog ID | Farmaco ligand | Ki, µM | Original global rank | Original DOCK score |
|---|---|---|---:|---:|---:|
| 9C6P | Z6615017509 | ZINCnO00000dMi90 | 0.86 | 2,216 | -88.08 |
| 9C84 | Z6615020275 | ZINCoL00000dWJgJ | 1.31 | 6,607 | -85.98 |
| 9DHL | Z6615017782 | ZINCox0000081DUA | 0.95 | 8,574 | -85.43 |
| 9C81 | Z4462773688 | ZINCou000005LBQ1 | 322.96 | 1,544,474 | -72.00 |

Docking was performed against the original receptor model **1L2S**, using the final cocrystals only as validation references.

Workflows run:

- DiffDock docking to 1L2S: run `8`
- PoseBusters pose checks: run `9`
- PLIP on crystal complexes: run `10`
- PLIP on docked rank-1 complexes: run `12`

---

## Docked-vs-crystal pose comparison

Approximate ligand RMSDs were computed after superposing the cocrystal protein chains onto the 1L2S receptor and comparing heavy-atom MCS-mapped ligand coordinates.

| Cocrystal | Rank-1 docked RMSD, Å | Best RMSD among 10 poses, Å | Best pose rank | Interpretation |
|---|---:|---:|---:|---|
| 9C84 | 0.87 | 0.87 | 1 | Excellent pose recovery |
| 9C6P | 3.27 | 3.06 | 2 | Partial binding-mode recovery |
| 9DHL | 2.76 | 2.57 | 7 | Correct pocket/contact region, imperfect geometry |
| 9C81 | 5.55 | 5.55 | 1 | Poor pose recovery |

**Best recovered pose:** 9C84  
**Worst recovered pose:** 9C81

---

## PoseBusters quality checks

All 40 generated DiffDock poses were checked with PoseBusters dock-mode configuration.

| Cocrystal ligand | Poses checked | Rank-1 pass fraction | Mean pass fraction across 10 poses | Main flags |
|---|---:|---:|---:|---|
| 9C6P / Z6615017509 | 10 | 0.833 | 0.820 | protein-distance/proximity flags; some protein-overlap flags |
| 9C84 / Z6615020275 | 10 | 0.833 | 0.823 | protein-distance/proximity flags; some protein-overlap flags |
| 9DHL / Z6615017782 | 10 | 0.833 | 0.823 | one pose with extreme protein clash; several overlap flags |
| 9C81 / Z4462773688 | 10 | 0.833 | 0.827 | protein-distance/proximity flags; one overlap flag |

Common PoseBusters notes:

- Ligand chemistry checks generally passed.
- Failures were mostly placement/protein-proximity related.
- 9DHL had the clearest clash-related warning among the four.

---

## Crystal interaction fingerprints

The cocrystals showed recurring AmpC active-site contacts involving:

- **Ser64**
- **Lys67**
- **Asn152**
- **Thr316**
- **Ala318 / Gly320**
- **Tyr150 / Tyr221**
- Hydrophobic contacts with **Leu119 / Leu293**
- Occasional halogen contacts to **Thr316**

Recurring residues in crystal PLIP fingerprints:

| Residue | Seen in crystal structures |
|---|---:|
| Ala318 | 4 / 4 |
| Asn152 | 4 / 4 |
| Ser64 | 3 / 4 |
| Lys67 | 3 / 4 |
| Thr316 | 3 / 4 |
| Gly320 | 3 / 4 |
| Tyr221 | 3 / 4 |
| Leu119 | 3 / 4 |
| Tyr150 | 2 / 4 |
| Leu293 | 2 / 4 |

This matches the expected AmpC β-lactamase active-site region.

---

## Docked rank-1 interaction fingerprints

Recurring residues in docked rank-1 PLIP fingerprints:

| Residue | Seen in docked structures |
|---|---:|
| Ala318 | 4 / 4 |
| Asn152 | 4 / 4 |
| Lys67 | 4 / 4 |
| Ser64 | 4 / 4 |
| Tyr221 | 3 / 4 |

The docked poses consistently placed ligands in the catalytic cleft and recovered many of the key polar contacts, especially **Ser64/Lys67/Asn152/Ala318**.

---

## Docked-vs-crystal interaction similarity

Interaction fingerprints were compared using residue/type overlap and residue-only overlap.

| Cocrystal | Interaction-type fingerprint Jaccard | Residue-only Jaccard | Assessment |
|---|---:|---:|---|
| 9C84 | 0.56 | 0.56 | Best overall recovery |
| 9C6P | 0.42 | 0.50 | Partial recovery |
| 9DHL | 0.36 | 0.64 | Good residue recovery, poorer interaction-type match |
| 9C81 | 0.21 | 0.23 | Poor interaction recovery |

---

## Case-by-case interpretation

### 9C84 / Z6615020275 — best recovered binding mode

- Ki: 1.31 µM
- Rank-1 RMSD: 0.87 Å
- Crystal contacts: Ser64, Lys67, Asn152, Ala318, Thr316, Tyr221
- Docked contacts: Ser64, Lys67, Asn152, Ala318, Tyr221, halogen contact near Asn346

**Conclusion:** Docking recovered both the binding pose and the active-site interaction pattern well.

---

### 9C6P / Z6615017509 — active and partially recovered

- Ki: 0.86 µM
- Rank-1 RMSD: 3.27 Å
- Crystal contacts: Ser64, Lys67, Asn152, Ala318, Tyr150, Thr316
- Docked contacts: Ser64, Lys67, Asn152, Ala318, Tyr150, Tyr221

**Conclusion:** Docking recovered the active-site region and many key contacts, but the ligand geometry/orientation was only partially correct.

---

### 9DHL / Z6615017782 — active-site contacts recovered, pose imperfect

- Ki: 0.95 µM
- Rank-1 RMSD: 2.76 Å
- Best pose RMSD: 2.57 Å
- Crystal contacts: Ser64, Lys67, Asn152, Ala318, Thr316, Tyr150, Tyr221
- Docked contacts: Ser64, Lys67, Asn152, Ala318, Gly320, Thr316, Tyr221
- PoseBusters: one pose showed an extreme protein-clash flag.

**Conclusion:** Docking placed the ligand in the correct active-site region and recovered many residue contacts, but the precise pose was not fully crystallographic.

---

### 9C81 / Z4462773688 — weak hit with incorrect pose

- Ki: 322.96 µM
- Original rank: 1,544,474
- Rank-1 RMSD: 5.55 Å
- Crystal contacts: Asn152, Gln120, Ala318, Gly320, Leu119, Leu293, water-mediated contacts
- Docked contacts: Ser64, Asn152, Ala318, Gln120, Lys67, Lys315, Val211

**Conclusion:** This is the clearest failure case. The compound showed weak measurable activity, but the predicted pose did not reproduce the crystallographic binding mode or interaction fingerprint well.

---

## Key failure modes

1. **Correct pocket, wrong ligand orientation**  
   Seen most clearly for 9C6P and 9DHL. The ligand was placed in the AmpC active site but did not fully reproduce the crystal pose.

2. **Interaction-type mismatch**  
   Docking often recovered the same residues but not the same interaction classes, especially π-stacking and halogen contacts.

3. **Water-mediated contacts missing in docked models**  
   Crystal structures contained water bridges, especially for 9C81, but docked rank-1 complexes lacked these.

4. **Clash/proximity flags**  
   PoseBusters identified protein-proximity or overlap issues in subsets of poses; 9DHL had the most notable clash-related warning.

5. **Weak/low-ranked ligand pose failure**  
   9C81 was experimentally weak and poorly ranked by docking; its cocrystal pose was not well recovered.

---

## Overall conclusion

The generated docked poses generally recovered the **AmpC active-site region** and recurring catalytic-cleft contacts, especially:

- **Ser64**
- **Lys67**
- **Asn152**
- **Ala318/Gly320**
- **Thr316**
- **Tyr150/Tyr221**

However, binding-mode accuracy varied substantially.

- **Strong recovery:** 9C84  
- **Partial recovery:** 9C6P and 9DHL  
- **Poor recovery despite measurable activity:** 9C81  

Thus, docking was effective for identifying active AmpC ligands and the correct binding pocket, but pose-level accuracy was not uniformly reliable.