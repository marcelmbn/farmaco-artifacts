# 3D shape and pharmacophore comparison: three agent architectures, one model

This directory holds the raw data of three runs given the **same** instruction — generate 3D
conformers for a 50-compound library and rank DRUG-002 to DRUG-050 by shape and pharmacophore
(color) overlay against DRUG-001, aspirin — under three agent architectures. All three ran on
2026-10-07 with the same model, `gpt-6-sol`, and each finished in a single user turn.

- **Mode A, Fármaco database** (14:07:55 UTC): El Agente Fármaco with the Fármaco Atlas database.
  The agent imports the CSV, runs conformer generation and the shape comparison as two
  subset-scoped `db_run_workflow` calls, and reads the scores back with SQL.
- **Mode B, plain tool calls** (15:22:46 UTC): the same harness and underlying RDKit tool code with
  the database disabled. Each comparison is one `raw_shape_feature_compare` call whose JSON result
  enters the model's context.
- **Standalone Codex** (15:02:14 UTC): a general-purpose coding agent (Codex CLI in a sandboxed
  workspace with network access) with no Fármaco tools. It installs its own environment and writes its
  own code.

Everything here is computational. Shape and color scores are RDKit overlay similarities, not
binding or activity predictions.

## Input

- `input/prompt.md`: the verbatim instruction, identical in all three runs.
- `input/ligand_library_sample.csv`: the 50 compounds (`Compound_ID`, `Drug_Name`, `smiles`).

## Directory layout

- `log/modeA/`, `log/modeB/`: `history.json` (every message, tool call and tool result),
  `tool_calls.json`, `final_response.md`, and `metadata.json` / `summary.json` / `costs.json` with
  timings, token counts, cost, and LangSmith and Logfire trace ids.
- `log/codex/`: the Codex record — `events.jsonl` (the JSON event stream), `tool_calls.json`,
  `final_response.md`, `costs.json` (per-call usage from the Codex session file, priced at API
  rates), `command.json`, `codex_run.json`, and launcher logs.
- `data/modeA/`: `farmaco.db` exactly as the run left it, the 50 conformer SDFs, and the reference
  geometry file.
- `data/modeB/`: the working directory — 50 conformer SDFs in `ligand_3d/`, the ranked CSV, and
  the overlay SDFs and per-call result JSONs that reached the local workspace (see *Limitations*).
- `data/codex/`: the working directory without its Python environment and caches — the generated
  `AGENTS.md` instructions, `shape_compare.py` as the agent wrote it, the 491-conformer SDF, the
  ranked CSV, and `shape_comparison_method.json`.
- `analysis/reference_ranking.csv`: an independent, conformer-converged reference ranking (below).
- `analysis/mode_comparison.csv`, `analysis/rankings.csv`: rebuilt by the script.
- `scripts/reference_overlay.py`: RDKit and Open Babel; writes the reference ranking (about 2 min).
- `scripts/reproduce_paper_numbers.py`: standard library only. Re-derives every number below and
  prints `MISMATCH` on any disagreement between a delivered table and the run's persisted results.
