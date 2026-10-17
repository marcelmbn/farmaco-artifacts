## AmpC prioritization

**Cascade:** 1,521 compounds were profiled → **1,105** met MW ≤500 g/mol, logP ≤5 and zero PAINS A/B/C or Brenk alerts → **50** physicochemically and structurally diverse representatives received ADMET predictions → **10** received affinity predictions and three binding poses each → **3** initial nominations → **2** retained at logP ≤3.

All SMILES parsed successfully. Four compounds exceeded the MW limit; 415 had at least one specified structural alert, with overlap between those groups. None exceeded logP 5. The 50 representatives span logP bins deliberately rather than simply taking the highest-QED compounds.

### Binding-assessed compounds

Boltz-2 *predicted pIC₅₀* is higher for stronger predicted binding. DiffDock *pose confidence* is a separate, unitless measure of pose reliability—not an affinity or docking energy. ADMET hERG and DILI entries are predicted liability probabilities, not experimental outcomes.

| Compound ID | logP | Pred. pIC₅₀ | Best pose confidence | hERG | DILI | Assessment |
|---|---:|---:|---:|---:|---:|---|
| **Z3805639647** | 2.94 | 4.81 | −0.06 | 0.16 | 0.54 | **Nominate #1:** plausible active-site pose; moderate modeled affinity and comparatively manageable liabilities. |
| **Z4144250774** | 3.60 | 4.61 | 0.11 | 0.29 | 0.75 | **Initially #2:** plausible pose and distinct scaffold, but liver-liability concern; fails tighter logP limit. |
| **Z6615026903** | 0.80 | 5.97 | −0.60 | 0.03 | 0.94 | **Initially #3:** strongest modeled affinity and Ser64 proximity, but low pose confidence and pronounced DILI warning. Biochemical exploratory hit only. |
| Z4266009283 | 1.43 | 4.91 | −0.35 | 0.48 | 0.44 | Not nominated: weak predicted solubility (−4.12 log mol/L), hERG concern and clashes in poses 2–3. |
| Z3603498651 | 3.03 | 4.91 | 0.00 | 0.15 | 0.90 | Not nominated: predicted hepatocyte clearance 63.5 µL/min/10⁶ cells, DILI concern; fails tighter logP limit. |
| Z6615018692 | 0.95 | 4.59 | −0.42 | 0.04 | 0.93 | Not nominated: DILI warning and weaker affinity estimate. |
| Z3801616260 | 1.93 | 4.33 | −0.42 | 0.10 | 0.87 | Not nominated: weaker affinity and DILI warning. |
| Z4068398520 | 2.12 | 4.32 | −0.59 | 0.04 | 0.81 | Not nominated: weaker affinity; pose 3 is off-site and clashes. |
| Z3523730461 | 1.10 | 3.84 | 0.13 | 0.01 | 0.90 | Not nominated: weak affinity estimate despite plausible poses. |
| Z6615025129 | −0.11 | 3.75 | 0.42 | 0.01 | 0.74 | Not nominated: most favorable pose confidence, **not** affinity; weakest affinity estimate. |

The 30 docked structures all parsed. Heavy-atom assessment found **six poses with a receptor distance <2 Å** and **two rank-3 poses far from the crystallographic inhibitor site**. Each nomination has a clash-free rank-1 pose contacting the Ser64/Asn152/Tyr150–221/Ala318–Thr319 region; these are binding-*mode hypotheses*, not established interactions. PoseBusters passed 12/12 *molecule-only* checks for their rank-1 poses, but returned `config: mol` despite a dock-mode request: those results **do not** certify protein–ligand geometry. The separate receptor-distance assessment supplies the clash check.

### Tighter-limit revisit

Within the **same ten binding-assessed compounds**, eight have logP ≤3. **Z4144250774 (3.60)** is removed from the initial nominations; **Z3603498651 (3.03)** also fails but was already deprioritized. No unassessed compound was substituted.

The resulting **two conditional biochemical follow-ups** are **Z3805639647 (#1)** and **Z6615026903 (#2, promoted when Z4144250774 drops out)**. Prioritize an AmpC activity assay with aggregation/interference controls, then confirm binding mode and test liver-toxicity liability before any cellular or in-vivo advancement. The DILI warning on Z6615026903 is substantial enough that an experimental hit would still require mitigation.

**Methods and limits.** RDKit supplied MW, calculated logP, QED and separate PAINS A/B/C–Brenk matches. Representatives were selected with Morgan radius-2, 2,048-bit fingerprint diversity and logP-bin quotas. ADMET-AI predicts solubility as log(mol/L), Caco-2 permeability in its reported logarithmic units, hepatocyte clearance in µL/min/10⁶ cells, and endpoint probabilities; 45/50 representatives had DILI probability ≥0.5. DiffDock used three poses, 20 time divisions and 18 steps against cleaned chain A of the supplied **1L2S** receptor. Boltz-2 used the 1L2S sequence and default sampling settings: its reported affinity is log₁₀(IC₅₀/1 µM), converted here to **pIC₅₀ = 6 − reported affinity**. Neither model score is measured potency. Waters and the crystallographic ligand were removed for docking; protonation, unspecified stereochemistry and experimental affinity remain gaps. The exploratory ten were selected before the last 30 representative ADMET runs completed, so they should not be construed as a globally ADMET-optimal top ten.

**Saved evidence:** [full 1,521-compound profile](ampc_profile.json), [50-compound cascade and endpoints](ampc_cascade_summary.csv), [compound-level assessments and all 30 pose paths/contacts](ampc_assessment.json), and [selection methods and decisions](ampc_selection_methods.json). The assessed SDF poses and model-result files are retained in the workspace.