## TPS recognition in the KpThiL dimer

The structure contains **TPS A:403** bound to protein chain A and **TPS B:402** bound to protein chain B. The two sites use the same main residues. Distances below are between heavy atoms unless a hydrogen is named.

| Interaction | TPS A:403 | TPS B:402 | Assessment |
|---|---|---|---|
| Glu263 and TPS ring | Glu263 OE1–N4A 2.90 Å; N3–OE1 3.38 Å | Glu263 OE2–N4A 3.03 Å; N3–OE2 3.44 Å | N4A donates a geometrically supported hydrogen bond to Glu263 in both sites. The proximity of Glu263 to the positively charged thiazolium N3 supports an ion-pair assignment, with the charge inferred from TPS chemistry rather than specified in the PDB. |
| His54 and phosphate | His54 NE2–TPS O3 3.10 Å | His54 NE2–TPS O3 2.94 Å | Direct hydrogen bond in both sites; the modeled N–H···O angles are 164° and 123°, respectively. TPS N4A also approaches the His54 backbone O at 3.17 and 3.25 Å, with modeled donor angles of 142° and 131°. |
| Hydrophobic packing | Leu56–TPS CM2 3.55 Å; Leu168–TPS ring carbon 3.80 Å | Leu56–TPS CM2 3.40 Å; Leu168–TPS ring carbon 3.72 Å | Recurring contacts around the nonpolar part of TPS. The aliphatic portion of Glu263 also approaches TPS CM4 at 3.67 and 3.51 Å. |
| Ordered water | TPS N3A–HOH 68 2.95 Å; HOH 68–His190 NE2 2.76 Å | TPS N3A–HOH 114 2.98 Å; HOH 114–His190 NE2 2.82 Å | A: modeled hydrogen directions support a His190–water–TPS bridge. B: proximity is similar, but the modeled His190 protonation does not support the same donor geometry; this bridge remains tentative. |

**Other nearby atoms need care in interpretation.** Asn53 backbone O is 3.04–3.31 Å from TPS ring nitrogens in both sites, but those atoms are acceptors, so these distances do not establish hydrogen bonds. In A, Asp215 OD1 is 3.08 Å from TPS phosphate O2; this is also an O···O proximity, not a hydrogen bond. Phe55 is nearby mainly through backbone atoms; the evidence does not establish aromatic stacking. Several waters approach phosphate oxygens, but some modeled O···O separations are unusually short (about 2.2–2.4 Å), so I would not assign additional water bridges confidently.

**The partner chain does not show a convincing recognition contact.** The closest opposite-chain protein atom is Thr124 CG2, 4.17 Å from TPS A:403 and 4.44 Å from TPS B:402. No opposite-chain hydrogen bond or salt bridge is supported. The observed recognition contacts are principally within each ligand’s own protein chain.

### Methods and limits

I measured atom distances and modeled donor–H···acceptor angles from [kpthil_dimer.pdb](workspace/kpthil_dimer.pdb) and cross-checked interaction categories with [PLIP’s report](workspace/plip/kpthil_dimer_report.txt). The PDB reports 1.52 Å resolution and TPS occupancies of 0.82 (A) and 0.79 (B); hydrogen positions and protonation assignments still warrant caution. PLIP labels a His54–phosphate salt bridge using group-centroid distances near 5 Å, but the modeled His54 has one ring proton and does not establish a positively charged histidine ion pair. Its **direct phosphate hydrogen bond** is the better-supported assignment. No direct Mg²⁺ coordination to TPS was found: the closest Mg–TPS distances are 4.02 Å in A and 5.09 Å in B. No convincing π interaction was identified.

**These are observed TPS-binding sites.** The file contains no ATP ligand, so it provides no observed ATP contacts or independently established ATP-binding site. Any ATP-site assignment would be an inference requiring separate evidence.