# AmpC β-lactamase retrospective virtual-screening case study

This directory supports the AmpC case study in the El Agente Farmaco manuscript. It preserves one
complete, uninterrupted ten-turn agent conversation run on 2026-09-10, the working directory that
conversation produced, a separate 2026-09-18 re-run that completed the Boltz-2 affinity step the
original conversation failed to finish, and independent scripts that re-derive every number the
agent reported.

This is a **retrospective computational benchmark** against a published campaign, not new
experimental work. The experimental Ki values and the four cocrystal structures come from Liu et al.
(2025); everything else in this package — DiffDock poses, PLIP contacts, P2Rank/Pocketeer pockets,
PoseBusters checks, ADMET-AI predictions, and all generated molecules — is a model output or a
prioritization signal. No compound in the generated sets was synthesized or assayed.

## Source study

The dataset, the receptor, and the reference outcomes are from:

> Liu, F.; Mailhot, O.; Glenn, I. S.; Vigneron, S. F.; Bassim, V.; Xu, X.; Fonseca-Valencia, K.;
> Smith, M. S.; Radchenko, D. S.; Fraser, J. S.; Moroz, Y. S.; Irwin, J. J.; Shoichet, B. K.
> *The impact of library size and scale of testing on virtual screening.*
> Nature Chemical Biology **21**, 1039–1045 (2025). doi:10.1038/s41589-024-01797-w

`input/ampc_beta-lactamase.csv` holds the 1,521 experimentally tested compounds from that campaign
with their DOCK score, global rank in the 1.7-billion-molecule screen, Tc, selection-strategy label,
and Ki outcome. The docking receptor derives from PDB 1L2S; the four hit cocrystals are 9C81, 9C6P,
9C84, and 9DHL. See [`DATA_SOURCES.md`](DATA_SOURCES.md) for retrieval locations and the
redistribution review: PDB archive coordinates are CC0; the source CSV and retained study-derived
data still need explicit redistribution terms.

The retrospective [`environment-manifest.json`](environment-manifest.json) records recoverable
request settings, file hashes, historical build settings and the inspected artifact revision. It explicitly marks missing
execution metadata; it is not a fully pinned environment.

## Directory layout

- `input/`: the source CSV, the eleven verbatim prompts in the order they were sent, and the
  prompt-series overview (`prompt_series_README.md`) that carries the citation and the expected
  answer for prompt 7. `prompts_modeB/` holds the same series as sent to the no-database
  configuration; its own README records the two lines that differ.
- `log/`: `history.json` is the lossless record of all ten completed turns — every message, tool
  call, and tool result. `responses/` holds each turn's final answer as delivered, `tool_calls/`
  holds the per-turn tool-call arguments (arguments only; results are in `history.json`), and
  `run_index.csv` indexes the turns with timings, token counts, cost, and LangSmith trace ids.
  `boltz2_rerun_history.json` is the lossless record of the separate 2026-09-18 Boltz-2 turn.
  `nodb/` mirrors this layout for the no-database ablation: `history.json`, `responses/`,
  `tool_calls/`, and a `run_index.csv` that additionally carries the per-turn model-call count.
- `data/`: `farmaco.db` is the Fármaco Atlas SQLite database exactly as the conversation left it.
  `sqltools/` holds every file the tools wrote — downloaded and cleaned structures, DiffDock poses,
  merged complexes, PoseBusters reports, PocketXMol and PrexSyn outputs, ligand conformers.
  `pockets/` holds the six Pocketeer output directories. `boltz2_rerun/` is the whole working
  directory of the 2026-09-18 Boltz-2 turn: its own `farmaco.db`, the ten raw NIM response JSONs,
  the ten predicted complex structures, and the cached MSA alignment. `nodb_workspace/` is the
  working directory of the no-database run, which has no database: it holds every file that run
  produced, including its per-tool result JSONs.
- `analysis/`: normalized CSV tables rebuilt from `data/` by the scripts.
  `nodb_cost_comparison.csv` is the per-turn cost, latency, token, and call-count comparison
  between the two configurations for the original ten turns. `resource_totals.csv` adds the
  successful Boltz-2 completions and records ten-turn subtotals, completion-only values, and
  expanded totals with their source turn numbers and model-call completeness.
- `scripts/`: independent re-derivations of the reported numbers and the manuscript figure.
- `figures/`: the manuscript figure focused on generated candidates: independent screening
  criteria for the 212 analyzed candidates and Boltz-2 predictions for the ten-compound shortlist.

