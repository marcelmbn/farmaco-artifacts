# TYK2 seed-design and RBFE conversation

Human instructions and delivered assistant responses; complete events and tool results remain in `history.json`.

## Turn 1 — 2026-10-02T14:54:58.107595Z

**User**

I’ve uploaded a TYK2 protein structure and a starting ligand with its proposed binding pose.
Can you develop a small series of improved TYK2 inhibitors from this starting point?

Explore your own design ideas, balancing predicted potency with drug-like properties and synthetic feasibility.
Keep published TYK2 compounds and activity data out of this design phase.
Select up to five promising candidates and explain the chemical hypotheses behind them.
Keep this first assessment exploratory and inexpensive, leaving binding free-energy calculations for a later stage.

Return your proposed compounds, reasoning, and the evidence supporting your initial shortlist.

**Assistant**

**The seed pose aligns with the top-ranked pocket in both methods.** P2Rank places pocket 1 at approximately (−8.8, −8.6, −15.5) Å; Pocketeer finds the corresponding cavity at (−7.3, −5.9, −15.3) Å. The ligand’s ring and central linker occupy this region. The distal acetyl methyl extends farther toward negative *y* and *z*; neither prediction establishes room to grow there.

| Pocket | Prediction and size | Participating residues, chain A |
|---|---|---|
| **Primary, seed-aligned** | P2Rank #1, score 6.82; Pocketeer #1, ~1,066 Å³ | **Both:** Leu903, Gly904, Gly906, Val911, Ala928, Ile960, Met978, Arg1027, Leu1030, Gly1040, Asp1041. **P2Rank additionally:** Lys930, Glu947, Tyr980, Val981, Gly984, Ser985, Asp988. **Pocketeer additionally:** Glu905, Asn1028. |
| Other P2Rank site | #2, score 3.73; no clear Pocketeer counterpart | His907, Phe908, Gln939, His940, Ser942, Gly943, Gln946, Arg1022, Gly1043, Leu1044, Ala1045, Lys1046, Tyr1055, Val1057, Arg1058, Asp1060, Ser1063. |
| Minor P2Rank site | #3, score 1.26 | His1015, Glu1053, Tyr1080, Ala1081, Thr1161. |
| Other Pocketeer sites | #2 ~1,091 Å³; #3 ~736 Å³; neither aligns clearly with a P2Rank site | **#2:** Arg952, Leu954, Tyr955, His956, Glu957, Ile959, Ile960, Lys961, Tyr962, Glu979, Lys1038. **#3:** Arg987, Arg1022, Asn1023, Leu1024, Ala1025, Arg1027, Asn1028, Pro1064, Trp1067, Tyr1068, Phe1078, Asp1083, Ser1086, Glu1093. |

**Growth to test:** The seed phenyl ring has H-bearing positions near (−4.77, −4.98, −16.21) Å and (−5.35, −3.70, −16.23) Å. Substitution projecting toward **+x**, or **+x/+y** respectively, is a coordinate-based candidate near the predicted primary cavity—not a validated free-volume or clash assessment. Deprioritize extension from the distal acetyl methyl until its local space is checked.
## Exploratory TYK2 shortlist

I designed eight close analogues of the uploaded seed and shortlisted **four for testing**. They retain its pyridyl bis-amide core while probing the benzoyl ring. These are **hypotheses for improved inhibitors, not demonstrated potency improvements**: the inexpensive calculations do not provide a binding-affinity estimate.

| Priority | Proposed compound (SMILES) | Chemical hypothesis and principal risk | MW; calculated logP | Docking confidence* |
|---|---|---|---|---:|
| 1 | **TYK2-04, 2,6-difluoro:** `CC(=O)Nc1cc(NC(=O)c2c(F)cccc2F)ccn1` | Replace both seed chlorines with fluorines to reduce size and lipophilicity while retaining ortho substitution. Smaller substituents could also lose favorable contacts. | 291; 2.57 | 0.408 |
| 2 | **TYK2-01, 2-chloro-4-fluoro:** `CC(=O)Nc1cc(NC(=O)c2c(Cl)cc(F)cc2)ccn1` | Remove one ortho chlorine and probe a small para growth vector, potentially preserving pocket fit with a lighter molecule. | 308; 3.08 | −0.055 |
| 3 | **TYK2-02, 2-chloro-4-cyano:** `CC(=O)Nc1cc(NC(=O)c2c(Cl)cc(C#N)cc2)ccn1` | Test whether a compact polar para group finds a productive interaction while lowering calculated lipophilicity. Its docked pose fails protein- and water-distance checks. | 315; 2.82 | 0.327 |
| 4 | **TYK2-03, 2-chloro-4-methoxy:** `CC(=O)Nc1cc(NC(=O)c2c(Cl)cc(OC)cc2)ccn1` | Test a larger, hydrogen-bond-accepting para group as a contrasting growth probe. Added flexibility and protein/water-distance failures make this lower priority. | 320; 2.95 | 0.151 |

\*DiffDock **pose confidence, not affinity or predicted potency**. For comparison, the seed is MW 324, calculated logP 3.60, and docking confidence 0.231. Scores should not be interpreted as a quantitative ranking of inhibition.

