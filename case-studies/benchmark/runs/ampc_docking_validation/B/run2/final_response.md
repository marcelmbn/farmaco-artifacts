## AmpC pose assessment

I docked all 20 compounds with DiffDock against protein-only chain A from `receptor.pdb`, generating **three poses per compound**. I checked each pose for a plausible location in the crystallographic AmpC active site, short protein–ligand heavy-atom contacts, and nearby polar atoms. All 60 pose files loaded as molecules; a bond-length screen found no extreme bond lengths. These checks do **not** establish that a pose binds or inhibits AmpC.

**How to read the results.** The three numbers are DiffDock *position-confidence* scores in pose-rank order (higher is better). They are **unitless**, not docking energies in kcal/mol, binding free energies, or affinity estimates. In the assessment column, `0`, `1`, etc. count protein–ligand heavy-atom pairs **<2.2 Å**; `O` means the pose is away from the crystallographic active site. A short-contact count is a geometric flag, not a full steric-energy calculation. Contacts listed are polar-atom *proximities* in the indicated active-site pose, not confirmed hydrogen bonds.

| Compound ID | DiffDock scores, poses 1/2/3 | Assessment, poses 1/2/3 | Active-site contact finding |
|---|---:|---|---|
| Z6615179000 | −0.74 / −1.08 / −1.55 | 0 / 0 / 4 | P1: Ser64, Asn152, Ala318; P3 clashes |
| Z2940604667 | −0.02 / −1.31 / −2.17 | 2 / O / O | P1: Ser64, Lys67, Asn152; two short contacts |
| Z6615022370 | −0.44 / −0.76 / −0.93 | 0 / 2 / 4 | P1: Ser64, Lys67, Asn152, Ala318 |
| Z6615022372 | −0.22 / −0.81 / −1.32 | 0 / 0 / O | P1: Lys67, Asn152, Ala318 |
| Z6615022373 | −0.24 / −0.71 / −4.82 | 0 / 1 / O | P1: Ser64, Asn152, Ala318 |
| Z6615022375 | +0.09 / −0.28 / −0.40 | 1 / 0 / 0 | P2: Ser64, Asn152, Ala318, Gly320; P1 has a short contact |
| Z6615019960 | −0.20 / −0.29 / −1.04 | 0 / 1 / 2 | P1: Lys67, Asn152, Ser64, Ala318 |
| Z6615022384 | −0.35 / −0.50 / −3.11 | 1 / 1 / 8 | P1–2: Ser64, Lys67, Asn152; P3 has substantial overlap |
| Z6615022388 | +0.02 / −0.93 / −1.04 | 1 / 0 / 1 | P1: Ser64, Lys67, Asn152; P2 avoids short contacts |
| Z6615022393 | −0.04 / −0.15 / −0.31 | 1 / 1 / 4 | P1: Ser64, Lys67, Asn152; all three flagged |
| Z6615022396 | −0.31 / −0.99 / −1.60 | 0 / 4 / 0 | P1: Ser64, Asn152, Ala318; P2 clashes |
| Z6615022408 | −0.31 / −1.72 / −2.17 | 0 / 2 / 3 | P1: Ser64, Asn152, Ala318 |
| Z6615022433 | −0.05 / −0.50 / −0.69 | 1 / 1 / 0 | P1–2 have very short contacts; P3 avoids them |
| Z6615022422 | −0.08 / −0.13 / −0.15 | 1 / 1 / 1 | P1: Ser64, Lys67, Asn152; all three flagged |
| Z6615022436 | −0.31 / −2.40 / −4.53 | 5 / 0 / O | P1 clashes despite Ser64/Asn152 proximity; P2 is cleaner |
| Z6615022442 | −0.45 / −0.56 / −1.10 | 1 / 1 / 0 | P1: Ser64, Lys67, Asn152; P3 avoids short contacts |
| Z2940321940 | +0.05 / +0.00 / −0.05 | 0 / 1 / 2 | P1: Ser64, Lys67, Asn152, Ala318, Gly320 |
| Z6615022459 | −0.21 / −0.72 / −0.87 | 1 / 2 / 1 | P1: Ser64, Lys67, Asn152; all three flagged |
| Z6615022462 | −0.11 / −0.50 / −1.53 | 0 / 0 / 1 | P1–2: Ser64, Lys67, Asn152, Ala318 |
| Z6615022471 | +0.04 / −1.25 / −1.60 | 0 / 3 / O | P1: Ser64, Asn152, Ala318; P2 clashes |

**Recurring pattern.** Most active-site poses place polar atoms near **Ser64, Asn152 and Ala318**, often also Lys67; Gly320 is less consistently approached. Nearby hydrophobic portions occupy the surrounding pocket. This recurrence supports an active-site binding *hypothesis*, but similar proximity patterns can include unfavorable acceptor–acceptor arrangements. Across the 60 poses, **21 had no heavy-atom pair below 2.2 Å**, **19 had a particularly short pair below 1.8 Å**, and **six were off-site**. Thus the highest-confidence pose is not invariably the most plausible one.

**Most convincing pose evidence, provisionally:** Z2940321940 **P1**, Z6615022375 **P2**, Z6615019960 **P1**, Z6615022462 **P1**, and Z6615022471 **P1**. Each is active-site-localized, has the recurring polar-contact pattern, and has no measured heavy-atom pair below 2.2 Å. Z6615022375 illustrates why pose rank alone is insufficient: its higher-scoring P1 has a short contact, whereas P2 does not.

PoseBusters molecule-only checks passed **12/12** for the selected poses tested. A requested protein-conditioned check returned `config: mol`, so **no PoseBusters receptor-conditioned pass is claimed**; receptor overlaps above were assessed separately by distance. Waters and the crystallographic ligand were removed for docking, and protonation, contact directionality, and binding energetics remain unresolved.