- `repeats/rep1/` to `repeats/rep3/`: three further runs of each architecture (see *Repeated
  runs*), each as `<run>/log/` (run record, cost record, and the judge's `judgment.json`) and
  `<run>/data/` (working directory without Python environments, caches, or the generated
  `AGENTS.md`). The NVIDIA NIM key that the Codex instructions carried is replaced by
  `nvapi-REDACTED` in the Codex event logs.
- `scripts/repeated_runs.py`: standard library only. Writes `analysis/repeated_runs.csv` (per run)
  and `analysis/repeated_runs_summary.csv` (mean, standard deviation, coefficient of variation).

## What the three runs did

| | Mode A (database) | Mode B (plain tool calls) | Standalone Codex |
|---|---:|---:|---:|
| User turns | 1 | 1 | 1 |
| Wall clock | **132 s** | 334 s | 660 s |
| LLM calls | 21 | 12 | 30 |
| Tool calls | 15 | 55 | 24 |
| Input tokens | 93,547 | 211,862 | 539,348 |
| Cached input tokens (included above) | 28,104 | 82,797 | 489,600 |
| Output tokens | 4,545 | 9,764 | 8,834 |
| Total tokens | **98,092** | 221,626 | 548,182 |
| LLM cost (USD) | **0.18** | 0.37 | 0.29 |
| Conformers per probe / per aspirin | 1 / 1 | 1 / 1 | 10 / 3 |
| Compounds ranked | 49 / 49 | 49 / 49 | 49 / 49 |
| Delivered table matches persisted results | yes | yes | yes |

**Mode A** issued two workflow calls for the scientific work: one generated a conformer for each of
the 50 imported ligands, and one compared the 49 probes against aspirin. Both wrote their results,
structures and metrics into `farmaco.db`; the agent never saw an individual overlay payload, and
assembled the ranked table with one SQL query. Mode A's counts include six calls made inside the
workflow tool: a parameterization agent per workflow call and a subset-selection agent that picks
the ligands to process. These pydantic-ai agents are traced through Logfire, whose price table has
no `gpt-6-sol` entry and records their cost as zero; the scripts price them at the `gpt-6-sol` API
rates (USD 2.00, 0.20, and 10.00 per million input, cached input, and output tokens).

**Mode B** generated conformers with RDKit in its Python tool, fell back to
`raw_generate_ligand_conformer` for codeine, and issued 49 individual `raw_shape_feature_compare`
calls — one JSON result per compound in its context. To write its ranked CSV it then re-typed all
49 score triples from its context into a Python call. That accounts for more than twice the token
count and cost of mode A on the same model and the same underlying tool code.

**Codex** spent its first calls creating a virtual environment and installing RDKit, wrote a
151-line `shape_compare.py`, and needed three versions of it: the first run stopped when MMFF optimization of an atorvastatin
conformer did not converge, the second when codeine failed to embed, an interactive embedding
attempt on codeine was interrupted after hanging, and codeine was finally embedded with Open Babel. Its context grew with every call (9.6 k input tokens on the first call, 23.6 k on
the last). Prompt caching covered 91 % of its input tokens, which is why its cost lies between
modes A and B despite the largest token count. Its runtime is five times that of mode A.

## Evaluation quality

All three delivered tables are complete (49 of 49 probes, correct names), internally consistent
(shape + color = combined), sorted, and agree to their four-decimal rounding with what each run
persisted: `farmaco.db` for mode A, the 49 raw tool results in `history.json` for mode B, and the
ranked CSV for Codex. Mode B's re-typed CSV also reproduces its tool results exactly. None contains
a transcription error.

To measure ranking quality, `scripts/reference_overlay.py` recomputes the task with the same
scoring function as all three runs (RDKit `rdShapeAlign.AlignMol`, heavy atoms, color features,
`opt_param` 0.5, combined = shape + color) but far more conformational sampling: up to 30
ETKDGv3/MMFF94 conformers per probe against 10 aspirin conformers, keeping the best combined score.
Codeine does not embed with ETKDG in RDKit 2025.09 and receives one Open Babel conformer, as in the
Codex run.

| Against the reference ranking | Mode A | Mode B | Codex |
|---|---:|---:|---:|
| Spearman ρ | 0.917 | 0.944 | 0.977 |
| Kendall τ | 0.767 | 0.810 | 0.903 |
| Top-10 overlap | 7 | 7 | 9 |
| Top-ranked compound (salicylic acid) | ✓ | ✓ | ✓ |
| Three lowest (atorvastatin, simvastatin, imatinib) | ✓ | ✓ | ✓ |
| Mean combined-score deficit | 0.086 | 0.083 | 0.022 |

All three runs rank salicylic acid first and the same three large compounds last. The remaining
differences follow conformational sampling rather than architecture: modes A and B overlaid one
conformer per compound — a choice the agent made, since the conformer workflow accepts more — and
so score below the best attainable overlay, whereas Codex took the best of 30 conformer pairs per
probe and comes closer to the reference, which uses the same best-of-pairs procedure with more
pairs. Between the two single-conformer runs, the database-backed run matched the plain-tool-call
ranking quality (ρ 0.917 against 0.944, identical top-10 overlap) at 39 % of the wall clock, 44 %
of the tokens and 49 % of the cost.

## Repeated runs

To sample run-to-run variation, the same prompt and input were run three more times per
architecture on 2026-10-07 between 17:34 and 18:54 UTC, interleaved (A, B, Codex, A, B, Codex, …)
with Fármaco's `eval/scripts/compare_modes.py --runs` workflow. All nine runs completed in one
user turn and delivered a complete, internally consistent 49-compound table. Each run was also
scored by a blinded reviewer: a separate Codex session (`gpt-6.1-sol`, high reasoning effort)
that saw the task, the final answer, and a copy of the working directory including `farmaco.db`,
but not the architecture, cost, or duration, and could recompute results itself.

| Mean ± SD over 3 runs (CV) | Mode A (database) | Mode B (plain tool calls) | Standalone Codex |
|---|---:|---:|---:|
| Wall clock (s) | **158 ± 45** (29 %) | 397 ± 45 (11 %) | 448 ± 92 (20 %) |
| Total tokens | **110,117 ± 8,986** (8 %) | 262,439 ± 40,785 (16 %) | 823,980 ± 463,469 (56 %) |
| Cached share of input tokens | 30 ± 2 % | 45 ± 6 % | 95 ± 2 % |
| LLM cost (USD) | **0.204 ± 0.018** (9 %) | 0.384 ± 0.062 (16 %) | 0.338 ± 0.130 (39 %) |
| Conformers per compound | 1 | 1 | 8–20 |
| Spearman ρ to reference | 0.920 ± 0.010 | 0.929 ± 0.017 | 0.931 ± 0.078 |
| Top-10 overlap with reference | 7.3 ± 0.6 | 7.3 ± 1.2 | 8.3 ± 0.6 |
| Salicylic acid ranked first | 1 of 3 | 2 of 3 | 3 of 3 |
| Reviewer score (0–10) | 9.7 ± 0.6 | 8.0 ± 1.0 | 9.0 ± 0.0 |
| Reviewer verdicts | 3 pass | 2 pass, 1 partial | 3 pass |

Token and cost totals cover every LLM call, including the five or six calls per mode A run made
inside the workflow tool (7–10 k tokens), priced as in the single-run table above.

The efficiency ordering of the first runs holds: mode A was fastest and cheapest in every
repetition and used the fewest tokens, at less than half the tokens and about half the cost of
mode B. Codex varied most: its token count ranged from 382 k to 1.31 M depending on how many
script revisions it needed. Most of these tokens are context re-sent with every call and served
from the prompt cache (92–97 % of input tokens, against 28–32 % for mode A and 41–52 % for
mode B), which is billed at a tenth of the fresh-input rate; Codex therefore cost less than mode B
despite three times the tokens. Ranking quality was similar on average; the single-conformer runs
of modes A and B agreed with the reference with little spread, whereas Codex, which chose between
8 and 20 conformers per compound, ranged from ρ = 0.84 to 0.98. With one conformer per compound,
the top rank is sensitive to the generated geometry: three of the six single-conformer runs placed
metronidazole or paracetamol above salicylic acid. In all three Codex repeats the combined score
is the mean of shape and color rather than their sum, which leaves the ranking unchanged.

The reviewer flagged only reproducibility details for mode A (conformer settings not recorded),
missing overlay records for DRUG-042 to DRUG-050 in one mode B run (the scores could not be
verified from the saved files), and stale or inconsistent metadata in the Codex overlay files.

## Limitations

- The detailed single-run comparison above uses one run per architecture; *Repeated runs* adds
  three runs each, still too few for firm statistical statements.
- The blinded reviewer is a language model from the same family as the agents and scored each run
  once.
- The reference is a better-sampled solution of the same scoring function, not ground truth; it
  favours runs that searched more conformers by construction.
- Wall clock includes service and environment overheads specific to each setup, notably Codex's
  dependency installation.
- Mode B's last 12 per-call result JSONs (DRUG-039 to DRUG-050) and 11 of its overlay SDFs are
  absent from the local working directory, although the tool results themselves are complete in
  `log/modeB/history.json`; the ranking and this comparison do not depend on those files.
- An earlier mode-A attempt at 14:00:52 UTC lost its HTTP stream (`ChunkedEncodingError: Response
  ended prematurely`) before completing and is not included.
- An earlier comparison of this task in the manuscript used `gpt-5.5` for both Fármaco modes; the
  three runs here replace it with a single model across all architectures.
