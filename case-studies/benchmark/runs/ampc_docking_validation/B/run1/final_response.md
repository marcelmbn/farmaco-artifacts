## AmpC predicted poses

I docked all 20 CSV compounds with DiffDock against chain A of `receptor.pdb`, after removing the crystallographic ligand and waters. I examined **three poses per compound**. The three numbers below are DiffDock *position-confidence scores* for poses 1–3, in model-ranked order; higher is more confident. They are **unitless scores, not probabilities, docking energies (kcal/mol), or affinity estimates**.

For each pose I checked whether it occupied the Ser64 active site and counted ligand–receptor heavy-atom pairs closer than **2.0 Å**. “Contacts” in the table are nearby residues, not automatically validated hydrogen bonds. PoseBusters checked molecular geometry on every pose 1 and selected alternatives, but the tool returned **molecule-only** checks even when receptor-conditioned checking was requested; receptor clashes were therefore assessed separately.

| Compound ID | Scores, poses 1 / 2 / 3 | <2.0 Å pairs, poses 1 / 2 / 3 | Most useful pose and assessment |
|---|---:|---:|---|
| Z6615179000 | −0.32 / −0.57 / −0.58 | 1 / 1 / 3 | P1: Ser64, Lys67, Asn152, Ala318 vicinity; one short contact. |
| Z2940604667 | −0.25 / −0.26 / −0.76 | 0 / 0 / 4 | **P1:** coherent Ser64/Asn152/Ala318 contacts; P2 supports the same site. P3 clashes. |
| Z6615022370 | +0.22 / −0.27 / −3.43 | 0 / 1 / 0 | **P1:** carboxylate near Ser64/Ala318 and Lys67; Asn152 interaction is unusually short. P3 is off-site. |
| Z6615022372 | +0.03 / −0.11 / −1.06 | 0 / 0 / 0 | **P1:** sulfonamide-region contacts with Ser64, Ala318, Lys67 and Asn152; P2 supports the site. P3 is off-site. |
| Z6615022373 | +0.38 / −0.15 / −1.12 | 1 / 0 / 1 | P2 avoids P1’s short contact; carboxylate near Ser64/Ala318 and Asn152. |
| Z6615022375 | +0.36 / +0.13 / −1.17 | 1 / 0 / 1 | **P2:** clash-free alternative with Ser64, Lys67 and Ala318 polar contacts. |
| Z6615019960 | −0.17 / −0.28 / −1.83 | 1 / 1 / 6 | P1 reaches Ser64/Ala318 and Ser212, but its Cl–Leu293 contact is 1.8 Å; P3 clashes extensively. |
| Z6615022384 | −0.48 / −0.54 / −0.56 | 1 / 1 / 0 | P3 avoids short contacts; near Ser64, Asn152, Lys67 and Gly320. |
| Z6615022388 | −0.27 / −0.38 / −0.38 | 0 / 0 / 0 | P2 contacts the active site, but P1 and P3 **fail molecule-only internal-clash and internal-energy checks**; P2 has several close 2.0–2.5 Å receptor contacts. |
| Z6615022393 | −0.47 / −0.66 / −1.53 | 2 / 1 / 0 | P3 avoids the severe Ser64-region overlaps in P1/P2, but has weaker site coverage. |
| Z6615022396 | −1.06 / −1.63 / −3.44 | 2 / 1 / 1 | Weak evidence: all three have short contacts; P2 places a carbon 1.9 Å from Ala318 O. |
| Z6615022408 | −0.34 / −0.67 / −1.06 | 1 / 0 / 1 | P2 avoids P1’s overlap; near Ser64, Asn152 and Ala318. |
| Z6615022433 | −0.02 / −0.20 / −0.43 | 3 / 0 / 1 | P2 avoids P1’s substantial overlaps; near Ser64/Ala318 and Gly320. |
| Z6615022422 | −0.26 / −0.29 / −2.93 | 0 / 0 / 0 | P1/P2 occupy the active site near Lys67 and Ala318; P3 is off-site. |
| Z6615022436 | −1.29 / −1.33 / −3.00 | 0 / 1 / 0 | P1 is near Ala318/Asn152 but has low confidence; P3 is off-site. |
| Z6615022442 | −0.70 / −0.84 / −1.82 | 1 / 1 / 3 | P1 has a 1.7 Å ligand O–Ser64 OG overlap; alternatives also clash. |
| Z2940321940 | +0.11 / −0.07 / −0.22 | 0 / 0 / 0 | **P1:** reproducible, clash-free active-site placement across all three poses. |
| Z6615022459 | −0.56 / −0.94 / −0.96 | 0 / 1 / 0 | P1 near Ser64/Ala318 and Asn152, but less confident than leading poses. |
| Z6615022462 | −0.29 / −1.75 / −2.11 | 0 / 0 / 0 | P1 near Ser64, Lys67, Asn152 and Ala318; P2/P3 are off-site. |
| Z6615022471 | −0.54 / −0.95 / −3.16 | 1 / 0 / 2 | P2 avoids P1’s overlap, but makes fewer compelling polar contacts; P3 is off-site. |

The recurring active-site hypothesis puts ligand oxygen atoms toward the **Ser64/Ala318 backbone region**, with other polar groups near **Lys67 and Asn152**; aromatic or halogenated portions extend toward **Tyr221/Thr316**. Spatial proximity alone does not establish a hydrogen bond, and removing waters precludes assessment of water-mediated binding.

**Up to five strongest pose-evidence candidates:** **Z2940321940, Z6615022372, Z2940604667, Z6615022375 and Z6615022370.** Interaction analysis of their indicated poses supports Ser64/Ala318 hydrogen-bond patterns. It additionally identifies Tyr221 aromatic stacking for **Z2940321940** and possible Cl–Thr316 halogen contacts for **Z2940604667**. **Z6615022370** remains qualified by a very short predicted Asn152 donor–acceptor distance (2.17 Å). These selections prioritize interpretable, largely clash-free poses and supporting alternatives—not predicted potency.