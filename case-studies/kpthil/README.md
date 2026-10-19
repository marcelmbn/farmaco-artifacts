# Dimeric KpThiL: prospective selection, generation, and affinity/ADMET follow-up

This package contains three El Agente Fármaco sessions on the unpublished experimental
structure `KpThiL_refine_011.pdb`: an initial TPS-pocket analysis and selection of 50 Enamine-catalogue
compounds, followed by a separate chat generating 10 PocketXMol molecules and searching for PrexSyn
analogs, and a standalone follow-up ranking all 105 candidates using Boltz-2 and ADMET predictions.
All three complete saved execution records and working directories were collected from
`mueller@goethe`. The initial session has 16 turns; the generative continuation has 7; the ranking
follow-up has one user turn and starts a fresh database with three explicit file attachments.

These are prospective computational suggestions. No screening measurements, experimentally validated
hits, or measured affinities are included. The final session adds computational affinity estimates.
Catalogue identifiers and vendor links record what
the original lookups returned; present-day stock or delivery was not checked.

## Sources and layout

The source exports are under
`~/source/elagente-demo/ElAgente/ElAgenteFarmaco/eval/prompt_outputs/` on `goethe`:

| Session | Source export | Chat UUID |
|---|---|---|
| Initial | `2026-07-09/01-04-46-ui/` | `65765d9a-5a10-425e-89d4-1c8d9c3d3dd5` |
| Continuation | `2026-07-09/03-12-25-ui/` | `99bf3831-243f-4ae1-a95a-c495e1b11ecc` |
| Ranking follow-up | `2026-10-19/09-30-00/` | `c077ab4c-e710-4644-bdd7-beb91e28f87a` |

- `log/initial/`, `log/continuation/`: all saved export files, byte-identical to their sources.
  `history.json` contains every saved turn, message, tool call, and result, with `has_more=false`.
  `prompt.md`, `latest_turn.json`, `tool_calls.json`, and `final_response.md` describe the **last turn**,
  which asks for a handoff report, rather than the initial instruction or all session tool calls.
  `working_dir.txt` and metadata retain the original absolute source paths for provenance.
- `input/prompts/initial/`, `input/prompts/continuation/`: verbatim operator prompts extracted from
  every turn. The continuation's second prompt contains the pasted initial handoff. The difficult
  prompt was executed interactively across several turns, rather than as a single batch instruction.
- `data/initial/`: the entire initial workspace, including the original PDB, `farmaco.db`,
  `KpThiL_handoff.md`, `kpthil_proposed_50.csv`, P2Rank predictions/evaluation, and Pocketeer outputs.
- `data/continuation/`: the entire continuation workspace, including its separate `farmaco.db`,
  `KpThiL_update_pocketxmol_prexsyn.md`, the original and cleaned PDBs, 10 PocketXMol SDFs, and nine
  PrexSyn response JSONs with proposed synthesis routes.
- `log/ranking_followup/`: the complete one-turn export, including the verbatim prompt, all three
  uploaded inputs, durable history, final report, repository versions, and saved LLM cost report.
  The original `working_dir` symlink is represented by `data/ranking_followup/`; its original target
  remains recorded in `working_dir.txt` and metadata.
- `data/ranking_followup/`: the entire final workspace: its independent `farmaco.db`, input CSV/PDB/FASTA,
  105 predicted mmCIF complexes, 105 raw Boltz-2 response JSONs, one MSA file, the agent's analysis
  script, and its final `KpThiL_ranked_candidates.csv`.
- `analysis/`: normalized supplier lookups and all 925 raw hit rows, 40 MolMIM molecules, the
  50-compound selection with descriptors and PAINS results, 10 PocketXMol parents with geometry
  checks, 45 PrexSyn analog hits, turn inventory, run outcomes (including failures), and summary JSON.
