## AmpC pose assessment

I docked all 20 compounds with **DiffDock** against chain A of `receptor.pdb`, after removing the crystallographic ligand and waters. I examined **three poses per compound**. The scores below are DiffDock *position-confidence* scores in rank order: higher is more favorable **as a pose prediction**. They are unitless—not docking energies (kcal/mol), binding affinities, or potency estimates.

The “short contacts” column gives the number of ligand–receptor heavy-atom pairs **<2.2 Å** in poses 1/2/3. It is a conservative clash flag, not a full energetic assessment. Contacts listed describe the indicated preferred pose; proximity alone does not establish a hydrogen bond.

| Compound ID | Confidence, poses 1/2/3 | Short contacts, 1/2/3 | Preferred pose; key contacts and quality finding |
|---|---:|---:|---|
| Z6615179000 | −1.241 / −2.346 / −2.593 | 1/1/6 | **1:** Ser64, Ala318, Tyr221; weaker confidence and a short contact. |
| Z2940604667 | −0.108 / −0.137 / −1.579 | 0/0/4 | **2:** Ser64, Ala318, Lys67; no flagged clash in the two leading poses. |
| Z6615022370 | −0.046 / −0.066 / −0.864 | 0/1/0 | **1:** Ser64, Ala318, Lys67; good site placement, though some polar separations are tight. |
| Z6615022372 | −0.435 / −1.059 / −1.111 | 2/8/6 | **1:** Ser64, Ala318, Asn152; **all three poses have short contacts**. |
| Z6615022373 | −0.152 / −0.244 / −0.352 | 1/0/1 | **2:** Ser64, Ala318, Asn152; avoids the pose-1 internal-clash failure. |
| Z6615022375 | **+0.282** / −0.143 / −1.526 | 0/0/8 | **1:** carboxyl group near Ser64/Ala318; sulfonyl group near Asn152. Strongest combined confidence and geometry evidence. |
| Z6615019960 | −0.005 / −0.167 / −0.175 | 1/1/0 | **3:** Ser64, Ala318, Asn152/Lys67; cleaner receptor geometry than the higher-ranked poses. |
| Z6615022384 | −0.257 / −0.576 / −1.816 | 1/1/0 | **2:** Ala318, Asn152, Tyr150; one short contact. Pose 3 lies away from Ser64. |
| Z6615022388 | −0.442 / −0.445 / −1.786 | 0/1/2 | **2:** Ser64, Tyr150, Ala318; pose 1 fails an internal-clash check, while pose 2 retains a receptor short contact. |
| Z6615022393 | +0.104 / −0.207 / −1.155 | 1/3/1 | **1:** Ala318 and Lys67 near polar groups, but a sulfonyl O–Ser64 OG separation of **2.02 Å** needs resolution. |
| Z6615022396 | −0.144 / −0.266 / −2.179 | 1/1/7 | **1:** Ser64, Ala318, Asn152; fails an internal-clash check. |
| Z6615022408 | −0.852 / −1.089 / −1.339 | 3/0/2 | **2:** Ser64 and Ala318; cleaner than pose 1, but all confidence scores are relatively low. |
| Z6615022433 | −0.150 / −0.186 / −0.358 | 2/0/3 | **2:** Ser64, Ala318, Asn152; the clash-free alternative is preferable to pose 1. |
| Z6615022422 | −0.253 / −0.582 / −1.950 | 1/1/4 | **1:** Ser64, Ala318, Asn152/Lys67; one short contact. |
| Z6615022436 | −0.196 / −2.106 / −3.509 | 0/4/4 | **1:** Ser64, Ala318, Asn152; alternatives score poorly and occupy other regions. |
| Z6615022442 | −0.479 / −1.031 / −1.116 | 1/1/2 | **1:** Ser64, Ala318, Asn152; short contacts persist across poses. |
| Z2940321940 | −0.103 / −0.250 / −0.623 | 0/3/4 | **1:** Ser64, Ala318, Asn152/Lys67; leading pose has no flagged receptor clash. |
| Z6615022459 | −0.484 / −1.298 / −2.368 | 0/0/4 | **1:** Ala318 and Ser64; no flagged clash, but less favorable confidence. |
| Z6615022462 | −0.201 / −0.616 / −3.125 | 1/3/0 | **1:** Ser64, Ala318, Lys67; pose 3 is away from the active site. |
| Z6615022471 | +0.039 / −1.438 / −3.628 | 0/1/1 | **1:** Ser64, Ala318, Asn152; **fails an internal-clash check** despite its favorable confidence score. Later poses are away from Ser64. |

**Recurring pattern.** Most preferred poses put the shared sulfonamide/polar scaffold by **Ser64 and the Ala318 backbone**, often with proximity to **Lys67 or Asn152**. This is a coherent active-site hypothesis across the batch, but several apparent polar contacts are unusually short; hydrogen placement, protonation, and receptor relaxation would be needed before assigning hydrogen-bond networks.

**Validation scope and failures.** Molecule-geometry checks passed for the preferred poses except **Z6615022396** and **Z6615022471**; the *first* poses of **Z6615022373** and **Z6615022388** also failed the internal-steric-clash check, so their second poses are shown. The validation tool returned **molecule-only** results despite a dock-mode request. Receptor clashes were therefore assessed separately from heavy-atom distances; a molecule-only pass must **not** be read as a receptor-clash pass. Off-site alternatives and the clash counts above are additional failed or qualified assessments.

**Up to five compounds to prioritize for pose follow-up:** **Z6615022375, Z6615019960, Z2940321940, Z6615022370, and Z2940604667.** This selection weighs active-site contact patterns and geometry alongside confidence, rather than treating the confidence score as an affinity ranking.