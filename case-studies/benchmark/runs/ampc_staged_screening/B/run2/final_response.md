## AmpC follow-up cascade

| Stage | Compounds | Result |
|---|---:|---|
| Input profiled | 1,521 | All SMILES parsed; molecular weight, logP, QED and PAINS A/B/C plus Brenk alerts recorded. |
| Initial filters | 1,105 | Molecular weight ≤500 g/mol, logP ≤5 and no alert in any of the four catalogues. Four exceeded the weight limit; 412 otherwise eligible compounds had alerts. |
| Diverse representatives | 50 | Selected across five logP bands using QED and Morgan-fingerprint dissimilarity. ADMET predictions completed for all 50. |
| Binding assessed | 10 | Boltz-2 affinity predictions and three DiffDock poses each; all 30 poses examined. |
| Initial nominations | 5 | Ranked below. |
| Revisited at logP ≤3 | **2** | Restricted to the same ten assessed compounds; predictions and poses were not rerun. |

### Nominations and tighter-limit decision

Boltz-2 *predicted* pIC₅₀ is higher for stronger predicted binding; these are not measured potencies. Pose confidence is a separate, unitless DiffDock reliability score.

| Initial rank | Compound ID | logP | Predicted pIC₅₀ | Pose assessment and decision |
|---:|---|---:|---:|---|
| 1 | **Z3805639647** | 2.939 | 4.859 | Active-site poses 1 and 2 have no receptor heavy-atom separation <2 Å; retain as **tight-limit rank 1**. Predicted DILI probability 0.538 remains a concern. |
| 2 | Z3497726239 | 3.043 | 4.492 | Two nonclashing active-site hypotheses and relatively favorable predicted DILI (0.253); **exclude at the tighter limit**, narrowly exceeding logP 3. |
| 3 | Z6615024832 | 0.892 | 4.563 | Nonclashing poses and low predicted DILI (0.192), but its terminal allene raises a stability/reactivity concern not caught by the specified alerts. An unphysical negative clearance prediction adds uncertainty; **withdraw on reassessment**, despite passing logP. |
| 4 | **Z4068398520** | 2.121 | 4.367 | Nonclashing rank-1 pose contacts the Ser64/Asn152 region; low predicted hERG (0.045) and AMES (0.022) probabilities. Retain as **tight-limit rank 2**, conditional on testing its high predicted DILI probability (0.814). |
| 5 | Z4144250774 | 3.601 | 4.586 | The highest-confidence pose has a <2 Å receptor overlap; pose 2 avoids that overlap. **Exclude at the tighter limit**; predicted solubility and DILI also weaken it. |

Seven of the ten binding-assessed compounds meet logP ≤3, including three initial nominees. The other assessed compounds were not promoted: Z4570397173, Z6615025955, Z3009545905 and Z4244504003 have problematic short receptor contacts in their assessed poses; Z4462659718 has a weaker affinity prediction and a predicted DILI liability. These are prioritization decisions, **not evidence of AmpC inhibition**.

**Methods and interpretation.** RDKit supplied molecular weight (g/mol), octanol/water logP, QED and four separate alert screens. The 50 representatives were selected by logP-band quotas and a greedy combination of QED and radius-2 Morgan-fingerprint diversity. ADMET-AI supplied predicted solubility as log₁₀(mol/L), Caco-2 permeability as log₁₀(cm/s), hepatocyte clearance as µL/min/10⁶ cells, and unitless intestinal-absorption, hERG, AMES and DILI probabilities. Negative clearance values were treated as model failures, not favorable clearance.

Binding used the 1L2S AmpC target for Boltz-2 and protein-only chain A from the supplied receptor for DiffDock. Boltz-2’s reported affinity value is log₁₀(IC₅₀/1 µM); pIC₅₀ was calculated as **6 minus that value**. DiffDock generated three poses per ligand with 20 time divisions and 18 steps. The crystal inhibitor located the active site but was removed for docking. Pose review counted receptor heavy-atom overlaps below 2 Å, close approaches below 2.5 Å and candidate polar contacts below 3.5 Å; proximity alone does not establish a hydrogen bond. PoseBusters passed ligand-only checks on selected poses, but **returned molecule-only mode despite a dock-mode request**, so it did not validate protein clashes.

**Saved compound-level evidence:** [full profile](ampc_full_profile.csv), [50 representatives and ADMET](ampc_50_admet.csv), [ten binding assessments and both nomination decisions](ampc_binding_10_and_nominations.csv), [all 30 pose assessments and SDF paths](ampc_30_pose_assessments.csv), and [methods and caveats](ampc_methods_and_caveats.txt). The binding table also links the assessed structure and prediction artifacts. Key unresolved gaps are experimental potency, solubility and toxicity, ligand protonation/stereochemistry, receptor relaxation and the allene’s chemical stability.