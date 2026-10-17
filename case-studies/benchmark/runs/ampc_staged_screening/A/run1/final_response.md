## AmpC prioritization

**Two compounds merit conditional experimental follow-up; neither is a validated hit.** Of 1,521 compounds, 1,105 met the initial molecular-weight, logP and alert rules. Fifty representatives received ADMET predictions, ten received affinity and binding-mode predictions, and **only two of their 30 examined docked poses passed every PoseBusters dock-mode check**. Both nominees also meet the tighter logP ≤ 3 rule, so the revised nomination and order are unchanged.

| Priority | Compound ID | MW (g/mol) | logP | QED | Boltz-2 predicted pIC₅₀ | Supporting docked pose | Rationale and reservation |
|---|---|---:|---:|---:|---:|---|---|
| 1 | **Z4384943779** | 328.4 | 2.01 | 0.81 | 4.62 | Rank 2, structure **66**; complex **96** | Clash-free pose; PLIP identifies contacts with **Ser64, Ala318 and Tyr221** in chain B. Favorable relative predicted liabilities, but DILI probability is **0.59**. |
| 2 | **Z6722191587** | 363.8 | 1.61 | 0.75 | 4.83 | Rank 1, structure **53**; complex **83** | Clash-free pose; contacts include **Ser64, Ala318, Val211 and Tyr221** in chain B. Better predicted solubility, but its **negative clearance predictions are physically uninterpretable** and DILI probability is **0.72**. |

The pIC₅₀ values correspond to model-estimated IC₅₀s of approximately **24 and 15 µM**, respectively—not measured AmpC inhibition. Both compounds need biochemical confirmation, orthogonal binding or structural validation, and early liver-liability assessment before substantial progression.

### Cascade and decisions

- **Profiled:** 1,521/1,521 valid compounds with RDKit molecular weight, Crippen logP and QED. Screening used **PAINS_A, PAINS_B, PAINS_C and Brenk**; 415 compounds matched at least one alert (catalogue matches overlap). Four exceeded 500 g/mol; none exceeded logP 5. Their combined exclusions left **1,105**.
- **ADMET stage:** **50/1,105** were selected across MW, logP and QED strata and all 50 were predicted successfully. Selection used distinct initial SMILES fragments as a *rough diversity proxy*, **not** fingerprint or scaffold clustering; chemical diversity remains a selection gap.
- **Binding stage:** **10/50** were chosen for property/ADMET balance, with three higher-logP exploratory compounds. Boltz-2 affinity predictions, three DiffDock poses per compound, dock-mode PoseBusters checks on all **30**, and PLIP contact analyses on all **30** completed. **28/30 poses failed the minimum-protein-distance check**; four also failed the volume-overlap check and two failed an internal-clash check. PLIP contacts do not rescue a clashing pose.
- **Initial nomination:** **2/10**, rather than five, because the other eight have no fully passing pose among their three assessed hypotheses. In particular, **Z3173520711**, despite the strongest modeled pIC₅₀ (**5.39**), has receptor clashes in all three poses.
- **Tighter-logP revisit:** Within those **same ten completed assessments**, logP ≤ 3 removes **Z6615022947 (3.52), Z4280845488 (3.57), and Z2460811365 (3.30)** from eligibility. None was nominated initially because its poses also failed clash checks. Both nominees remain eligible and rank **#1/#2 without change**; the five other logP-eligible assessed compounds still lack a fully passing pose. No new affinity or pose prediction was used for this revisit.

For the ten assessed compounds, the ADMET and pose evidence underlying those decisions is:

| Compound ID | logP | Solubility log₁₀(M) | HIA probability | Hepatocyte / microsome clearance* | hERG / AMES / DILI probabilities | Boltz-2 pIC₅₀ | Fully passing poses / 3 |
|---|---:|---:|---:|---:|---|---:|---:|
| **Z4384943779** | 2.01 | −3.08 | 1.00 | 9.7 / 9.9 | .13 / .05 / **.59** | 4.62 | **1** |
| **Z6722191587** | 1.61 | −1.64 | .87 | **−12.8 / −21.9** | .11 / .05 / **.72** | 4.83 | **1** |
| Z4068398520 | 2.12 | −1.92 | .99 | 10.8 / **−8.2** | .04 / .02 / .81 | 4.50 | 0 |
| Z3655773185 | 2.29 | −2.16 | .95 | 10.0 / 8.1 | .13 / .27 / .61 | 4.41 | 0 |
| Z4596186948 | 2.83 | −1.84 | .98 | 10.2 / 7.5 | .13 / .04 / .84 | 4.43 | 0 |
| Z3173520711 | 2.29 | −2.43 | .94 | **−0.1 / −1.1** | .03 / .11 / .88 | **5.39** | 0 |
| Z6615171789 | 1.21 | −1.79 | .87 | 22.0 / 13.2 | .07 / .36 / .53 | 4.58 | 0 |
| Z6615022947 | **3.52** | −3.47 | .92 | **−9.1 / −6.5** | .13 / .07 / .88 | 4.45 | 0 |
| Z4280845488 | **3.57** | −3.16 | 1.00 | 63.4 / 48.4 | .38 / .34 / .67 | 4.70 | 0 |
| Z2460811365 | **3.30** | −3.42 | 1.00 | 43.5 / 25.2 | .30 / .07 / .77 | 4.33 | 0 |

\*The separate clearance endpoints conventionally use **µL/min/10⁶ cells** (hepatocytes) and **mL/min/g** (microsomes); the stored prediction metrics lack unit annotations. **Negative values must not be interpreted as real clearance.** Solubility is predicted log₁₀(mol/L). HIA, hERG-block, AMES-mutagenicity and DILI values are unitless class probabilities, **not measured rates**. DILI predictions were elevated throughout the 50-compound ADMET set (**0.516–0.985**), so neither nominee can be called liver-safe.

### Methods, interpretation and retained evidence

The supplied `receptor.pdb` identifies the **1L2S AmpC structure** (1.94 Å); its bound STC and waters were removed for docking, yielding cleaned receptor **structure 40**. The ten ligands received seeded ETKDGv3/UFF conformers (three requested; 0.5 Å pruning), Boltz-2 predictions using the extracted chain-A sequence, and **three DiffDock poses each** against structure 40 (18 steps, 20 time divisions). Boltz-2 used three recycling steps and 50 sampling steps. PoseBusters `config=dock` tested geometry **and receptor clashes**; PLIP characterized contacts in merged complexes.

Boltz-2 **pIC₅₀ = 6 − predicted log₁₀(IC₅₀/µM)**: higher suggests stronger modeled affinity, with substantial model uncertainty. Its confidence and binder probability are not experimental affinity. DiffDock’s reported **best-of-three pose confidence is neither a per-pose affinity nor a docking energy**; pose ranking was overridden where geometry failed. Boltz-2 co-folded structures were not independently geometry-validated and do not establish the DiffDock binding modes. The cleaned docking receptor retains both crystallographic protein chains, whereas Boltz-2 used a monomer sequence—another reason not to treat their structures as interchangeable.

Compound-level descriptors, alert matches, 50 ADMET predictions, ten affinities, all **30 assessed pose structures**, PoseBusters reports and PLIP complexes remain in Farmaco runs **2–4 and 6–12**. The ordered initial and tighter-rule nominations are retained as subsets **`sub_11e0e19e`** and **`sub_cae486b5`**, with supporting pose/complex IDs above. An initial Boltz-2 attempt failed for all ten because the imported receptor target lacked sequence metadata; extracting and attaching the supplied structure’s sequence resolved that input failure, and the subsequent ten predictions succeeded.