## The recorded conversation

All ten turns share one chat (`7dc2fb67-806d-4630-9557-d0cf64d26302`) and one working directory, so
each turn builds on the state the previous turns left in `farmaco.db`. Prompts 1–3 and 5–9 are the
case study's scripted series; turns 9–11 are free-form follow-ups typed after it. The series has no
prompt 4.

| Turn | Prompt | What ran | Wall clock | Cost (USD) |
|---:|---|---|---:|---:|
| 1 | p1 dataset ingestion | `csv_import` | 84 s | 0.25 |
| 2 | p2 docking rank vs activity | SQL only | 112 s | 0.37 |
| 3 | p3 selection strategy | SQL only | 42 s | 0.19 |
| 4 | p5 blinded follow-up selection | `download_pdb_structure`, `clean_protein_structure`, `generate_ligand_conformer`, `diffdock_predict` | 1,153 s | 0.78 |
| 5 | p6 pocket detection | `p2rank_predict`, `pocketeer_find_pockets` (via a pocket sub-agent) | 501 s | 1.07 |
| 6 | p7 interaction profiles | `diffdock_predict`, `posebusters_bust_structure`, `merge_protein_ligand_structure`, `plip_analyze_complex`, plus inline RDKit in `repl_tool` | 3,897 s | 5.55 |
| 7 | p8 ADMET triage | `admet_ai_predict`, `rdkit_descriptors_calculate`, `structural_alerts_screen`, `supplier_lookup` | 1,100 s | 2.42 |
| 8 | p9 generative follow-up | `molmim_molecule_sampler`, `genmol_generate`, ADMET/RDKit/alerts | 1,049 s | 2.55 |
| 9 | which algorithm did you use? | none (answered from context) | 190 s | 0.21 |
| 10 | PocketXMol and PrexSyn | `pocketxmol_sample`, `prexsyn_search`, `generate_ligand_conformer`, `molecular_shape_feature_compare_ref`, ADMET/RDKit/alerts/supplier | 2,258 s | 3.76 |
| 11 | Boltz-2 affinity shortlist | `fetch_fasta_from_pdb`, `boltz2_predict` — **failed, see below** | not recorded | not recorded |

Turns 1–10: 2.9 h of wall clock, 16.2 M tokens, USD 17.16 total. Forty-one tool runs are recorded in
the database's `run` table.

Two later recovery attempts followed the failed Boltz-2 step. Only turn 12 completed it
successfully. Both are indexed separately in `log/run_index.csv`; resource totals include
turn 12 and exclude failed turn 11 and empty recovery turn 11r:

| Turn | Prompt | What ran | Wall clock | Cost (USD) |
|---:|---|---|---:|---:|
| 11r | turn 11 retried in the same chat | nothing — zero tool calls, empty answer | 389 s | not recorded |
| 12 | Boltz-2 affinity, 10 ligands given explicitly | `boltz2_predict` (10/10 succeeded) | 309 s | 0.50 |

## The no-database ablation

The same ten turns were replayed on 2026-09-18 against a configuration with no SQL tools, in which
the agent keeps every intermediate result in its context and writes files to its working directory.
The prompts are identical except for one line (see `input/prompts_modeB/README.md`), and the dataset
CSV was attached to the first prompt rather than referenced by path. The run used one continuous
chat (`a3901d01-d78f-4d0f-b49e-ebdf778d39e6`), and is indexed in `log/nodb/run_index.csv`.

| Turn | Prompt | Calls (db) | USD (db) | s (db) | Calls (no db) | USD (no db) | s (no db) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | p1 dataset ingestion | 11 | 0.25 | 84 | 5 | 0.14 | 48 |
| 2 | p2 docking rank vs activity | 14 | 0.37 | 112 | 5 | 0.27 | 77 |
| 3 | p3 selection strategy | 5 | 0.19 | 42 | 2 | 0.13 | 38 |
| 4 | p5 retrospective selection | 34 | **0.78** | 1,153 | 35 | 2.03 | 1,128 |
| 5 | p6 pocket detection | 15 | **1.07** | 501 | 5 | 1.22 | 218 |
| 6 | p7 interaction profiles | 82 | 5.55 | 3,897 | 22 | **4.76** | 907 |
| 7 | p8 ADMET triage | 30 | **2.42** | 1,100 | 16 | 2.62 | 627 |
| 8 | p9 generative follow-up | 48 | 2.55 | 1,049 | 7 | **1.46** | 422 |
| 9 | f1 which algorithm | 1 | **0.21** | 190 | 1 | 0.25 | 119 |
| 10 | f2 PocketXMol and PrexSyn | 63 | 3.76 | 2,258 | 5 | **1.09** | 368 |
| | Ten-turn subtotal | 303 | 17.16 | 10,387 | 103 | 13.97 | 3,952 |
| 12 / 11 | Successful Boltz-2 completion | not recorded | 0.50 | 309 | 3 | 0.77 | 1,191 |
| | **Expanded total** | **not recorded** | **17.66** | **10,696** | **106** | **14.74** | **5,143** |

