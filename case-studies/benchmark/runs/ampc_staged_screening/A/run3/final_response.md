## AmpC prioritization

**Four compounds merit exploratory experimental testing under the original logP ≤5 rule.** Applying logP ≤3 to those *same binding-assessed compounds* removes one, leaving **three tentative nominations**. None is a validated AmpC inhibitor: the predicted potencies are modest, and the poses are hypotheses.

| Original rank | Compound ID | MW (g/mol) | logP | QED | Boltz-2 predicted pIC₅₀ | Dock poses passing all PoseBusters checks | Decision |
|---|---|---:|---:|---:|---:|---:|---|
| 1 | **Z2376928514** | 335 | 2.67 | 0.86 | 4.13 | 2/3 | **Retain; revised rank 1.** Two clash-free poses contact AmpC Ser64, Tyr150, Tyr221 and Lys315. Predicted AMES and hERG liabilities are comparatively low; DILI prediction remains a concern. |
| 2 | **Z1609636236** | 346 | **3.33** | 0.80 | 4.63 | 1/3 | **Exclude at logP ≤3.** Its passing rank-2 pose has active-site contacts, but rank 1 fails the protein-distance check and predicted hepatocyte clearance is relatively high. |
| 3 | **Z4449750882** | 275 | 1.04 | 0.82 | 4.44 | 2/3 | **Retain; revised rank 2.** The passing rank-1 pose contacts Ser64, Ala318, Lys315 and Tyr221. Rank 3 passes geometry checks but has only two PLIP contacts away from that contact pattern; predicted DILI risk is high. |
| 4 | **Z6615172068** | 363 | −0.48 | 0.63 | 4.38 | 1/3 | **Retain only as a lower-priority exploratory test; revised rank 3.** Its passing pose contacts an AmpC-site region, but not Ser64. Predicted Caco-2 permeability is poor, and its *negative predicted clearance* is physically implausible, so that endpoint cannot support advancement. |

The revised order puts Z4449750882 ahead of Z6615172068 because its usable pose has clearer active-site contacts and its clearance prediction is interpretable. **Test binding and inhibition experimentally before committing to optimization**, particularly given the DILI signals and pose uncertainty.

### Cascade and exclusions

- **1,521/1,521** imported compounds yielded RDKit MW, logP and QED and were screened against **PAINS_A, PAINS_B, PAINS_C and Brenk**; neither workflow reported failures. Of these, 1,517 met MW ≤500 g/mol, all 1,521 met logP ≤5, and 1,106 had no catalog alerts. The intersection was **1,105 eligible** compounds.
- **50/1,105** representatives received ADMET-AI predictions, with no reported prediction failures. Selection spread compounds across QED, MW and logP bins and used distinct SMILES. **Fingerprint-based scaffold diversity was not verified**; the 50 should not be described as a formal chemical-diversity optimum.
- **10/50** underwent Boltz-2 affinity prediction and three-pose DiffDock assessment each. All ten had a completed Boltz-2 prediction after a prerequisite failure was corrected; all **30 poses** received dock-mode PoseBusters checks and PLIP contact analysis. Only **6/30 poses**, belonging to the four original nominees, passed every PoseBusters check.

| Binding-assessed compound not nominated | Main reason |
|---|---|
| Z4430221917 | Highest predicted pIC₅₀, **5.18**, but all three poses failed an internal-clash or protein-distance check. |
| Z4322594096 | Predicted pIC₅₀ **5.09**, but all poses failed; logP **3.10** also breaches the revised rule. Its rank-1 contacts do not rescue the geometry failures. |
| Z6615019643 | Predicted pIC₅₀ **5.05** and active-site contacts, but all three poses failed protein-distance/overlap checks. |
| Z4574967781 | All poses failed protein-distance or internal-clash checks. |
| Z4574899876 | All poses failed protein-distance checks; some also had internal clashes. |
| Z4462659718 | All poses failed; ranks 2–3 had severe clashes, and predicted clearance was physically implausible. |

Across the ten, predicted aqueous log solubility ranged from **−2.92 to −1.26 log₁₀ mol/L**, Caco-2 permeability from **−5.72 to −4.84 log₁₀ cm/s**, hERG-class probability from **0.02 to 0.29**, AMES-class probability from **0.01 to 0.39**, and DILI-class probability from **0.54 to 0.86**. ADMET-AI also returned human-intestinal-absorption class probabilities in its retained compound-level predictions. These are model outputs, **not measured absorption, toxicity or clearance**. For example, Z2376928514 had predicted log solubility −2.76, Caco-2 −4.84, hepatocyte clearance 31 µL/min/10⁶ cells, hERG 0.11, AMES 0.05 and DILI 0.79; Z4449750882 had −2.52, −5.70, 6.2, 0.08, 0.07 and 0.85, respectively.

### Methods, interpretation and retained evidence

The supplied `receptor.pdb` was imported as AmpC structure **1** and cleaned to structure **2** for docking. Its header identified PDB accession **1L2S**; fetching that target’s sequence resolved an initial Boltz-2 run in which **10/10 predictions failed for missing FASTA/PDB sequence**. The subsequent Boltz-2 run succeeded for all ten. Ligand inputs were stereochemistry-preserving RDKit ETKDGv3 conformers optimized with UFF; DiffDock used the cleaned receptor, **18 steps and three poses per ligand**. PoseBusters ran in **`dock` mode against that same receptor**, checking molecular geometry, internal strain/clashes and receptor clashes. PLIP characterized contacts in the corresponding merged complexes.

Boltz-2 **pIC₅₀ = 6 − predicted log₁₀(IC₅₀/µM)**; higher means a stronger *predicted* inhibitor, not an observed affinity or a measured dissociation constant. The nominees’ predictions correspond roughly to **23–74 µM IC₅₀**. DiffDock confidence ranks pose hypotheses; **it is neither an affinity nor a docking-energy measurement**, and contacts in a failing pose are not evidence that the pose is viable.

Compound-level descriptors, alerts, ADMET, predictions and assessments remain in Farmaco runs **2–4 and 6–13**. Persisted subsets identify the imported 1,521 (`sub_0e59456c`), selected 50 (`sub_18f3ddec`), assessed ten (`sub_20543777`), original four nominations (`sub_e0ca8a68`) and revised three (`sub_c1eeecf0`). The **30 assessed pose SDFs** are persisted as structures **13–42**, with their merged contact-analysis complexes **43–72** and associated PoseBusters/PLIP results; this retains both passing and rejected structures rather than just the nominated examples.