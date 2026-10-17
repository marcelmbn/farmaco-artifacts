## AmpC hit-prioritization cascade

**Five provisional follow-up compounds:** Z3805639647, Z3016414726, Z4151222324, Z6615166603 and Z6615022947, in that order. **Under the tighter logP ≤3 rule, retain only three:** **Z3016414726, Z3805639647 and Z4151222324**, now ordered with Z3016414726 first. These are candidates for *experimental binding and liability testing*, not established AmpC inhibitors: even the strongest predicted pIC50 is 4.94 (approximately 11 µM IC50), and every nomination has some predicted liver-injury liability.

| Stage | Progressing | Decision and outcome |
|---|---:|---|
| Imported and profiled | 1,521 / 1,521 | Unique compound IDs and SMILES; molecular weight (MW), logP, QED and alerts calculated without failures. |
| MW ≤500 g/mol, logP ≤5, no alerts | 1,105 | Four exceeded MW; 415 had a PAINS-A/B/C or Brenk alert; all passed logP. Exclusions overlap. |
| Representative ADMET set | 50 / 1,105 | Selected across MW/logP bands, favoring QED and spread in IDs rather than simply taking the top-QED compounds. A subsequent scaffold check found **49 distinct Murcko scaffolds** among the 50. All 50 ADMET predictions completed. |
| Binding and pose assessment | 10 / 50 | Ten distinct scaffolds; ten affinity predictions and **30 DiffDock poses** completed. Nine of 30 poses passed every PoseBusters dock-mode check. |
| Initial → tighter nomination | **5 → 3** | Reused the same predictions and assessed structures; no new compounds or poses entered the tighter review. |

The 50-compound set and its compound-level ADMET records are retained as Farmaco subset **`sub_f8b98d39`** (prediction run 5). Its IDs are: Z6615022338, Z6615014431, Z4570168821, Z6615014615, Z6615022501, Z2721472505, Z6615020197, Z6615015504, Z6615107889, Z4168431497, Z4173915908, Z6615016222, Z6615017954, Z6921394928, Z6615016881, Z6615017103, Z6615022947, Z6615020566, Z6615377895, Z4577946068, Z6615019185, Z6615019239, Z6615019288, Z6615161257, Z6615383074, Z6615026903, Z4280845488, Z6615023225, Z6615023306, Z6615023319, Z3098902668, Z3805639647, Z6615021399, Z3016414726, Z6615023997, Z4576885197, Z4068398520, Z6615166603, Z4151222324, Z3367370530, Z6615021913, Z3173770532, Z6615024933, Z6615181518, Z6615182823, Z6615025129, Z6615186154, Z6615025879, Z2150200015, Z6615025955.

### Ten binding-assessed compounds

ADMET entries are predictions, not measurements. Solubility is log₁₀(mol/L); HIA, hERG, AMES, DILI and binder entries are unitless positive-class probabilities. Hepatocyte clearance is in µL/min/10⁶ cells; microsomal clearance is in mL/min/g. The two clearance assays are not interchangeable, and **negative predicted clearance is nonphysical**—not evidence of unusually good stability.

| Compound ID | MW | logP | QED | Sol. | HIA | Hep./mic. clearance | hERG / AMES / DILI | Boltz pIC50 | Binder prob. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Z3805639647** | 322 | 2.94 | .93 | −3.01 | .94 | 9.7 / −5.9 | .16 / .20 / .54 | **4.94** | .37 |
| **Z3016414726** | 299 | .20 | .86 | **−.98** | .93 | 1.2 / −5.0 | .02 / .28 / .55 | **4.73** | .29 |
| **Z4151222324** | 292 | 2.08 | .90 | −2.71 | .97 | 19.2 / 8.5 | .06 / .02 / .58 | 4.59 | .39 |
| **Z6615166603** | 273 | −.47 | .78 | −2.04 | 1.00 | −7.1 / −6.8 | .04 / .01 / **.78** | 4.59 | .38 |
| Z6615024933 | 330 | −.66 | .79 | −.78 | 1.00 | −.2 / −5.7 | .01 / .18 / **.91** | 4.54 | .25 |
| **Z6615022947** | 406 | **3.52** | .81 | −3.47 | .92 | −9.1 / −6.5 | .13 / .07 / **.88** | 4.45 | .43 |
| Z6615025955 | 353 | 2.29 | .90 | −1.85 | .94 | 7.5 / −9.8 | .12 / .36 / .65 | 4.40 | .19 |
| Z4068398520 | 283 | 2.12 | .92 | −1.92 | .99 | 10.8 / −8.2 | .04 / .02 / **.81** | 4.32 | .26 |
| Z4576885197 | 266 | 1.59 | .89 | −1.88 | .91 | 5.8 / −3.8 | .02 / .10 / .76 | 3.88 | .31 |
| Z6615014431 | 292 | −.50 | .74 | −1.04 | .91 | −2.4 / −9.7 | .01 / .22 / .69 | 3.48 | .27 |

