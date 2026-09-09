# PGK2 co-crystal-pocket computational pilot

This directory supports the PGK2 case study in the El Agente Farmaco manuscript. It preserves Yoshi Ogura's complete v10 handoff package (apart from macOS/OneDrive metadata files), adds normalized analysis tables, and provides scripts that reconstruct the manuscript numbers and figure.

This is a **computational pilot**, not an experimental validation study. DiffDock poses, PLIP contacts, Boltz-2 outputs, ADMET-AI predictions, and agent-generated `advance`/`rescue`/`drop` labels are hypotheses or prioritization signals. No binding, selectivity, pharmacokinetic, or toxicity measurement is included.

## Directory layout

- `input/`: the archived three-message prompt sequence (with the SMILES transport corruption noted below), supplied PGK1/PGK2 FASTA files, and supplied receptor PDB files.
- `log/`: the human-readable and lossless raw execution records for the completed retry.
- `data/`: the supplied Fármaco Atlas SQLite database, DiffDock and Boltz-2 structures, interaction/ADMET/SA/RMSD JSON files, report assets, and original report-generation scripts.
- `pgk2_docking_hits.html`: the supplied self-contained interactive report.
- `README.original.md`: the supplied handoff README, retained verbatim.
- `analysis/`: normalized CSV files reconstructed from the database and JSON outputs.
- `scripts/`: independent scripts that reproduce the normalized tables, counts, and manuscript figure.
- `figures/`: the manuscript summary figure.

## Recorded workflow and corrected counts

The completed retry began on 2026-08-26 and spans three user messages: Stage 1 generation/filtering/docking, Stage 2 PGK2/PGK1 co-folding and ADMET, and final triage. The handoff notes that an earlier attempt was killed and restarted; that attempt is not included and contributed no reported data.

| Quantity | Count | Qualification |
|---|---:|---|
| PocketXMol samples requested | 25 | One generation invocation, pocket center `[52.42, 43.78, 25.95]`, radius 8 A |
| Ligands persisted | 24 | Run result reports 23 successful, one incomplete, and one bad sample |
| Recorded cheap-filter subset | 17 | Uses inclusive boundary tests in the transcript calculation |
| Ligands satisfying the prompt's literal strict cutoffs | 11 | Recomputed from the database |
| Ligands supplied to Stage 2 as Stage-1 passers | 13 | IDs 1, 3, 4, 6, 7, 8, 13, 14, 15, 19, 20, 23, 24 |
| Stage-2 ligands satisfying the prompt's literal filters | 8 | IDs 1, 7, 8, 14, 15, 19, 23, 24 |
| Stage-2 ligands retaining any reported PGK2 TYR242 contact after Boltz-2 | 6 | IDs 4, 6, 14, 19, 20, 23 |
| Supplied triage labels | 3 / 5 / 5 | Advance / rescue / drop |

## Important protocol discrepancies

The exact Stage-1 prompt specified `HBD < 3`, `HBA < 8`, rotatable bonds `< 8`, and `|formal charge| < 1`. The transcript's explicit local calculation instead used `<=` for these four criteria, and database subset 3 contains the resulting 17 ligands. Literal application of the requested inequalities retains only 11 of the 24 persisted structures. The boundary cases that entered the recorded subset but fail one or more requested strict criteria are ligands 3, 4, 6, 13, 20, and 22.

The 13 Stage-2 compounds were provided explicitly in the second user message rather than selected automatically from a recorded gate subset. Only eight of those 13 satisfy the literal Stage-1 cheap filters. In addition:

- Ligand 7's Stage-1 PLIP hydrogen-bond call was invalidated by subsequent manual expert structural review because the acceptor geometry was incompatible with the proposed interaction. The package therefore treats ligand 7 as lacking a validated TYR242 interaction.
- The supplied Stage-1 interaction summary records only a halogen contact between ligand 20 and TYR242. The original gate allowed a hydrogen bond or hydrophobic contact, so the archived data do not substantiate ligand 20's passage through that gate.
- The archived prompt text has lost every `=` character in transport. Consequently, 10 of the 13 displayed Stage-2 SMILES decode to different molecules than the structures actually evaluated (for example, carbonyls become gem-diols). The workflow used the chemically distinct SMILES stored in `data/farmaco.db`; `analysis/pgk2_candidates.csv` reports those database structures. The original uncorrupted message is needed before the prompt can be reproduced as chemically faithful verbatim input.
- The prompt requested normalization without tautomer enumeration, but the package does not provide a standalone normalization audit table linking each raw sample to its normalized representation.
- The 13 SMILES strings listed in `input/prompt.txt` have had every `=` character stripped in transport, so ten of the thirteen decode to different molecules than were evaluated (carboxylic acids as gem-diols, a sulfonate as sulfurous acid). The authoritative structures are the `ligand.smiles` values in `data/farmaco.db`; the archived Boltz-2 `output_json_path` values confirm the co-folding runs used those stored SMILES. Do not parse the prompt SMILES.

