## AmpC follow-up cascade

| Stage | Compounds | Decision |
|---|---:|---|
| Input and molecular profiling | 1,521 | All SMILES parsed; molecular weight, logP, QED and PAINS A/B/C and Brenk alerts recorded. |
| Passed MW ≤500 g/mol, logP ≤5 and **zero** specified alerts | 1,105 | 416 excluded. Failure counts overlap: MW 4, PAINS A 21, PAINS B 87, PAINS C 0, Brenk 323; none exceeded logP 5. |
| Diversity/property representatives | 50 | Selected across five logP bands using Morgan-fingerprint dissimilarity, with QED and polarity considered. The other 1,055 eligible compounds were not assessed further. |
| Predicted ADMET | 50 | Solubility, Caco-2, human intestinal absorption, hepatocyte clearance, hERG, AMES and DILI predictions obtained for all 50. |
| Binding assessment | 10 | Selected on the combined ADMET/property profile and chemical variety; each received a Boltz-2 affinity estimate and three DiffDock poses. |
| Initial nominees → logP ≤3 revisit | **4 → 4** | No initial nominee crosses the tighter limit; **no nomination or ranking change** is justified by that limit alone. |

**Experimental follow-up order:** **Z1444336852, Z4570397173, Z3805639647, Z4702943297**. These are *provisional hits*, not confirmed AmpC inhibitors. Their predicted IC₅₀s are approximately 6.7, 17.8, 11.5 and 12.9 µM, respectively; the order also weighs pose quality and ADMET rather than affinity alone.

| ID | logP | Predicted pIC₅₀ | Pose retained / confidence | Principal reason or reservation |
|---|---:|---:|---|---|
| **Z1444336852** | 0.01 | **5.18** | 1 / −0.71 | Best affinity estimate; Ser64/oxyanion-hole vicinity, no heavy-atom pair <2 Å. Predicted DILI probability 0.60; absorption needs measurement. |
| **Z4570397173** | 1.07 | **4.75** | 1 / **0.34** | Strongest pose-confidence result, plausible Ser64 and Ala318 polar contacts, no <2 Å clash. DILI probability 0.80. |
| **Z3805639647** | **2.94** | **4.94** | 2 / −0.20 | Favorable affinity and relatively low predicted clearance. Pose 1 has a <2 Å contact; retained pose 2 is still borderline at 2.04 Å. Closest nominee to the tighter logP limit. |
| **Z4702943297** | 1.23 | **4.89** | 2 / −0.77 | Solubility and affinity support a provisional test. Pose 1 clashes; pose 2 is preferable. DILI probability 0.81 and an unspecified stereocenter require follow-up. |

The remaining six binding-assessed compounds were not nominated. **Z2755364505** has a competitive predicted pIC₅₀ of 4.94 but poorer clearance/DILI predictions and logP **3.37**: it is additionally *ineligible* on the tighter revisit, not a displaced initial nominee. Z6615026234 and Z3815734949 have weaker affinity estimates; Z4068398520 needs a low-confidence third pose to avoid the <2 Å overlaps in poses 1–2; Z4596186948 has weaker affinity and a short polar contact; Z4462659718 has a plausible pose but the weakest estimate, pIC₅₀ 4.09. Thus the tighter limit removes **one of ten assessed compounds**, but **zero of four nominees**.

### Interpretation and limitations

RDKit supplied the molecular descriptors and four requested alert catalogues. ADMET-AI outputs are predictions: AqSolDB solubility is **log₁₀ mol/L**, Caco-2 is reported as **log permeability (cm/s)**, and hERG/AMES/DILI/HIA values are model probabilities, not assay outcomes. Hepatocyte-clearance values are retained as the model’s *Clearance_Hepatocyte_AZ* output; its experimental units were not established here, so they should not be read as measured clearance. Some predictions across the 50 are negative, underscoring the need for validation.

Boltz-2 used PDB **1L2S** and default sampling/refinement settings. Its reported `binding_affinity` is **log₁₀(IC₅₀/1 µM)**; pIC₅₀ was calculated as `6 − binding_affinity` (higher is stronger). These are uncertain potency estimates, **not** docking energies. DiffDock used a protein-only **chain A extracted from the supplied `receptor.pdb`**, one optimized input conformer per ligand, **3 poses**, 20 time divisions and 18 steps. Its unitless pose-confidence score ranks binding-mode hypotheses; it is **not an affinity or potency score**. All 30 poses were checked for proximity to AmpC active-site residues and heavy-atom receptor overlaps <2 Å. Near contacts establish neither correctly oriented hydrogen bonds nor binding. PoseBusters passed molecule-only geometry checks on selected poses, but returned `config: mol` even when dock validation was requested; **receptor-conditioned PoseBusters validation was not obtained**. Protonation, stereochemistry, crystallographic waters and pose relaxation remain material gaps.

**Supporting files in the workspace:** [`ampc_full_cascade_1521.csv`](ampc_full_cascade_1521.csv) records compound-level filters and progression; [`ampc_representatives_admet_50.csv`](ampc_representatives_admet_50.csv) retains all 50 ADMET profiles; [`ampc_binding_and_nominations_10.csv`](ampc_binding_and_nominations_10.csv) retains affinity, decisions and selected structure paths; and [`ampc_pose_assessment_30.csv`](ampc_pose_assessment_30.csv) records all assessed pose paths, contacts and clashes. The generated SDF poses and Boltz-2 complex structures remain alongside those files.