**Pose evidence and exclusions.** Using DiffDock ranks 1/2/3, the PoseBusters outcomes were: Z3805639647 **clash/pass/severe off-site clash**; Z3016414726 **pass/clash/severe off-site clash**; Z4151222324 **clash/pass/pass**; Z6615166603 **pass/pass/clash**; Z6615022947 **clash/pass/severe off-site clash**. These five have at least one geometrically accepted active-site hypothesis. Among the other five, Z6615024933 failed all three poses with receptor clashes; Z6615014431 had no fully passing pose and its second and third poses were off-site; Z4068398520 had an internal clash in rank 1 and receptor/off-site clashes thereafter; Z4576885197 had a passing rank-2 pose but substantially weaker predicted affinity and DILI .76; Z6615025955 had a passing rank-1 pose but lower binder probability (.19) and AMES .36.

Contacts support hypotheses, **not experimentally established binding**. In passing poses, PLIP identified Ser64/Asn152/Ala318 hydrogen bonds for Z3805639647; six hydrogen bonds—including Lys67, Asn152 and Ser64—plus a Lys315 carboxylate salt bridge for Z3016414726; Asn152 and Tyr221 contacts for Z4151222324; six hydrogen bonds, including Gln120 and Asn152, for Z6615166603; and Gln120/Asn152 hydrogen bonds and Tyr150/Tyr221 stacking for Z6615022947. Both protein chains were retained, so the reported A/B chain labels identify which AmpC site a pose occupied. The cleaned receptor contains neither the crystallographic STC inhibitor nor waters.

### Tighter-limit decision

**Z6615022947 is excluded outright**: its computed logP is **3.52**, above 3; its DILI probability .88 and solubility −3.47 further weaken the case. **Z6615166603 still passes logP**, but falls out of the nomination on reassessment: DILI .78, nonphysical negative clearance predictions, and a passing top pose without a Ser64 contact make it less compelling than the three retained compounds. Z3016414726 moves ahead of Z3805639647 despite slightly weaker predicted affinity because its much better predicted solubility, low hERG score and more extensive modeled active-site contact network offer a better combined follow-up case. Z4151222324 remains third: two passing poses and relatively low predicted AMES/hERG, but fewer PLIP contacts in the assessed rank-2 pose.

**Methods, interpretation and retained evidence.** RDKit calculated MW (g/mol), Crippen logP and unitless QED; its FilterCatalog screened **PAINS_A, PAINS_B, PAINS_C and BRENK**, with *any* match excluding a compound. The ten ligands received seeded ETKDGv3, UFF-converged 3D conformers. DiffDock used cleaned `receptor.pdb` (PDB 1L2S), 18 steps and three poses per compound; PoseBusters used `config=dock` against that same receptor, checking chemistry, geometry and receptor clashes. DiffDock’s reported **best-of-three pose-confidence score is neither per-pose affinity nor docking energy**. Boltz-2 used three recycling steps and 50 sampling steps, with one diffusion sample; its predicted **pIC50 = 6 − log₁₀(IC50/1 µM)**, where higher implies stronger *predicted* inhibition. Its co-folded structures were not pose-validated and were not substituted for the assessed DiffDock poses.

The initial Boltz run failed for all ten because the target initially lacked a sequence; fetching the 1L2S FASTA resolved this, and the repeat succeeded for all ten. Persisted evidence comprises assessed-ligand subset **`sub_d643af56`**, the 30 ranked pose structures (DiffDock run 7), their dock-mode checks (run 9), affinity outputs (run 11), and seven passing-pose complexes with PLIP results (runs 12–13). Both decisions are retained as subsets: **initial `sub_3792718b`** and **revised `sub_e503696c`**. Experimental AmpC inhibition, solubility, metabolic stability and liver-liability measurements remain necessary before advancing any hit.