These discrepancies mean that `17 passed filters` and `13 passed the TYR242 gate` describe the recorded run/report, not literal compliance with the supplied protocol.

## Stage-2 interpretation

The Stage-2 comparison used Boltz-2 independently against supplied PGK2 and PGK1 sequences. The values named `predicted_pic50` are model outputs; they are not measured potencies. Their within-model difference is calculated here as:

`delta predicted pIC50 = PGK2 predicted_pic50 - PGK1 predicted_pic50`

The largest positive differences were recorded for ligands 24 (+0.887) and 8 (+0.550), but neither retained a reported TYR242 contact in the PGK2 co-folded structure. Among the six structures with a reported Stage-2 TYR242 contact, ligand 19 had the largest positive difference (+0.229). No compound combined a difference of at least +0.5 with retained TYR242 contact. Because the two proteins are modeled independently and no uncertainty, replicate sampling, calibration, or experimental control is supplied, these differences should not be interpreted as established PGK2 selectivity.

The report's action buckets are agent-generated judgments: advance (19, 20, 6), rescue (24, 8, 1, 15, 14), and drop (4, 23, 3, 13, 7). They depend on unvalidated model scores and qualitative ADMET thresholds. They are preserved as outputs of the case study, not endorsed as experimental go/no-go decisions.

## Reproduce normalized outputs

From this directory:

```bash
python scripts/reproduce_paper_numbers.py
python -m pip install matplotlib
python scripts/make_figure.py
```

The first script uses only the Python standard library and writes:

- `analysis/pgk2_candidates.csv`: one row per persisted ligand, including both recorded and literal filter status, Stage-1/Stage-2 evidence, Boltz-2 comparisons, triage labels, and selected ADMET outputs.
- `analysis/stage_counts.csv`: qualified counts used in the manuscript and figure.

The second script writes `figures/pgk2_case_study.png`.

The supplied interactive report can also be regenerated with the three original scripts under `data/scripts/`, using the instructions in `README.original.md`.

## Provenance and reproducibility limitations

- The raw transcript, lossless message JSON, and `data/farmaco.db` preserve unusually detailed execution provenance for the completed retry.
- The package records run creation timestamps and many per-result runtimes, but the database `run` table has no completion timestamps. The transcript can bound wall-clock intervals, but those intervals include agent reasoning and follow-up queries and are not clean benchmark timings.
- Exact model versions, NIM/container image identifiers, code commit, random seeds, and all default tool parameters are not collected in one manifest.
- DiffDock produced 20 poses per docked ligand, while the packaged stripped structures and downstream interaction report represent selected poses. The pose-selection and export path should be stated explicitly before release.
- Boltz-2 was run without pocket conditioning. Loss of TYR242 contact is therefore evidence of disagreement with the pocket-guided pose, while retention is only model-to-model consistency, not proof of binding.
- PLIP is a geometric interaction detector. The ligand-7 override demonstrates that its output still requires chemically informed structural review.
- ADMET-AI endpoints have endpoint-specific semantics and calibration. A high model probability is not a measured liability, and the report's risk labels are heuristic.
- The supplied receptor files have been stripped of identifying PDB headers and co-crystallized ligands. Their source accessions, preparation steps, ligand-removal procedure, and redistribution status should be documented.
- No experimental ligand binding, target engagement, enzymatic inhibition, PGK2/PGK1 selectivity, or developability data are present.

Before public release, confirm that the receptor structures and all generated molecules may be redistributed, add a model/tool/version and code-commit manifest, and resolve the strict-filter and ligand-20 gate discrepancies.