- `analysis/ranking_followup/`: source-row lineage for all 105 inputs; unrounded Boltz-2 and full
  ADMET predictions; descriptors and alert counts; independently recomputed pose checks; and
  `final_rerank.py`, extracted verbatim from the final ranking-adjustment REPL call in the history.
- `provenance.json`: original source paths and SHA-256 hashes for every copied source file.
- `manifest.json`: paths, sizes, and SHA-256 hashes for the complete package, excluding the manifest
  itself. Source workspaces are preserved without rewriting database paths or handoff text.
  These hashes describe the packaged snapshot; regenerating derived `analysis/` files with different
  numerical libraries can change their hashes. Raw-source verification uses `provenance.json`.
- `scripts/reproduce_paper_numbers.py`: offline extraction and verification, including the ranking
  audit in `scripts/audit_ranking_followup.py` (NumPy and RDKit required).

The three databases are independent snapshots; target, ligand, and run IDs are local to each session.
The continuation carries forward the first session's findings as pasted context, rather than importing
its database or 50-compound set. There are no external working-directory symlinks in this package.
Resolve relative structure paths from the corresponding `data/<session>/` directory.

## Initial selection and the manuscript hit-count correction

The original handoff already defines **925 as the aggregate across lookup runs**. The database confirms:

| Run | Search | Query molecules | Raw hits |
|---:|---|---:|---:|
| 1 | Enamine similarity, four substrate-analogue seeds | 4 | 185 |
| 2 | ChemDiv similarity, the same seeds | 4 | 4 |
| 5 | Enamine similarity, MolMIM-generated molecules | 40 | 736 |
| 6 | Enamine exact search on three seed ligands | 3 | 0 |
| Total | All supplier searches | 51 | **925** |

Thus **189 hits preceded generation**, and **736 followed generation**. These are raw lookup entries,
including possible repeats across queries, rather than 925 unique selected compounds. The 50-compound
CSV contains 50 distinct recorded SMILES, ranks 1–50, and Enamine IDs and URLs.

MolMIM's first request (run 3) failed because 40 requested samples exceeded a population of 30.
Run 4 succeeded with 20 QED-optimised samples for each of two seeds, yielding 40 molecules total.
PAINS run 8 and descriptor run 11 evaluated the **selected 50 compounds**, all of which passed the
PAINS filters and had valid descriptors. These checks do not establish that every pooled raw hit was
screened. Earlier descriptor requests failed on unsupported metric names and are retained in the record.

The manuscript's corrected hit accounting is supported by:

> Similarity searches of Enamine and ChemDiv using four substrate-analogue seeds returned 189 raw
> hits. MolMIM then generated 40 QED-optimised molecules, whose Enamine similarity searches returned
> another 736 hits, bringing the aggregate to 925 raw supplier hits. The final selection contained
> 50 Enamine-catalogue compounds with distinct recorded SMILES, all of which passed PAINS screening
> and RDKit descriptor validation.

**The continuation does not explain or introduce this correction.** Its pasted context repeats the
initial handoff's aggregate count; its new report concerns structure persistence, PocketXMol,
PoseBusters, and PrexSyn. The numerical correction follows directly from the initial session's
supplier-lookup results and database. The continuation adds neither supplier lookups nor compounds
to the original 50-compound catalogue selection.

## Generative continuation

The continuation imports the local experimental structure and cleans it, then runs PocketXMol at the
chain-A TPS centroid `(-22.689, -6.431, 10.576)` Å with a 10 Å radius and the cleaned protein context.

| Result | Verified outcome |
|---|---:|
| PocketXMol generation | 10 molecules |
| PAINS and descriptor validation | 10/10 pass; 10/10 valid |
| PoseBusters | 10/10 conformers pass 12/12 `mol` checks |
| DiffDock | 3/3 attempted predictions fail |
| PrexSyn | 9/10 queries succeed; 45 analog hits |