The expanded comparison covers eleven completed executions per configuration: database-backed
turns 1–10 plus 12, and no-database turns 1–11. The separate database-backed completion used a
fresh conversation, workspace, and database, with the ten shortlisted ligand SMILES supplied
explicitly; the no-database completion continued its existing conversation. Failed database-backed
turn 11 and empty recovery turn 11r are excluded. These are sums of recorded execution durations
and model costs, not elapsed time between conversations or estimates of unrecorded recovery costs.

| Resource | With database | Without database |
|---|---:|---:|
| Model cost (USD) | 17.660070 | 14.741756 |
| Summed execution time (s) | 10,695.79 | 5,143.41 |
| Summed execution time (h, rounded) | 2.97 | 1.43 |
| Input plus output tokens | 16,479,165 | 15,464,913 |
| Model calls | unavailable for expanded scope | 106 |

The original ten-turn token subtotals are 16,222,621 and 14,519,173. The successful Boltz-2
completions add 256,544 and 945,740 tokens, respectively. The exports do not provide the
input/cache-read/output breakdown, so those categories and cache percentages are not reported.
The database-backed completion's model-call count is absent from the exported index; the known
303 calls cover only its original ten turns. A blank `model_calls` value in `resource_totals.csv`
means the full count is unavailable; `known_model_calls` is only a subtotal, and
`model_calls_complete` distinguishes it from a complete count.

The no-database configuration remains cheaper and faster with the completions included. For the
original ten turns it made 103 model calls against 303: 186 of the database run's 230 tool calls
address the database (106 read-only queries, 38 workflow invocations, 23 workflow-tool descriptions,
19 subset selections by description), and each is a separate model round trip.

Within the original ten turns, the database is cheaper on the turns that reason over a large record
set: retrospective selection over 1,521 compounds, pocket detection, and ADMET triage over 298 hits. Turn 9 is also cheaper with
the database, but it calls no tool in either configuration and the gap is USD 0.04. The database is
more expensive wherever a turn is a long sequence of individually small operations.

Each configuration was run once, so there is no estimate of run-to-run variation. The
agent also chose different DiffDock sampling parameters in the two runs without being asked to — five
poses at the service defaults with the database, one pose at ten time divisions and six diffusion
steps without it — which lowers both runtime and returned JSON volume on the turns that dock or
analyse poses. That flatters the no-database run on turns 6 and 10. It does not affect turn 4, where
the no-database run was more expensive despite the cheaper sampling.

The no-database run completed the Boltz-2 affinity step as its eleventh turn, indexed in
`log/nodb/run_index.csv`. The original database-backed attempt failed because of a remote-service
timeout; its successful separate completion is included in the expanded totals above. The differing
conversation histories for these completions limit a direct comparison of their resource use.

## Results reproduced from the archived data

`scripts/reproduce_paper_numbers.py` recomputes each of the following from `data/farmaco.db` and
prints it beside the value the agent reported. Every value below matches.

**Retrospective enrichment (p2).** Among the 1,521 tested compounds — 298 with a numeric Ki, 74 `HB`,
1,149 `NH` — the original docking rank tracked activity strongly: 49.3% numeric-Ki hit rate in the
top 1,000 global ranks against 1.2% beyond rank 100 M. The top 10,000 ranks hold 59.1% of all
numeric hits, the top 100,000 hold 96.0%.

**Selection strategy (p3).** Manual selection gave both the highest hit rate (25.9% of 174, against
19.2% of 776 for `auto`) and the most potent hits (median Ki 61.0 µM against 172.6 µM; 10 hits at
≤ 10 µM against 3), despite a slightly *worse* median docking rank than the auto-selected set.