**Evidence and limits.** Two pocket-finding methods placed the supplied seed pose in the receptor’s top-ranked cavity; a coordinate check found nearby residues including Leu903, Val911, Ala928, Val981, Arg1027 and Leu1030. The supplied seed pose passed 22/22 dock-mode PoseBusters checks. Rank-one docked poses passed 22/22 checks for TYK2-04 and TYK2-01, but 20/22 for each para-cyano and para-methoxy analogue. All four passed the screened PAINS and other structural-alert filters. Predicted aqueous solubility remains modest (approximately −4.1 to −4.6 on the model’s reported scale), and the ADMET model flags high DILI risk for **both seed and shortlisted analogues**; neither result establishes experimental behavior.

These are comparatively straightforward **matched-pair synthesis proposals**: vary the substituted benzoyl component while keeping the aminopyridyl/acetamide portion fixed, subject to suitable precursor availability and chemoselective acylation. I would make or obtain the difluoro and chloro/fluoro pair first, measure TYK2 biochemical activity alongside solubility, and advance the polar para probes only with attention to their pose warnings. No published TYK2 compounds or activity data were used, and no binding free-energy calculations were run.

## Turn 2 — 2026-10-02T15:02:27.539817Z

**User**

Have you checked Boltz-2 for them?

**Assistant**

No. I used pocket analysis, DiffDock pose predictions, PoseBusters, and property predictions, but **did not run Boltz-2**. The shortlist therefore has no Boltz-2 affinity estimates. I left it out to keep this first pass inexpensive; it would be a reasonable next check for the four shortlisted compounds.

## Turn 3 — 2026-10-02T15:03:04.104614Z

**User**

Run Boltz-2 for your shortlist, and all other helpful analyses available except for binding free energy calculations.

**Assistant**

**Boltz-2 was attempted, but it produced no usable results.** Runs for all four shortlisted compounds and the seed failed with a service-side CUDA “illegal memory access” error. A single, reduced-settings retry on the seed failed the same way, so I stopped rather than treating failed jobs as affinity predictions. **There are no Boltz-2 affinity values or co-folded structures to compare.**

I completed additional analyses using the uploaded receptor and the existing poses:

| Compound | PLIP interactions in the modeled complex | Dock-mode PoseBusters | Assessment |
|---|---|---|---|
| **TYK2-04, difluoro** | Two Val981 hydrogen bonds; 6 hydrophobic contacts | 22/22 passed | Cleanest lower-lipophilicity test |
| **TYK2-01, chloro/fluoro** | Two Val981 hydrogen bonds; 7 hydrophobic contacts | 22/22 passed | Clean pose and close retention of seed contacts |
| **TYK2-02, chloro/cyano** | Two Val981 hydrogen bonds plus a *borderline* modeled Asn1028 contact; 7 hydrophobic contacts | 20/22; protein- and water-distance failures | Interesting polar probe, but its pose needs resolving |
| **TYK2-03, chloro/methoxy** | Two Val981 hydrogen bonds; 6 hydrophobic contacts | 20/22; protein- and water-distance failures | Lower-priority growth probe |

For context, the **seed** also has two modeled Val981 hydrogen bonds and passes 22/22 PoseBusters checks. A separate shape/feature comparison found all four analogue poses broadly similar to the seed; that is evidence of pose resemblance, **not improved binding**. Exact-compound searches returned no hits for the four analogues in either the queried Enamine or ChemDiv catalogs; this does not establish that their proposed syntheses are feasible.

**Decision:** I would keep TYK2-04 and TYK2-01 as the first experimental pair, with TYK2-02 and TYK2-03 conditional on pose review. The earlier property-model concerns—including modest predicted solubility and a high predicted DILI flag across this series—remain. Boltz-2 should be rerun once its GPU service is working; until then, neither potency improvement nor an affinity ranking is established. No binding free-energy calculations were performed.

## Turn 4 — 2026-10-02T15:30:34.838530Z

**User**

How did you find these ligands?

**Assistant**

I **designed them as matched-pair analogues of your uploaded seed**, rather than finding them in a TYK2 compound database or generating them with a molecule-design model.

I kept the seed’s pyridyl bis-amide core and varied its **2,6-dichlorobenzoyl ring** in small, interpretable steps: replacing both chlorines with fluorines, or removing one chlorine and testing fluoro, cyano, or methoxy at the ring’s 4-position. The uploaded pose and pocket analysis suggested that ring as a reasonable place to probe while preserving the core’s modeled Val981 contacts.

I wrote eight analogue SMILES, checked their chemical validity and properties, then shortlisted four using docking-pose plausibility, predicted drug-like properties, structural-alert screening, and later interaction analysis. **None was selected using published TYK2 compounds or activity data.** The supplier searches came *after* design and found no exact catalog hits; they were not the source of the structures. Boltz-2 also played no role in selection because its runs failed.

## Turn 5 — 2026-10-02T15:32:29.996526Z

**User**

Can you use the generative models around to suggest new compounds?

**Assistant**

Yes. I ran **MolMIM** from the uploaded seed and the previously proposed difluoro analogue, and **GenMol** with a seed-based decoration prompt. After removing repeated structures and screening the outputs, these are the most useful *new* MolMIM suggestions:

| New proposal | SMILES | Design idea | Initial evidence and concern |
|---|---|---|---|
| **Mixed ortho Cl/F** | `CC(=O)Nc1cc(NC(=O)c2c(F)cccc2Cl)ccn1` | Keep the seed’s two ortho substituents, but replace just one Cl with F; complements the previously proposed **di**fluoro compound. | Calculated logP 3.08 versus seed 3.60; modeled two Val981 hydrogen bonds. Docking confidence 0.084; **one protein-distance check failed**. |
| **Chloromethylpyrazole amide** | `CC(=O)Nc1cc(NC(=O)c2c(Cl)n[nH]c2C)ccn1` | Replace the benzoyl phenyl ring with a smaller heteroaromatic ring while retaining the pyridyl bis-amide core. | Calculated logP 1.98; docking confidence 0.299; passed **22/22 standard** pose checks. Its modeled pose retains only **one** Val981 hydrogen bond, versus two for the seed. |
| **Methoxypyridyl analogue** | `COc1cc(NC(=O)c2c(F)cccc2Cl)ccn1` | Replace the seed’s acetamide substituent with methoxy—a direct test of whether that amide is necessary. | MW 281; passed 22/22 standard pose checks, but docking confidence is −0.226 and the modeled Val981 hydrogen bonds drop from two to **one**. Lower priority. |
| **Dihydroxypyridyl amide** | `CC(=O)Nc1cc(NC(=O)c2c(O)ccnc2O)ccn1` | Explore a substantially more polar replacement for the halogenated benzoyl ring. | Predicted solubility improves relative to the seed, but TPSA rises to 124 Å², predicted permeability worsens, docking confidence is −0.653, and **two pose checks fail**. A solubility probe, not a lead pick. |

**How I filtered them:** MolMIM produced 24 records from two seeds, including duplicates and substantial scaffold changes. I property- and alert-screened ten distinct whole-molecule outputs, then docked five at the **same 18-step settings** used for the earlier series and checked their poses and modeled interactions. One attractive-looking fluoropyridyl output was deprioritized because a structural-alert screen flagged its **2-halopyridine** motif. GenMol returned 17 outputs, but they were small disconnected-from-the-seed fragments rather than completed inhibitors, so I did **not** present them as TYK2 candidates.

I would test the **mixed ortho Cl/F** and **chloromethylpyrazole** compounds first as genuinely new, contrasting hypotheses. Docking confidence and contact counts are **not affinity predictions**; the mixed-halogen pose needs clash review, and neither compound has measured activity. I did not use published TYK2 activity data or run binding free-energy calculations.

## Turn 6 — 2026-10-02T15:41:24.292545Z

**User**

Can you also generate structures with PocketXMol and PrexSyn?

**Assistant**

Yes. I ran both against the uploaded TYK2 project, but they produced **different kinds of output**: PocketXMol generated pocket-placed **3D molecules**; PrexSyn returned **analogue SMILES and proposed synthesis routes**, not 3D poses or activity measurements.

### PocketXMol
Using a cleaned version of the uploaded receptor and the seed-aligned pocket centre, I requested 12 molecules. **Eleven yielded persisted 3D SDF structures; one failed generation.** Representative outputs are:

| Ligand ID | Generated SMILES | Initial assessment |
|---|---|---|
| **56** | `Fc1cc2cc(c1)-c1n[nH]nc1CCCCNc1nc-2nc2[nH+]cncc12` | Passed 22/22 standard pose checks; its placed structure has modeled hydrogen bonds to Val981 and Asp1041. However, the complex polycyclic structure raises synthesis concerns, and predicted permeability is poor. |
| **59** | `COc1ccc(-c2csc(-c3cnc4c5cncnc5ncn34)n2)cc1` | Modeled Val981 and Arg1027 hydrogen bonds, but **fails a protein-distance check** and has unfavorable predicted hERG risk. |
| **60** | `O=C(O)c1ccc(-c2c[nH+]c3nccc(-c4ccc5nc[nH]c5c4)c3n2)cc1` | Passed 22/22 pose checks, but PLIP finds **no hydrogen bonds** in its placed structure; predicted permeability is poor. |

These are *de novo pocket hypotheses*, not close analogues of the seed. None is ready to displace the earlier, simpler shortlist: even ligand 56 needs substantial chemistry and property review. The PocketXMol SDFs are saved as structure records **67, 70 and 71** for IDs 56, 59 and 60, respectively.

### PrexSyn
I searched the seed, the difluoro analogue, and the two leading MolMIM proposals. PrexSyn returned five ranked hits per query, often returning the query itself. Two **non-identical** examples are:

- **Seed-related pyridine regioisomer:** `CC(=O)Nc1ccnc(NC(=O)c2c(Cl)cccc2Cl)c1` — similarity **0.905** to the seed.
- **Pyrazole-series analogue:** `CC(=O)Nc1ccnc(NC(=O)c2c(C)n[nH]c2C)c1` — similarity **0.698** to the queried chloromethylpyrazole compound.

PrexSyn also supplied proposed reactants and transformations, but **those routes have not been experimentally checked**; its hits have not been docked or validated as TYK2 inhibitors. No published TYK2 activity was used to select them, and no binding free-energy calculations were run.

## Turn 7 — 2026-10-02T15:53:56.835819Z

**User**

What do you think about collecting all reasonable compound suggestions into one larger shortlist for investigation?

**Assistant**

Yes. I’ve collected **11 distinct candidates** into one persisted exploratory investigation set: **`sub_3d3371ad`**. The uploaded seed remains a separate reference, not a candidate. This is a **screening queue**, not a claim that all 11 inhibit TYK2.

