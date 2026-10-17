The two observed TPS sites use much the same recognition pattern. TPS **A:403** binds mainly to protein chain A, and TPS **B:402** binds mainly to chain B. In both, Glu263 contacts the TPS amino group, His54 lies beside its phosphate, and Leu56 and Leu168 pack against its carbon framework.

| Interaction | TPS A:403 | TPS B:402 |
|---|---|---|
| Amino-group hydrogen bond | TPS N4A–Glu263 OE1: 2.90 Å donor–acceptor distance, 142° donor–H–acceptor angle | TPS N4A–Glu263 OE2: 3.03 Å, 147° |
| His54 and phosphate | His54 NE2–TPS O3: 3.10 Å, 164°; consistent with a hydrogen bond | His54 NE2–TPS O3: 2.94 Å, 123°; close, but less favorable in angle |
| Additional polar contact | TPS N4A–His54 backbone O: 3.17 Å, 142° | TPS N4A–His54 backbone O: 3.25 Å, 131°; weaker geometry |
| Carbon contacts | Leu56–TPS CM2: 3.55 Å; Leu168–TPS C5A: 3.80 Å; Glu263 side-chain carbon–TPS CM4: 3.67 Å | Leu56–TPS CM2: 3.40 Å; Leu168–TPS C5A: 3.72 Å; Glu263 side-chain carbon–TPS CM4: 3.51 Å |

These distances come from the coordinates in [kpthil_dimer.pdb](workspace/kpthil_dimer.pdb). The donor angles use the hydrogens present in that model; hydrogen positions are less certain than the heavy-atom positions.

**Water-mediated contacts recur at both sites.** TPS N1A lies near a water that also approaches the same-chain Gln172 NE2 (A: 3.05 and 3.23 Å; B: 2.82 and 3.40 Å). TPS N3A has an analogous water connection to same-chain His190 NE2 (A: 2.95 and 2.76 Å; B: 2.98 and 2.82 Å). A phosphate oxygen also connects through water to same-chain Tyr265 OH: A TPS O1–water–Tyr265 distances are 2.40/2.93 Å; B distances are 2.23/2.81 Å.

**The partner chain has an indirect role near the phosphate.** At A:403, TPS O3–water S:503–B:Asp122 OD2 measures 2.91/2.89 Å. At B:402, TPS O3–water S:466–A:Asp122 OD2 measures 2.18/2.80 Å. The closest direct partner-chain protein contacts are 4.17 Å at A:403 and 4.44 Å at B:402; the structure therefore supports water-mediated involvement of partner Asp122, without a clear direct partner-chain hydrogen bond or salt bridge to TPS.

**Salt-bridge assessment:** [PLIP’s report](workspace/plip_output/kpthil_dimer_report.txt) labels His54–phosphate interactions as salt bridges, using distances of 5.19 Å for A and 4.99 Å for B to the phosphate group. The supplied His54 atom records show a single NE2 hydrogen and do not establish a positively charged histidine. I therefore regard the A contact as a geometrically supported hydrogen bond, the B contact as a weaker polar contact, and **neither formal salt bridge as established**.

I combined PLIP interaction calls with direct heavy-atom distance checks and donor-angle checks because PLIP did not list every close, chemically plausible contact, including the Glu263 amino-group interaction at A:403. Conversely, proximity alone was insufficient: for example, A:Asp215 OD1 is 3.08 Å from TPS O2, but both oxygens are acceptors, so that distance does not establish a hydrogen bond. Water-bridge assignments are supported by oxygen distances; their exact hydrogen-bond directions remain incomplete.

No ATP molecule is present in the supplied structure. Mg C:3 and C:4 sit at separate interchain regions with approximately 2.0–2.3 Å contacts to Asp30 from the partner chain and Asp75/Asp212 from the local chain. Those metal-coordination sites may inform an **inferred ATP site**, but they are not observed ATP interactions and should not be merged with the two observed TPS-binding sites.