**Blinded follow-up selection (p5).** Selecting the 50 best global ranks using only
pre-experimental fields recovered 26 numeric-Ki hits (52.0%) against the 19.6% base rate, including
three hits at ≤ 10 µM. All 50 were then docked into 1L2S, giving 250 DiffDock poses.

**Pocket detection (p6).** P2Rank ranked the catalytic cleft first or second in every structure. On
the cleaned 1L2S receptor, pocket 1 (chain B, score 26.96, probability 0.918) and pocket 2 (chain A,
score 20.15, probability 0.850) both contain Ser64, Tyr150, Asn152, Lys315, Thr316, Gly317, and
Asn346. Pocketeer found the same region but often ranked a large inter-chain cavity above it.

**Pose recovery versus activity recovery (p7).** This is the case study's central result. The four
cocrystal ligands were re-docked into the original 1L2S receptor and compared against their crystal
poses:

| Cocrystal | Ki (µM) | Original rank | Rank-1 RMSD (Å) | Best of 10 (Å) | Interaction-type Jaccard | Residue-only Jaccard |
|---|---:|---:|---:|---:|---:|---:|
| 9C84 | 1.31 | 6,607 | 0.87 | 0.87 (rank 1) | 0.56 | 0.56 |
| 9C6P | 0.86 | 2,216 | 3.27 | 3.06 (rank 2) | 0.42 | 0.50 |
| 9DHL | 0.95 | 8,574 | 2.76 | 2.57 (rank 7) | 0.36 | 0.64 |
| 9C81 | 322.96 | 1,544,474 | 5.55 | 5.55 (rank 1) | 0.21 | 0.23 |

The crystal fingerprints recover the canonical AmpC active site — Ala318 and Asn152 in 4/4
structures, Ser64, Lys67, Thr316, Gly320, Tyr221, and Leu119 in 3/4 — and the docked rank-1 poses
recover Ser64, Lys67, Asn152, and Ala318 in 4/4. Docking therefore found the right pocket and the
key polar contacts for every ligand while reproducing the crystallographic geometry for only one of
four. The prompt series' expected answer anticipated exactly this, including Z4462773688 (9C81) as
the pose-recovery failure. Of the 40 poses, 28 passed 25 of 30 PoseBusters checks and 12
passed 24 of 30, with all four rank-1 poses in the 25/30 group. The failed checks are
protein-proximity and overlap checks, not ligand chemistry.

**ADMET triage (p8).** Of the 298 active hits, 215 have a clean PAINS/BRENK profile and 71 have an
exact Enamine REAL match, but 241 carry a predicted DILI probability ≥ 0.8 and only 4 fall below
0.5. Nine compounds combine Ki ≤ 50 µM, clean alerts, and exact availability; none of the nine has
low predicted DILI. The triage's conclusion — that the most potent hits are not the most developable
— follows from that distribution.

**Boltz-2 affinity of the generated shortlist (turn 12).** All ten shortlisted ligands co-folded
and scored against 1L2S, with no failures and an MSA hit for every prediction. Ranked by the
backend's `predicted_pic50` field:

| Rank | Ligand | Generator | pIC50 | Affinity value | Binder prob. | Confidence | ipTM | Complex pLDDT |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | 1718 | PrexSyn | 7.443 | 0.543 | 0.213 | 0.915 | 0.761 | 0.953 |
| 2 | 1721 | PrexSyn | 7.124 | 0.777 | 0.410 | 0.966 | 0.898 | 0.983 |
| 3 | 1663 | PocketXMol | 7.118 | 0.781 | 0.363 | 0.958 | 0.921 | 0.968 |
| 4 | 1572 | MolMIM | 6.959 | 0.898 | 0.160 | 0.885 | 0.648 | 0.944 |
| 5 | 1527 | MolMIM | 6.857 | 0.973 | 0.248 | 0.948 | 0.831 | 0.978 |
| 6 | 1522 | MolMIM | 6.223 | 1.438 | 0.277 | 0.972 | 0.937 | 0.981 |
| 7 | 1543 | MolMIM | 6.223 | 1.438 | 0.217 | 0.908 | 0.700 | 0.960 |
| 8 | 1568 | MolMIM | 5.946 | 1.641 | 0.328 | 0.936 | 0.796 | 0.971 |
| 9 | 1664 | PocketXMol | 5.499 | 1.969 | 0.201 | 0.927 | 0.803 | 0.958 |
| 10 | 1582 | MolMIM | 5.072 | 2.281 | 0.215 | 0.964 | 0.897 | 0.980 |