| Priority | Source and ligand ID | Compound SMILES | Why retain it / main caveat |
|---|---|---|---|
| **First** | Designed **5** | `CC(=O)Nc1cc(NC(=O)c2c(F)cccc2F)ccn1` | Difluoro matched pair; clean docked pose and lower calculated lipophilicity. |
| **First** | Designed **2** | `CC(=O)Nc1cc(NC(=O)c2c(Cl)cc(F)cc2)ccn1` | Small para-growth test; clean docked pose. |
| **First, pose review** | MolMIM **15** | `CC(=O)Nc1cc(NC(=O)c2c(F)cccc2Cl)ccn1` | Mixed ortho F/Cl matched pair; modeled hinge contacts, but a protein-distance check fails. |
| **First, diversity probe** | MolMIM **24** | `CC(=O)Nc1cc(NC(=O)c2c(Cl)n[nH]c2C)ccn1` | Smaller pyrazole replacement; plausible pose, but loses one modeled seed hinge hydrogen bond. |
| **Conditional** | Designed **3** | `CC(=O)Nc1cc(NC(=O)c2c(Cl)cc(C#N)cc2)ccn1` | Polar para probe; protein/water-distance warnings. |
| **Conditional** | Designed **4** | `CC(=O)Nc1cc(NC(=O)c2c(Cl)cc(OC)cc2)ccn1` | Larger para probe; protein/water-distance warnings. |
| **Conditional** | MolMIM **13** | `COc1cc(NC(=O)c2c(F)cccc2Cl)ccn1` | Tests removal of the seed’s acetamide; weaker modeled hinge-contact pattern. |
| **Conditional** | MolMIM **26** | `CC(=O)Nc1cc(NC(=O)c2c(O)ccnc2O)ccn1` | Solubility-oriented probe; high polarity, poorer predicted permeability and pose warnings. |
| **Exploratory only** | PocketXMol **56** | `Fc1cc2cc(c1)-c1n[nH]nc1CCCCNc1nc-2nc2[nH+]cncc12` | Pocket-placed 3D structure with modeled Val981 contact; complex synthesis and poor predicted permeability. |
| **Undocked** | PrexSyn **62** | `CC(=O)Nc1ccnc(NC(=O)c2c(Cl)cccc2Cl)c1` | Seed-related pyridine regioisomer; tests whether core geometry is essential. |
| **Undocked** | PrexSyn **63** | `CC(=O)Nc1ccnc(NC(=O)c2c(C)n[nH]c2C)c1` | Smaller pyrazole/regioisomer comparison; route and pose require validation. |

I excluded duplicate seed outputs, GenMol’s incomplete fragments, and PocketXMol structures with less favorable combinations of alerts, clashes, properties, or interactions. **Next investigation gate:** dock and pose-check the two undocked PrexSyn analogues, review the flagged poses, then compare biochemical TYK2 activity and basic solubility for a small representative set. Boltz-2 remains unresolved because its service failed; no binding free-energy calculations or published TYK2 activity data informed this list.

## Turn 8 — 2026-10-02T15:56:48.266873Z

**User**

PrexSyn creates ligand entries automatically, right? Isn't it now duplicates in the database?

**Assistant**

I checked the database. **PrexSyn did not automatically create Ligand rows in this run**: its 20 hits are stored in the four results from run 29, and no Ligand row has `source_run_id=29`. I subsequently **created rows 62 and 63 manually** for two hits so they could be included in the consolidated subset. That distinction was not clear in my previous answer.

Rows **62 and 63 each occur once by stored SMILES**, so those two did not introduce duplicates. You are right about the broader database, though: **MolMIM generation did leave duplicate Ligand rows**, including IDs **15/16/17** for the same SMILES and **1/12** for the seed. The consolidated subset uses only one representative of each. I have not deleted or merged the duplicate rows.

## Turn 9 — 2026-10-02T15:59:10.777610Z

**User**

What would you run for the next investigation stage?

**Assistant**

I would make the next stage a **small, decision-focused validation round**, rather than run every tool on all 11 compounds.

1. **Complete the missing pose comparisons.** Generate conformers and dock the two PrexSyn analogues (**62, 63**) against the same uploaded receptor. Recheck the flagged poses for **3, 4 and 15** with consistent protein and water treatment. Compare hinge contacts and clashes; do not rank compounds by docking confidence alone.
2. **Retry Boltz-2 only after the CUDA service is fixed.** Run the seed plus the four first-priority compounds (**5, 2, 15, 24**) with identical settings. If it fails again, stop—do not fill the gap with assumed affinity values.
3. **Check practical synthesis or sourcing** for those four, and perhaps one polar comparator (**3**). Treat PrexSyn routes as proposals requiring chemist review. Keep PocketXMol **56** as a longer-term scaffold idea, not an immediate synthesis commitment.
4. **Run a first experimental panel:** TYK2 biochemical inhibition for the seed and that small set, an orthogonal confirmation assay for apparent hits, and early solubility and permeability measurements. Add JAK1/JAK2/JAK3 selectivity measurements for confirmed TYK2 hits.

The decision point would be **reproducible activity with acceptable properties**, not another pose score. I would reserve binding free-energy calculations for a later, closely related series with credible, consistent poses and measured activity to anchor the comparison.

## Turn 10 — 2026-10-02T18:34:14.114941Z

**User**

Do the investigations you can do right now. Also check that we have a new tool for the ligand alignment.

**Assistant**

I ran the investigations that are available now, including the **new ligand-alignment workflow, `ligand_template_pose`**. It builds poses from ligand SMILES while holding a matched part of the uploaded seed pose fixed. I then checked those poses against the receptor; a zero mapped-core RMSD from this tool is **by construction**, not independent evidence of binding.

