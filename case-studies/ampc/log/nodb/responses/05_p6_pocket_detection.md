## Pocket detection on AmpC structures

Structures used:

- Original docking receptor: **1L2S**
- Final cocrystal structures: **9C81, 9C6P, 9C84, 9DHL**

Pocket detection was run with **P2Rank** on 1L2S and the four cocrystal structures. I also ran **Pocketeer** on cleaned 1L2S as an independent check.

## Known AmpC active-site region

The AmpC β-lactamase active site is expected around the conserved catalytic/recognition region containing residues such as:

- **Ser64** catalytic serine
- **Lys67**
- **Gln120**
- **Tyr150**
- **Asn152**
- **Tyr221**
- **Thr316**
- **Ala318**
- **Gly320**
- Nearby pocket-shaping residues including **Leu119, Leu293, His314, Lys315, Asn346**

PLIP analysis of the experimental cocrystals confirmed ligand contacts in this region. Across 9C81, 9C6P, 9C84, and 9DHL, the crystallographic ligands contact recurring active-site residues including **Ser64, Lys67, Gln120, Tyr150, Asn152, Tyr221, Thr316, Ala318, Gly320**, with hydrophobic contacts often involving **Leu119/Leu293**.

## P2Rank results

### 1L2S original receptor

P2Rank identified two high-confidence equivalent pockets, corresponding to the two AmpC chains:

| Structure | Pocket | Chain | Rank | P2Rank score | Probability | Key residues recovered |
|---|---|---:|---:|---:|---:|---|
| 1L2S | pocket1 | B | 1 | 26.96 | 0.918 | Ser64, Gln120, Tyr150, Asn152, Tyr221, Met265, Glu272, Ser287, Asn289, Leu293, His314, Lys315, Thr316, Ala318, Gly320, Asn346 |
| 1L2S | pocket2 | A | 2 | 20.15 | 0.850 | Ser64, Gln120, Tyr150, Asn152, Tyr221, Met265, Glu272, Ser287, Asn289, Leu293, His314, Lys315, Thr316, Ala318, Asn346 |

These are the expected β-lactamase active-site clefts.

### Cocrystal structures

P2Rank also recovered the active site in the experimental ligand-bound structures.

| Structure | Active-site pocket ranks | Notes |
|---|---|---|
| 9C81 | rank 1 / rank 2 | Active sites on chains A/B recovered with probabilities ~0.83 and ~0.81 |
| 9C6P | rank 1 / rank 3 | Chain B active site recovered as top pocket; chain A active site also detected but lower ranked |
| 9C84 | rank 1 / rank 2 | Strong recovery of both active-site copies; top probability 0.94 |
| 9DHL | rank 1 / rank 2 | Both active-site copies recovered with high probability |

The predicted pockets consistently include the same AmpC catalytic and ligand-recognition region observed in the cocrystal PLIP contacts.

## Independent Pocketeer check on 1L2S

Pocketeer detected multiple cavities. The highest-volume cavity was a larger inter-chain/interface region, but the expected active-site pockets were also recovered:

| Pocketeer pocket | Chain | Score | Center | Active-site residues recovered |
|---:|---|---:|---|---|
| pocket 8 | B | 9.97 | ~[74.5, 5.9, 19.6] | Ser64, Gln120, Tyr150, Met265, Glu272, Ser287, Asn289, Leu293, His314, Lys315, Thr316, Ala318, Asn346, Arg349 |
| pocket 16 | A | 9.05 | ~[27.9, 7.1, 23.1] | Ser64, Gln120, Tyr150, Asn152, Met265, Glu272, Ser287, Asn289, Leu293, His314, Lys315, Thr316, Ala318, Asn346, Arg349 |
| pocket 10 / 1 | A/B subpockets | 5–6 | near active site | Include Ser64, Lys67, Gln120, Asn152, Tyr221, Ala318, Gly320 |

Thus, Pocketeer also identifies the AmpC active-site region, although it splits the catalytic cleft into broader and smaller subpockets.

## Conclusion

Yes — the expected AmpC β-lactamase active site is recovered.

- **P2Rank strongly identifies the active site as the top-ranked or near-top-ranked pocket** in 1L2S and the ligand-bound cocrystal structures.
- The predicted pocket residues overlap well with the experimentally observed ligand-contact residues from PLIP.
- Key active-site residues recovered include **Ser64, Gln120, Tyr150, Asn152, Tyr221, Thr316, Ala318/Gly320-region residues, Lys315, and Asn346**.
- **Lys67** is more clearly observed in PLIP/cocrystal ligand contacts and in Pocketeer subpockets than in every P2Rank top-pocket residue list, but the overall catalytic cleft is correctly localized.

Overall, pocket detection successfully recapitulates the known AmpC ligand-binding/catalytic site used in the docking campaign.