PoseBusters was run with configuration `mol`: the results establish molecular/conformer checks,
not validated receptor-relative poses or recovered TPS interactions. DiffDock failed because its
then-current SQL workflow required `target.pdb`, which was NULL for this unpublished local structure.
No successful docking ranking is present. One PrexSyn query failed after a remote connection abort.
PrexSyn returns synthesis proposals and similarity scores; the generated analogs were not ordered,
synthesized, or added to the original purchasable shortlist.

## Boltz-2/ADMET ranking follow-up

The follow-up used the unchanged `dimeric_ThiL_enzyme_followup/prompt.md` with `candidates.csv`,
`KpThiL_refine_011.pdb`, and `target.fasta` attached to a fresh Mode A chat. The input records are
exactly the earlier 50 catalogue compounds, ten PocketXMol parents, and 45 PrexSyn hits. The lineage
table maps each new ligand ID to its source file and data-row number; PrexSyn parent IDs and hit
ranks are retained. All 105 recorded SMILES also remain distinct after RDKit isomeric canonicalization.

| Result | Verified outcome |
|---|---:|
| RDKit descriptor validation | 105/105 valid |
| Boltz-2 and ADMET-AI | 105/105 successful each |
| PAINS | One PrexSyn hit flagged (`prexsyn_002_02`, PAINS B) |
| Any alert across the broader filter catalogue | 71/105 flagged |
| TPS-pocket proximity/contact heuristic | 9/105 pass |
| Pocket fits with at most three ligand atoms within 2 Å of the experimental dimer | 6 |
| Pocket fits with more than three such atoms | 3 |
| Pocket fits with zero such atoms | 1 (`catalogue_003`) |
| Other predicted poses | 96 |

Boltz-2 used one 323-residue protein sequence and one ligand per request, with three recycling steps,
50 structure-sampling steps, one structure sample, 50 affinity-sampling steps, one affinity sample,
and no molecular-weight affinity correction. The experimental PDB was used for downstream alignment,
not as a dimeric co-folding input. Each model was aligned to 315 shared chain-A Cα positions using
Kabsch alignment (median receptor Cα RMSD 1.22 Å). Ligand coordinates were transformed with the same
alignment and compared with the experimental TPS and both protein chains. The pocket heuristic
requires a centroid distance below 9 Å, at least 30% of ligand heavy atoms within 5 Å of any TPS
heavy atom, and contacts within 4.2 Å of at least two chain-A residues. The clash count is the number
of ligand heavy atoms whose nearest experimental protein heavy atom is less than 2 Å away, not the
number of atom pairs or a force-field clash energy.

The canonical prediction is `predicted_pic50 = 6 - binding_affinity`, where `binding_affinity` is the
raw NIM `affinity_pred_value`. Values span 3.5625–6.66015625. The separate raw NIM `affinity_pic50`
field is retained explicitly in the audit table and original responses, and is not used as canonical
pIC50. The CSV's estimated micromolar values are `10 ** (6 - predicted_pic50)`; they are model-derived
potency proxies, not measured affinities or enzyme inhibition results.

The agent chose and revised its heuristic during the run; the ranking was not prespecified.
Its initial score was:

```text
2.2*clip(pIC50-4,0,2.8) + 1.2*binder_probability + 0.9*ligand_iptm
+ 2.3*pocket_fit + 0.5*TPS_atom_overlap - 0.025*centroid_distance_A
- 0.5*min(clash_atoms,5) - 0.9*(not pocket_fit)
- 0.45*max(0,-solubility_logM-4) - 0.3*max(0,-Caco2_log_cm_s-5.5)
- 0.35*risk_count - 0.2*min(nonPAINS_alert_count,4) + 0.8*catalogue_status
```

`risk_count` counts ADMET-AI hERG, AMES, DILI, and five CYP inhibition scores at least 0.5.
The final REPL adjustment subtracts another 1.8 for each hERG, AMES, or DILI score at least 0.8
(using the rounded CSV values), then sorts by pocket/clash tier first and adjusted score second.
Alert counts can include overlapping alerts from different catalogues. Fingerprint similarity was
reported relative to candidates earlier in the **initial** score order; it did not affect the score
and was not recomputed after the final reranking. `known_TPS_reference` is the agent's name-based
designation of `catalogue_003`, not evidence of an experimental binding measurement.