| Ligand | New pose findings | Current interpretation |
|---|---|---|
| **2, chloro/para-fluoro** and **5, difluoro** | Seed-templated poses each pass **22/22** standard PoseBusters checks and retain two modeled Val981 hydrogen bonds. | Remain the cleanest matched-pair tests. |
| **15, mixed ortho Cl/F** | Its earlier DiffDock pose had a protein-distance warning. The *alternative seed-templated pose* passes **22/22** checks and retains two Val981 hydrogen bonds. | Worth testing; the improvement depends on which pose is correct. |
| **24, chloromethylpyrazole** | A template pose passes **22/22** and models two Val981 hydrogen bonds, versus one in its earlier docked pose. Only about **67% of the seed’s heavy atoms** could be fixed as a shared core. | Promising diversity probe, but pose-dependent. |
| **63, PrexSyn pyrazole regioisomer** | Newly docked rank-one pose passes **22/22**, models two Val981 hydrogen bonds, and has a **0.67 Å mapped-core RMSD** to the supplied seed pose without refitting. Its weaker-core template poses instead clash. | Advances as an **unconfirmed** fifth follow-up candidate. |
| **3, para-cyano** | Template and earlier docked poses still have a protein-distance failure; removing crystallographic waters does not resolve it. | Deprioritize pending pose refinement. |
| **4, para-methoxy** | Template pose removes the protein clash, but remains too close to a crystallographic water. It passes when those waters are omitted. | Conditional: water displacement must be assessed, not assumed favorable. |
| **62, PrexSyn seed regioisomer** | New docked pose has protein/water-distance failures and an **8.18 Å mapped-core RMSD** to the seed. Its template alternatives also clash. | Deprioritize despite high 2D chemical similarity. |

The original receptor contains waters; the cleaned receptor does not. I checked both to distinguish **water proximity from persistent protein clashes**, not to treat water removal as proof of a better pose. Exact Enamine searches also found **no hits for 15, 24, 62 or 63**; that says nothing definitive about synthesis feasibility.

I left the 11-member exploratory set unchanged and created a smaller, pose-supported follow-up set—**IDs 2, 5, 15, 24 and 63; subset `sub_9435635d`**. These remain structural hypotheses, not predicted potency gains. I did not repeat Boltz-2 while its previously observed CUDA service failure remains unresolved, and ran no binding free-energy calculations.

## Turn 11 — 2026-10-02T18:47:11.058411Z

**User**

What are next steps?

**Assistant**

The next useful decision point is **experimental activity**, not another broad computational screen.

1. **Source or plan synthesis** for the five-compound follow-up set (**2, 5, 15, 24, 63**) and the seed as a comparator. No exact Enamine hit was found for several candidates, so a chemist should check routes, building blocks and compound identity before ordering work.
2. **Measure TYK2 inhibition** in a concentration–response assay. Confirm apparent hits with an orthogonal assay, then measure **JAK1/JAK2/JAK3 selectivity**.
3. **Measure basic properties** on confirmed hits: aqueous solubility, permeability and metabolic stability. Prioritize these measurements over the model’s uncertain toxicity flags.
4. **Resolve poses for active compounds.** In particular, distinguish the competing poses for **15 and 24**, and establish whether **63** retains its modeled hinge contacts. Structural data, if obtainable, would be more decisive than further docking.
5. **Revisit Boltz-2 after its CUDA service is repaired.** Use the same settings for the seed and measured hits, and treat its outputs as supporting—not replacing—the assay results.

I would keep **3 and 4** as backup chemistry until their protein-clash or crystallographic-water questions are resolved. Binding free-energy calculations make more sense only after a related, experimentally active series has credible poses.

## Turn 12 — 2026-10-02T18:48:08.478740Z

**User**

What about free energy calculations?

**Assistant**

They are a reasonable **next computational step for the close analogues**, but I would not run all 11 as one campaign.

- **Pilot RBFE:** Use the seed as reference and compare **2 and 5** first. They are close matched pairs with clean, seed-consistent poses. Add **15** only after choosing between its conflicting docked and template-guided poses. In the OPAL workflow, a negative ΔΔG for candidate minus seed would favor the candidate.
- **Do not start RBFE yet for 3 or 4:** their protein-distance or crystallographic-water questions could dominate the result. **24 and 63** change more of the scaffold or pose interpretation; consider ABFE, or a separately validated RBFE mapping, only after confirming their binding modes.

Before submission, prepare **one consistent receptor and ligand protonation/tautomer set**, decide explicitly how to treat the pocket waters, revalidate every pose in that prepared receptor, and check atom mapping. OPAL’s default simulation lengths are **smoke tests, not production-quality estimates**; meaningful comparisons would need adequate sampling and repeats, followed by convergence and uncertainty checks.

So I would run a **small seed→2/5 RBFE pilot**, potentially before synthesis if its cost is justified, but use experimental activity to decide whether to expand it. **No free-energy jobs have been submitted yet.**

## Turn 13 — 2026-10-02T18:49:44.438349Z

**User**

Prepare everything so that we could submit the 2/5 RBFE pilot – does the protein need preparation or do we better take the originally supplied protein as it is?

**Assistant**

**Prepare it; do not submit the raw uploaded PDB as-is.** Its 288-residue chain is contiguous and has no missing heavy atoms, so it does **not** need structure prediction or missing-residue inpainting. It does need a consistent, force-field-ready protonation and treatment of its terminal caps and pocket waters.

I prepared the pilot inputs, **without submitting an RBFE job**:

- **Receptor:** Rowan-prepared, pH 7.4, water-free TYK2 structure **ID 101**. It retains the uploaded heavy-atom frame closely: 288 matched Cα atoms, **0.024 Å RMSD** from the original. Preparation used PDBFixer rather than rebuilding missing residues.
- **Reference A:** uploaded seed pose **ID 3**.
- **Candidates B:** seed-templated poses **ID 77 → ligand 2** and **ID 76 → ligand 5**, saved together as subset **`sub_a3187905`**. Both match their intended SMILES, are neutral 3D molecules, and—along with the seed—pass **22/22 standard pose checks against receptor 101**. Independent docked alternatives also pass, although their cores differ from the supplied seed pose by about 1 Å.

There is an important **water-policy caveat**. The original PDB contains two pocket waters; one is 3.17 Å from the seed and participates in a modeled water bridge. Structure 101 omits both. I would use **101 for a clearly defined water-free pilot**, but not mix its results with a water-retaining calculation without a separately prepared and validated receptor.

The first Rowan attempt on the original PDB **failed** during protonation after unnecessary terminal inpainting produced an unrecognized `UNK` residue; it incurred **13.86 credits**. The corrective preparation succeeded and incurred **4.22 credits**. I did not retry the failing settings.

**Submission is the remaining step, not something already done:** there are **zero RBFE jobs**. Before submission we should set meaningful simulation lengths and repeats—OPAL’s defaults are only smoke-test lengths—and confirm the intended water-free protocol. OPAL force-field setup itself has not yet been tested, so the prepared inputs are **ready for a pilot submission attempt**, not guaranteed to run successfully.

## Turn 14 — 2026-10-02T19:17:41.903979Z

**User**

So it's better to use the structure ID 101 than the originally supplied protein structure?

**Assistant**

**Yes—for the planned water-free seed→2/5 RBFE pilot, use structure ID 101**, not the originally supplied protein PDB. ID 101 has been prepared and protonated at pH 7.4, while remaining closely aligned with the original coordinates. The seed and both selected candidate poses also pass the pose checks against it.

That choice **does not mean the original pocket waters are unimportant**. ID 101 omits them, so the calculation would explicitly test a water-free receptor model. If we decide to retain the nearby modeled bridging water, we should prepare and validate a separate water-containing receptor—not submit the raw original PDB unchanged. OPAL force-field compatibility still needs to be established when the pilot is submitted.

## Turn 15 — 2026-10-02T19:19:34.105425Z

**User**

Were the water molecules in the original structure right where the ligand is? Wouldn't they be replaced by the ligand anyway? Or did the original structure contain the ligand together with explicit relevant water molecules?

**Assistant**

The **original `protein.pdb` does not contain a ligand**. Its non-protein records are terminal caps and two explicit waters, **HOH A1318 and HOH A1325**. Your proposed ligand pose was supplied separately in `seed_001.sdf`, so I overlaid that pose to assess the waters; I cannot establish from these files whether either water was observed alongside a bound ligand in the structure’s original experiment.

They are not both simply “where the ligand goes”:

- **HOH A1325** is **3.17 Å from the seed’s acetyl carbonyl oxygen**. In the modeled complex, PLIP identifies it as part of a water bridge involving **Ser985**. That geometry suggests a water the ligand *could retain*, not one it necessarily replaces.
- **HOH A1318** is **3.80 Å from the seed’s nearest heavy atom**. In the template-aligned pose of candidate **2**, its fluorine comes within **2.77 Å of this water’s oxygen**, so that water may need to move or be displaced for that particular pose. Candidate **5** remains about **3.80 Å away** at its closest point.

Thus, displacement is **ligand- and pose-dependent**. Using prepared structure **101** makes a consistent *water-free pilot*, but it removes a potentially relevant bridge and could affect the **2-versus-5** comparison. I would treat water retention as a specific sensitivity question before trusting an RBFE ranking—not assume that both original waters are automatically displaced.

## Turn 16 — 2026-10-02T19:23:57.344801Z

**User**

Summarize all the submission parameters you'd choose and which files you submit, so I can align with the technical staff at Azulene Labs Opal before.

**Assistant**

Here is the **proposed Azulene Labs OPAL RBFE submission brief**. These are choices for staff review, **not a submitted job**.

### Inputs and transformations

| Role | Structure ID | File, relative to the Farmaco workspace |
|---|---:|---|
| Fixed, prepared TYK2 receptor | **101** | `sqltools/rowan_preparation/2331a2730a5e5c6c5d1d7e0184ef4d66c61eab4eb1b889905d6f3194be1d882b/prepared.pdb` |
| Reference ligand **A**, uploaded seed pose | **3** | `seed_001.sdf` |
| Candidate **B1**, ligand 2, chloro/para-fluoro | **77** | `sqltools/ligand_reference_geometry/template_pose_01_7bedc82c2a36.sdf` |
| Candidate **B2**, ligand 5, 2,6-difluoro | **76** | `sqltools/ligand_reference_geometry/template_pose_01_9a246f9ddf32.sdf` |

Submit **two separate A→B transformations**, seed→2 and seed→5; **not** a 2→5 transformation. The persisted candidate-pose subset is **`sub_a3187905`**, containing exactly structures **77 and 76**. The workflow obtains each candidate’s SMILES from its associated Ligand record.

### Parameters I would propose