The generator column is not from the re-run; it is the origin of each ligand in the cascade, from
`analysis/generated_candidates.csv`. See the Boltz-2 caveats below before reading this ranking as a
result.

**Generative follow-up (p9, turn 10).** Four generators were run and filtered identically:

| Generator | Generated | Alert-clean | Property window | logS ≥ −4 | hERG < 0.5 | DILI < 0.75 | Ames < 0.5 | Enamine exact |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MolMIM | 80 | 39 | 58 | 61 | 69 | 56 | 49 | not run |
| GenMol | 25 | 19 | 0 | 21 | 25 | 24 | 21 | not run |
| PocketXMol | 87 | 36 | 54 | 45 | 61 | 23 | 68 | 1 |
| PrexSyn | 20 | 9 | 8 | 4 | 14 | 0 | 20 | 2 |

The property window is MW 250–450, logP 0–4, TPSA 50–140 Å². PrexSyn also returned synthetic routes
and building-block identifiers, preserved in `data/sqltools/prexsyn/`.

## Discrepancies and provenance gaps

None of the reported numbers failed to reproduce. The following qualify how they should be read.

**The eleventh turn failed and produced no answer; the Boltz-2 numbers come from a separate
re-run.** The original Boltz-2 affinity request was sent at 18:33:03 on 2026-09-10 and did reach the
tools: run 40 fetched the 1L2S FASTA, subsets 21 and 22 persisted the 10-ligand shortlist and its
pairing with the target, and run 41 attempted Boltz-2. Only 4 of the 10 shortlisted ligands were
attempted, and all four failed with `TimeoutError` after three attempts each. No response, history,
or cost artifact was written for that turn, so `log/run_index.csv` marks it `no_artifacts_written`
and the archived cascade ends at turn 10. Retrying the same prompt in the same chat on 2026-09-18
(turn 11r) produced no tool calls and an empty answer; only the prompt event was recorded.

The affinities reported above therefore come from turn 12, a **separate chat in a fresh working
directory** run on 2026-09-18 after the upstream MSA-search service was fixed. The ten ligands were
pasted into the prompt as explicit SMILES rather than read from the cascade's shortlist subset, and
the script asserts that they are exactly the ten members of subset `sub_cb4151d8` (the
`boltz2_shortlist` column in `analysis/generated_candidates.csv`). Nothing else from the cascade was
in scope: `data/boltz2_rerun/farmaco.db` starts empty and ends with one target, ten ligands, one
`boltz2_predict` run, ten results and forty metric rows. The cascade's own `data/farmaco.db` is
unchanged and still records the failure.

**Boltz-2 caveats.** Three qualifications apply to the turn-12 table:

- `predicted_pic50` is a backend-derived field, not the documented conversion. Across all ten
  ligands it is exactly `1.364 * (6 - affinity_pred_value)`. The PGK2 package and the manuscript use
  `pIC50 = 6 - affinity_pred_value` instead, so the two scales are not interchangeable; the
  `pic50_6_minus_value` column in `analysis/boltz2_affinity.csv` carries the manuscript scale.
- `affinity_pred_value` is returned bfloat16-quantized. Ligands 1522 and 1543 receive the identical
  value 1.4375 and therefore the identical pIC50, so ranks 6 and 7 are a tie, not an ordering.
- The affinity ranking and the binder-probability ranking disagree. Ligand 1718 ranks first on
  affinity with the second-*lowest* binder probability (0.213), while 1721 has the highest
  probability (0.410). Every probability in the set is below 0.5.

Three of the eighty numeric cells the agent reported are one unit high in the last decimal
(1522 ipTM 0.938, 1522 ipLDDT 0.944, 1527 ipDE 2.182) because a four-decimal intermediate was
rounded a second time; the stored values are 0.937450, 0.943475 and 2.181450. The script checks for
exactly these three cells.

Each prediction used one diffusion sample and one affinity sample, with no MW correction and no
pocket conditioning; every returned metric is the single value of that one sample. One MSA alignment
of 200 sequences was computed and reused for all ten pairs. No compound in this shortlist was
synthesized or assayed, and a Boltz-2 affinity prediction is not a measured potency.

