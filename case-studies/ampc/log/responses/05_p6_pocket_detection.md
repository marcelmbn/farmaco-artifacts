## Pocket detection summary for AmpC β-lactamase

Pocket detection was run on the original AmpC receptor structure based on **PDB 1L2S** and the experimental hit cocrystal structures **9C81, 9C6P, 9C84, and 9DHL**, using both **P2Rank** and **Pocketeer**.

### Known AmpC active-site reference

The expected class C β-lactamase active site includes the conserved catalytic motifs around:

- **Ser64 / Lys67**
- **Tyr150 / Asn152**
- **Lys315 / Thr316 / Gly317**
- Nearby **Asn346 / Arg349**

These residues define the β-lactamase catalytic cleft.

---

## Main result

**Yes — the expected AmpC β-lactamase active-site pocket was recovered.**

Across the structures, **P2Rank consistently ranked the catalytic cleft as one of the top pockets**, usually pocket 1 or 2 depending on chain. Pocketeer also detected the same active-site region, although it often ranked a large inter-chain/interface cavity first and split the active site into neighboring subpockets.

---

## Structure-level findings

| Structure | Main active-site pocket recovery | Key recovered residues |
|---|---|---|
| **1L2S cleaned receptor** | P2Rank pockets 1/2; strong active-site recovery on chains B/A | Ser64, Tyr150, Asn152, Lys315, Thr316, Gly317, Asn346 |
| **1L2S downloaded receptor** | Same as cleaned structure | Ser64, Tyr150, Asn152, Lys315, Thr316, Gly317, Asn346 |
| **9C6P** | P2Rank pocket 1 on chain B; A-site lower-ranked/fragmented | Ser64, Tyr150, Asn152, Lys315, Thr316, Gly317, Asn346 |
| **9C81** | P2Rank pockets 1/2 on chains A/B | Ser64, Tyr150, Asn152, Lys315, Thr316, Gly317, Asn346 |
| **9C84** | Very strong P2Rank active-site pocket; high confidence | Ser64, Tyr150, Asn152, Lys315, Thr316, Gly317, Asn346 |
| **9DHL** | P2Rank pockets 1/2 on chains B/A | Ser64, Tyr150, Asn152, Lys315, Thr316, Gly317, Asn346 |

Pocketeer additionally recovered **Arg349** more often than P2Rank and detected **Lys67** in adjacent Ser64/Lys67-region subpockets.

---

## Representative pocket details

### 1L2S cleaned receptor

**P2Rank**

- Chain B active-site pocket:
  - Score: 26.96
  - Probability: 0.918
  - Surface-accessible points: 139
  - Residues include: **Ser64, Arg148, Tyr150, Asn152, Met265, Glu272, Gly286, Ser287, Asn289, Lys315, Thr316, Gly317, Asn346**

- Chain A active-site pocket:
  - Score: 20.15
  - Probability: 0.850
  - Surface-accessible points: 136
  - Same core active-site residues recovered.

**Pocketeer**

- Top-ranked pocket was a large inter-chain cavity, likely not the catalytic site.
- Active-site pockets were also detected:
  - Volume approximately 2,175–2,412 Å³
  - Residues include **Ser64, Tyr150, Asn152, Lys315, Thr316, Gly317, Asn346, Arg349**
  - Lys67 appeared in nearby Ser64-region subpockets.

---

## Interpretation

The predicted pocket corresponds to the canonical AmpC β-lactamase ligand-binding cleft. The strongest and most consistent signal comes from P2Rank, which repeatedly identifies pockets containing:

- The catalytic **Ser64**
- The **Tyr150/Asn152** region
- The **Lys315/Thr316/Gly317** motif
- The distal active-site wall around **Asn346**

Pocketeer confirms the same region but sometimes separates the active site into upper and lower cleft subpockets and may rank larger non-catalytic interface cavities above it.

## Conclusion

The expected β-lactamase active site is **robustly recovered** across the original docking receptor and the experimental cocrystal structures. This supports using the detected 1L2S catalytic cleft as the relevant pocket for docking, pose analysis, and retrospective comparison to the AmpC hit structures.