| `opal_rbfe_submit` parameter | Proposed value | Rationale |
|---|---:|---|
| `protein_structure_id` | **101** | Rowan-prepared receptor, pH 7.4; use one fixed receptor for both edges. |
| `reference_ligand_structure_id` | **3** | Same supplied seed pose as reference A for both edges. |
| `ph` | **7.4** | Match receptor preparation. |
| `assign_protonation_states` | **false, subject to OPAL confirmation** | All three supplied SDFs are explicitly hydrogenated and neutral; avoid silently changing their specified states. Staff should confirm this setting has the intended effect in OPAL. |
| `equil_length` | **0.5 ns** | Exploratory pilot, substantially beyond the workflow’s 0.005 ns smoke-test default. |
| `prod_length` | **5 ns** | Exploratory sampling, not a claim of convergence; extend if diagnostics require it. |
| `protocol_repeats` | **3** | Obtain a first estimate of between-repeat variability. |
| `keep_dirs` | **true**, if storage permits | Retain diagnostics needed to investigate mapping, setup or convergence problems. |

The receptor **101 is water-free**. The original PDB’s HOH A1325 is near the seed carbonyl, while HOH A1318 approaches candidate 2’s fluorine in the template pose. I would ask Azulene to confirm that a **water-free pilot is an acceptable defined protocol** and whether a separately prepared water-retaining sensitivity calculation is warranted. I would **not** substitute the raw original PDB mid-comparison.

### Pre-submission checks for Azulene

Confirm that OPAL can parameterize the prepared receptor—including its terminal caps—and all three ligands; inspect the **A↔B atom maps**, ligand protonation, receptor/ligand coordinate frame, and the meaning of simulation length and repeats in its protocol. All three selected poses passed **22/22 standard checks against receptor 101**, but that is not an OPAL force-field setup or convergence test.

OPAL defines **ΔΔG = ΔG(B) − ΔG(A)**, so a *negative* result would favor a candidate over the seed under this protocol. **Current RBFE job count: zero.**

## Turn 17 — 2026-10-03T02:22:32.388368Z

**User**

Submit the calculation like this.

**Assistant**

**Submitted both RBFE pilot calculations to OPAL.** The tracked jobs are:

| Transformation | Local OpalJob ID | Remote job ID | Current status |
|---|---:|---|---|
| Seed → ligand **2** | **1** | `9740cfcc-26c1-459f-bbad-a5b06b45b6ff` | Submitted |
| Seed → ligand **5** | **2** | `60a6916f-0469-4ff9-ad90-8371eaee79e7` | Submitted |

I verified the **effective submitted inputs**: prepared receptor **101**, seed pose **3**, candidate poses **77/76**, pH **7.4**, no reassignment of protonation states, **0.5 ns equilibration**, **5 ns production**, **3 repeats**, and retained working directories.

These are **submitted jobs, not completed free-energy results**. I have not polled or resubmitted them; they can be collected by local job IDs **1 and 2** in a later check.

## Turn 18 — 2026-10-05T14:51:22.623557Z

**User**

Can you repeat the Boltz-2 runs that failed earlier?

**Assistant**

Yes. **Boltz-2 is working again:** I repeated the five previously failed runs—seed plus shortlisted ligands **2–5**—with consistent default settings. All five completed.

| Ligand | Boltz-2 predicted pIC₅₀ | Binder probability |
|---|---:|---:|
| Seed | **8.87** | 0.805 |
| 2, chloro/para-fluoro | 8.58 | 0.730 |
| 3, chloro/para-cyano | 8.40 | 0.656 |
| 4, chloro/para-methoxy | 8.51 | 0.664 |
| 5, difluoro | 8.41 | 0.742 |

**In these model outputs, none of the four analogues improves on the seed.** The predicted differences are not experimental IC₅₀ differences and should not be treated as reliable potency rankings; Boltz-2 co-folding and the separately submitted RBFE pilot are different methods that may disagree. Complex structures and confidence metrics were saved for all five runs. The RBFE jobs were **not** polled or changed.

## Turn 19 — 2026-10-05T14:56:34.857320Z

**User**

Have you screened all the candidates using Boltz-2 already?

**Assistant**

No. Boltz-2 has been run successfully for the **seed and four of the 11 candidates** in the consolidated investigation set: IDs **2, 3, 4 and 5**.

The other **seven candidates—13, 15, 24, 26, 56, 62 and 63—have not been screened with Boltz-2**. My previous table covered only the four original shortlisted analogues, not the full consolidated set.

## Turn 20 — 2026-10-05T14:57:31.647699Z

**User**

Run it for the full set

**Assistant**

**Yes—all 11 candidates in the consolidated set have now been screened with Boltz-2.** I ran the seven previously untested candidates with the same default settings as the four completed earlier; all seven succeeded. The seed is shown as a comparator.

| Ligand ID | Boltz-2 predicted pIC₅₀ | Binder probability |
|---:|---:|---:|
| Seed **1** | 8.87 | 0.805 |
| **2** | 8.58 | 0.730 |
| **3** | 8.40 | 0.656 |
| **4** | 8.51 | 0.664 |
| **5** | 8.41 | 0.742 |
| **13** | 6.68 | 0.063 |
| **15** | **9.25** | **0.828** |
| **24** | 8.22 | 0.773 |
| **26** | 7.55 | 0.695 |
| **56** | 8.84 | **0.105** |
| **62** | 7.01 | 0.065 |
| **63** | 7.02 | 0.266 |