**Two p7 numbers per row have no tool provenance.** The docked-vs-crystal RMSDs were computed by the
agent inline with `repl_tool` — RDKit MCS mapping plus a Kabsch superposition it wrote itself — not
by a persisted workflow tool, so they appear only in the transcript. `scripts/recompute_pose_rmsd.py`
re-runs that protocol from the archived structures and reproduces all four values exactly
(0.87 / 3.27 / 2.76 / 5.55 Å). The protocol takes the minimum over all symmetry-equivalent MCS
matches in both chains and requires the match to cover ≥ 80% of the docked heavy atoms; it is a
reasonable but non-standard RMSD definition, and it is not a symmetry-corrected RMSD of the kind
PoseBusters or the PDBbind conventions compute.

**Pocket detection ran outside the database.** P2Rank and Pocketeer were invoked through a pocket
sub-agent rather than through `db_run_workflow`, so they have no `run` rows and no metrics. Their
outputs survive only as files: `data/sqltools/*/**_predictions.csv` and `_residues.csv` for P2Rank,
`data/pockets/*_pocketeer/` for Pocketeer. The p6 numbers can be read from those files but are not
queryable from `farmaco.db`.

**The metric table is an incomplete view of the ADMET results.** ADMET-AI returns far more endpoints
than the runs requested, and the full payload is stored in `result.data.prediction` for every
ligand. Two reported columns are not in the `metric` table at all: `ClinTox` was never requested, and
run 13 requested `Ames` while ADMET-AI returns the key as `AMES`, so no Ames metric row was
persisted (`SELECT COUNT(*) ... WHERE metric_name='Ames'` returns 0). The agent's Ames and ClinTox
figures came from the result JSON and reproduce from there; a query against `metric` alone would
silently return nothing. The name-case mismatch is a Fármaco defect, not an analysis error.

**PocketXMol's "87 ligands" includes 2 incomplete samples.** Run 27 requested 100 molecules and the
service reported 85 successful, 2 incomplete, and 13 bad. The 87 persisted ligands are
successful + incomplete; the two incomplete samples were carried into the filtering and reported
counts without qualification.

**The PocketXMol sampling sphere was offset from the catalytic centroid.** The agent used centre
[23.5, 5.5, 14.5] Å with a 10 Å radius. The chain-A catalytic-residue centroid (Ser64, Lys67,
Asn152, Lys315, Thr316, Gly317) is at [29.41, 4.64, 17.85] Å and the P2Rank chain-A active-site
centre is at [27.85, 7.01, 21.77] Å — 6.9 Å and 8.6 Å away. The catalytic site is inside the
sampling sphere but not centred in it, which is consistent with the agent's own observation that the
de novo molecules showed weak pharmacophore similarity to the known sulfonamide hits. The offset was
not noted in the reported answer.

**One GenMol invocation failed silently in the summary.** Run 22 (prompt
`Oc1cc([*{3-8}])ccc1S(=O)(=O)N[*{4-12}]`, 50 molecules) returned
`Incorrect input molecule description - must be real number, not NoneType` and generated nothing.
Run 23 with a different masked prompt produced the 25 molecules that were reported. The reported
answer describes only the successful run.

**PrexSyn's persisted set is a manual top-20 slice.** Nine seeds returned 79 analog hits in total;
the agent persisted 20 non-identical analogs by hand into subset `sub_03db43bf`. The other 59 hits
exist only inside the run-28 result JSON and in `data/sqltools/prexsyn/`. For all nine seeds the top hit was the
seed itself (similarity 1.0) and was excluded.

**Enamine availability was queried twice with different backends.** Run 16 used `Enamine-REAL`
without exact mode and returned 0 exact matches; run 17 used `REALDB-25Q3-9.4B` in exact mode and
returned the 71 that were reported. Only run 17's numbers are quoted anywhere.

**Hit-rate figures describe a prioritized subset, not the library.** The 1,521 compounds were
selected for testing by the original authors, so every hit rate here is enrichment within an
already-enriched set. None of these numbers estimates prospective performance against the
1.7-billion-molecule library.

**Model outputs are not measurements.** ADMET-AI probabilities, DiffDock confidences, PLIP contact
calls on docked poses, PoseBusters flags, and the shape/feature similarity scores are all
predictions. The DILI signal that drives most of the p8 triage is a single model's probability with
no calibration or experimental control in this package.

## Excluded material

Four other conversations on the same target ran on 2026-09-10 and are deliberately not included,
because they are incomplete or duplicate starts rather than part of this cascade:

- chat `b0c71228` (`09-57-22` through `10-52-02`, working directory `adbe40ca…`): the first attempt
  at the series. It diverged into ad-hoc follow-ups after p6 and its `10-28-01` turn died with a
  `ConnectionError` mid-stream. Its results are superseded turn-for-turn by the archived cascade.
- chats `b50e12f1` (`11-00-35`) and `c363b334` (`11-12-46`): single p1 turns in fresh working
  directories, abandoned after ingestion.
- `10-07-48`: a p2 attempt that failed with `HTTP 404` before producing anything.

Within the archived cascade itself, each turn's run directory also carried a `latest_turn.json` (bit
identical to that turn's entry in `history.json`) and its own cumulative `history.json` copy. Only
the final, complete `history.json` is kept here; nothing was lost.

## Reproducing

From this directory:

```bash
python3 scripts/reproduce_paper_numbers.py     # standard library only
python3 scripts/recompute_pose_rmsd.py         # needs rdkit and numpy
python3 scripts/make_figure.py                 # needs matplotlib
```

The first script writes `analysis/ampc_tested_compounds.csv`, `docking_enrichment.csv`,
`selection_strategy.csv`, `blinded_top50.csv`, `interaction_fingerprints.csv`,
`admet_triage_active_hits.csv`, `generated_candidates.csv`, `generation_summary.csv`, and
`boltz2_affinity.csv`, and exits non-zero if any reported value fails to reproduce. The second writes `analysis/pose_rmsd.csv`. The
third writes `figures/ampc_case_study.png`, `.svg`, and `.pdf`.

The figure uses `generation_summary.csv` for the screening counts and percentages, and joins
`boltz2_affinity.csv` to `generated_candidates.csv` for the shortlist's compound identities and
generation methods. Each screening column applies its criterion independently to that method's
analyzed set; the property window jointly requires MW 250–450, logP 0–4, and TPSA 50–140 Å².
Screening counts retain the thresholds applied to the unrounded database values. The Boltz-2
panel uses the manuscript's converted affinity score, `6 - affinity_pred_value`, and the returned
binding probability. Compound labels are the database ligand identifiers. The plot shows all
ten shortlisted candidates, including their differing affinity and binding-probability rankings.
The sets include the two incomplete PocketXMol samples and the retained twenty PrexSyn analogues
described above. The retrospective enrichment and co-crystal comparisons remain available in
the analysis tables and archived structures.

All three are read-only with respect to `data/`.

## Reproducibility limitations

- The database records `run.created_at` but no completion timestamps, so per-tool runtimes are only
  available where a tool happened to store `runtime_seconds` in its result JSON. The turn latencies
  in `log/run_index.csv` include agent reasoning and are not clean benchmark timings.
- `environment-manifest.json` records the available evidence, including the Boltz-2 request
  settings and Marcel Müller’s confirmation that all three AmpC executions used `gpt-5.5`.
  The raw exported model names remain null. Execution code commits, immutable service versions,
  NIM image IDs and RNG seeds remain unrecorded. The inspected artifact revision is identified
  separately from the unknown execution revision.
- DiffDock generated 5 poses per ligand in run 5 and 10 in run 8; only rank-1 poses were merged into
  complexes and analysed with PLIP. All poses are retained in `data/sqltools/diffdock_nim/`.
- PLIP's crystal-structure analysis covers both chains of each cocrystal and is aggregated across
  them here, while the docked complexes contain a single ligand copy. The Jaccard comparisons
  therefore compare a two-chain crystal fingerprint against a one-ligand docked fingerprint.
- The four cocrystal ligands were identified by matching the CSV catalog ids to the PDB entries with
  the help of web search during turn 6; that mapping is recorded in the transcript and asserted in
  `scripts/reproduce_paper_numbers.py`, but no machine-checkable link ties a PDB chemical component
  id to a catalog id in this package.
- Receptor structures were downloaded from RCSB during the run and are archived here as fetched
  (`data/sqltools/pdb_cache/` holds the raw CIF/ENT downloads, `pdb_structures/` the converted PDB
  files actually used). Re-downloading may not give byte-identical files.

Before public release, resolve the study-derived data redistribution question documented in
`DATA_SOURCES.md`. Recover missing execution metadata from contemporaneous records if possible;
otherwise retain the explicit limitations in `environment-manifest.json`.