The agent ranked `catalogue_003` (Enamine `CSSS00020675773`, TPS-like reference) and `catalogue_001`
(`CSSS00015206161`, related comparator) first and second. Its model-derived potency proxies were
about 22 and 274 µM. The highest-ranked novel generated molecule, `pocketxmol_002` (rank 3), had a
proxy near 3.2 µM, but binder probability 0.152, predicted hERG score 0.860 and DILI score 0.976.
`prexsyn_004_05` (rank 5) had a proxy near 38 µM and hERG score 0.863. These probabilities/scores are
model outputs, not experimentally calibrated probabilities for these compounds. The final report
recommended a small control/comparator-focused biochemical set, with generated candidates remaining
exploratory, and found no convincing novel purchasable candidate for testing around 10–20 µM.

The agent's full saved report is `log/ranking_followup/final_response.md`; the final ranked CSV is
`data/ranking_followup/KpThiL_ranked_candidates.csv`. In that CSV, `nearest_prior_tanimoto` refers to
the initial score order, not the printed final rank order. That report's basename-relative CSV link is
preserved unchanged. Post-alignment contacts do not establish a dimeric binding mode; no PoseBusters
validation of the new Boltz-2 poses or free-energy calculations were performed. Pose stability,
protonation, assay interference, inhibition, synthesis feasibility, and current catalogue stock
remain unverified. The earlier 50-compound selection is preserved as a separate prospective set.

## Reproduction and limits

From this directory, run:

```sh
python3 scripts/reproduce_paper_numbers.py
```

Use a Python environment containing NumPy and RDKit. Install both libraries in that interpreter's system or virtual-environment
site-packages: replay uses isolated Python (`-I`), which ignores user-site packages and `PYTHONPATH`.
The script verifies all 306 copied source files
against the collection-time SHA-256 hashes, checks all three SQLite databases and every persisted
structure path, rebuilds the prompt extracts and analysis tables, and checks the counts above.
For the ranking follow-up, it copies the workspace into a temporary directory, executes the preserved agent analysis there, replays
the separately extracted final REPL adjustment, and requires a byte-identical final CSV. A second
implementation parses named mmCIF atom fields and independently reimplements the agent's same
TPS-pocket/contact/clash checks. This verifies parsing and arithmetic, not the scientific validity
of the heuristic. It does not call scientific services or rerun stochastic generation. The
preserved `rank_build.py` alone reproduces the initial score order, not the final tiered ranking.
Byte-identical replay was verified with NumPy 2.4.6 and RDKit 2025.09.5; these are the audit
environment versions, not inferred versions of the original agent runtime. Other numerical or
chemistry-library versions may change the replay bytes. The independent coordinate checks allow
the archived CSV's rounding precision plus a small numerical tolerance.
A failed verification exits with an error; regenerated analysis is authoritative only after the
whole command succeeds. Both summary locations are generated together by that command.

The two July exports contain no saved cost reports and their turn `model_name` fields are NULL, so
the package does not infer model, token totals, or costs for those sessions. The October follow-up's
saved report records 2,954.67 s elapsed, 52 LLM calls using `gpt-6-sol`, 1,123,066 total tokens,
46,548 peak-context tokens, and USD 0.642715 in recorded LLM costs (not scientific-service costs).
In the audit summaries, `model_names` always comes from history turn metadata; its source is
recorded explicitly. The follow-up's populated `cost_report_model_names` comes from the separate
saved cost report, while its history turn's model name is unknown.
Full workspaces include failed/incomplete
outputs such as the seven-byte `KpThiL_initial_findings.md`; use `KpThiL_handoff.md` for the completed
initial report. All raw handoffs and the final ranking report remain unchanged; the audit tables and explanations here distinguish
their recorded results from broader scientific interpretations.