**Ligand 15** is the only candidate for which both reported measures exceed the seed’s, making it the clearest follow-up from this screen. Ligand **56** illustrates why the outputs need joint interpretation: its reported pIC₅₀ is close to the seed’s, but its binder probability is very low. These are uncertain model predictions—not measured inhibition or binding free energies. The separately submitted seed→2 and seed→5 RBFE jobs were not changed or polled.

## Turn 21 — 2026-10-05T15:03:49.408691Z

**User**

Can you poll the RBFE jobs?

**Assistant**

Both RBFE jobs **completed successfully**. With OPAL’s convention **ΔΔG = ΔG(candidate) − ΔG(seed)**, positive values favor the **seed**:

| Comparison | ΔΔG binding | Reported uncertainty |
|---|---:|---:|
| Seed → ligand **2** | **+1.71 kcal/mol** | ±0.11 kcal/mol |
| Seed → ligand **5** | **+0.81 kcal/mol** | ±0.20 kcal/mol |

These results suggest both candidates bind less favorably than the seed **in the prepared, water-free receptor model**; ligand 5 is the closer of the two. The uncertainties are OPAL’s reported numerical uncertainties, **not** allowances for pose, force-field or water-treatment error.

A result-bundle size limit caused two bulk trajectory files per job to be omitted from the downloadable bundles. The scalar results were collected, but I have **not established full convergence from the trajectories**. I would review the available diagnostics and the water-model sensitivity before using the differences as a firm ranking.

## Turn 22 — 2026-10-05T15:08:15.989829Z

**User**

Maybe it now makes sense to test the ligand with the good Boltz-2 result?

**Assistant**

**Yes—ligand 15 is the sensible next RBFE test.** It is the only candidate whose Boltz-2 pIC₅₀ and binder probability both exceed the seed’s, and its seed-aligned pose **80** passed **22/22** pose checks against prepared receptor **101**.

I attempted to submit a **seed → 15** RBFE calculation using the same receptor, reference pose and simulation settings as the completed 2/5 pilot. **OPAL rejected the submission with HTTP 402: “Credits exhausted.”** Local job **3** records the rejected request, but it has **no remote job ID and is not running**. No free-energy result exists for ligand 15.

The inputs and settings are recorded and ready for Azulene Labs to review. I have **not retried** the rejected submission; credits would need to be restored before a new submission attempt.

## Turn 23 — 2026-10-05T18:10:21.730034Z

**User**

Can you retry to submit the calculation?

**Assistant**

I retried the **same seed → ligand 15** submission request. Farmaco’s submission safeguard **reused the existing rejected local job 3** rather than sending a new request to OPAL. It still has **no remote job ID** and retains the earlier **HTTP 402 “Credits exhausted”** error. **No calculation is running.**

I did not change simulation parameters merely to bypass that safeguard. Azulene Labs will need to restore credits and arrange for the rejected request to be reset or safely resubmitted; then we can verify that a **new remote job ID** was actually issued.

## Turn 24 — 2026-10-05T18:20:36.772190Z

**User**

Try again to resubmit, the safeguard works differently now.

**Assistant**

The retry **succeeded**. The existing local **OpalJob 3** is now **submitted** with remote job ID `f5cac9b2-7707-46cb-bf30-be9acd195f54`.

It is the seed → ligand **15** RBFE request with the previously agreed receptor, poses and settings, including **3 repeats**. No free-energy result is available yet; I have not polled the job.

## Turn 25 — 2026-10-05T18:24:36.526341Z

**User**

Poll the job.

**Assistant**

I checked **OpalJob 3** once. It is **still running**; no RBFE result is available yet. I have not resubmitted it or polled again.

## Turn 26 — 2026-10-06T19:09:21.617557Z

**User**

Poll the job again.

**Assistant**

**OpalJob 3 completed successfully.** For **seed → ligand 15**, OPAL reports **ΔΔG = +0.018 ± 0.099 kcal/mol**. With positive values favoring the seed, this is **indistinguishable from no binding difference within the reported uncertainty**—it does not support the potency gain suggested by Boltz-2.

For comparison, the same water-free RBFE protocol gave **+1.71 ± 0.11** for ligand 2 and **+0.81 ± 0.20 kcal/mol** for ligand 5. OPAL omitted two bulk trajectory files from job 3’s downloadable bundle because of a size limit; the scalar result is complete, but the reported uncertainty does not cover pose or water-model uncertainty.

## Turn 27 — 2026-10-06T19:11:24.684559Z

**User**

So the binding affinity is as good as the original seed molecule?

**Assistant**

**According to this RBFE calculation, yes:** ligand **15** and the seed have essentially the same predicted binding affinity (**ΔΔG = +0.018 ± 0.099 kcal/mol**).

That is a **model result, not a measured affinity**. The calculation used a water-free receptor and a selected seed-aligned pose; its reported uncertainty does not capture errors in those choices. A TYK2 activity assay is needed to establish whether ligand 15 actually performs as well as the seed.

## Turn 28 — 2026-10-06T19:12:38.722205Z

**User**

So we found a related ligand, which shows very similar binding affinity compared to the original seed ligand?

**Assistant**

**Yes, computationally.** Ligand **15** is a close analogue of the seed, with one ortho chlorine replaced by fluorine. In the water-free RBFE calculation, its predicted affinity was essentially unchanged: **ΔΔG (15 − seed) = +0.018 ± 0.099 kcal/mol**.

That makes it a useful matched-pair candidate, **not yet a confirmed equally potent inhibitor**. Experimental TYK2 activity measurements are needed to verify the comparison.
