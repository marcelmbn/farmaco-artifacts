# STK17B (DRAK2) Boltz-2 ranking: database-backed vs. plain tool calls

This directory holds the raw data of two El Agente Fármaco runs that were given the **same**
instruction — rank 256 ligands against STK17B/DRAK2 with Boltz-2 and profile the top five poses —
under the two agent configurations the benchmark harness supports:

- **Mode A** (2026-09-20, 17:05:21 UTC): the Fármaco Atlas database. Tools run as subset-scoped
  workflows, write their results into `farmaco.db`, and the agent reads them back with SQL.
  One turn.
- **Mode B** (2026-09-21 18:44:39 – 2026-09-22 12:32 UTC): no database. The agent calls the same
  underlying services as plain per-ligand tool calls and carries every returned JSON payload in its
  context. Six turns: the initial instruction plus five operator prompts.

Both runs completed all 256 predictions and profiled five poses with PLIP. They did not do the same
amount of work to get there, and they did not ask Boltz-2 for the same thing — see *Sampling
settings* below.

Everything here is computational. The Boltz-2 `predicted_pIC50` and `binding_affinity` values are
model outputs, not measurements, and no compound in this set was synthesized or assayed.

## Input

- `input/prompt.md`: the verbatim instruction, identical in both runs.
- `input/Reductive_Amination_Ligands.csv`: the 256 ligand SMILES, one column, no header metadata.
- Target: STK17B (DRAK2), PDB **6ZJF**, fetched by the agent at run time.

## Directory layout

- `log/modeA/`: the lossless execution record of the single-turn run — `history.json` (every
  message, tool call, and tool result), `tool_calls.json` (call arguments), `final_response.md` (the
  answer as delivered), and `metadata.json` / `summary.json` / `costs.json` with timings, token
  counts, cost, and the LangSmith and Logfire trace ids.
- `log/modeB/`: the same record for the six-turn session. `history.json` is cumulative over all six
  turns and `final_response.md` is the answer to the last one; the per-turn prompts, costs, token
  counts and call arguments are under `log/modeB/turns/01…06/`.
- `data/modeA/`: `farmaco.db` exactly as the run left it, plus `sqltools/` with every file the tools
  wrote: the 256 Boltz-2 complex mmCIFs and per-prediction NIM response JSONs, the cached MSA
  alignment, the downloaded 6ZJF structure, and the five mmCIF-to-PDB conversions PLIP consumed.
- `data/modeB/`: the whole working directory of the no-database run — its 256 poses and response
  JSONs, the five converted PDBs, the five PLIP outputs, the MSA alignment, and the workspace-private
  `msa_cache.db`.
- `analysis/`: normalized CSV tables rebuilt from `data/` and `log/` by the script.
- `scripts/reproduce_paper_numbers.py`: standard library only. Rewrites every table in `analysis/`
  and re-derives each number reported below, printing `MISMATCH` on any disagreement.

## What the two runs did

| | Mode A (database) | Mode B (plain tool calls) |
|---|---:|---:|
| Boltz-2 predictions completed | **256 / 256** | **256 / 256** |
| Turns (operator prompts) | **1** | **6** |
| Calls lost to `MSA Search failed with status 429` | 0 | 0 |
| MSA searches issued | 1 | 1 |
| Boltz-2 `recycling_steps` / `sampling_steps` / `sampling_steps_affinity` | 3 / 50 / 50 | 1 / 10 / 10 |
| Boltz-2 step wall clock | 6,893 s (26.9 s per prediction) | 9,651 s (37.7 s per prediction) |
| Turn wall clock, summed | 7,397 s | 11,537 s |
| LLM calls | 51 | 40 |
| Tool calls | 29 | 284 |
| Tokens | 467,408 | **4,426,821** |
| Cost (USD) | 1.23 | **6.61** |
| Ligands in the delivered ranking | 256 | 256 |
| Mean Boltz-2 confidence | 0.908 | 0.499 |
| Mean complex pLDDT | 0.892 | 0.468 |
| Poses profiled with PLIP | 5 | 5 |

Mode A issued one `db_run_workflow` call for the Boltz-2 step. The workflow resolved the 256
protein–ligand pairs with a single SQL subset query, ran the predictions, and wrote 256 results,
3,072 metrics, and 256 structures into the database; the agent never saw an individual prediction
payload. Mode B issued one `raw_boltz2_predict` call per ligand — 256 of the 284 tool calls in the
session — and received one JSON payload per ligand into its context. That is where the token
difference comes from: 4.43 M tokens against 467 k for the same screen, and $6.61 against $1.23.

The context load also shows up as *stalling*. Mode B stopped short of 256 ligands four times and
had to be restarted by the operator (`Complete the Boltz-2 runs for ligands 18–256.`, then
`Continue until you have all 256 ligands.` twice), and when asked whether it had done the top-five
interaction analysis it answered no and had to be told `Then do it now.` Turn 5 of the session spent
195,089 tokens on that one-sentence answer and made no tool call at all. Mode A delivered the whole
screen, the ranking and the PLIP profiles in one turn.

## Sampling settings: the two runs are not equivalent

Every one of mode B's 256 calls passed `recycling_steps=1`, `sampling_steps=10` and
`sampling_steps_affinity=10` — the minimum each field allows. Mode A used the tool defaults, 3 / 50 /
50. The agent chose those values itself; nothing in the prompt asked for them.

The predictions degrade accordingly. Mean Boltz-2 confidence falls from 0.908 to 0.499 and mean
complex pLDDT from 0.892 to 0.468 over the same 256 ligands, the same target, and the same MSA
(`data/modeA/sqltools/msa_search/` and `data/modeB/` hold byte-identical `.a3m` files). The two
rankings correlate only loosely, Spearman ρ = 0.581: mode B's top ligand is mode A's rank 13, and
mode A's top ligand is mode B's rank 3.

**Mode B's structures should not be read as poses.** Its five profiled complexes place the ligand
against residues scattered along the whole chain rather than in the ATP site, and PLIP reports no
hinge hydrogen bond in any of them. This is a consequence of the sampling budget, not of the
ligands: mode A's five poses, from the same service and the same alignment, all make a backbone
hydrogen bond to the hinge residue ALA111.

## The MSA, and why the earlier mode-B attempt failed

An earlier mode-B attempt at this prompt (2026-09-21, 13:40:31 UTC, not included here) completed 6
of 12 predictions and stopped: the rest returned `MSA Search failed with status 429`. Mode A caches
the MSA search result in `farmaco.db` (`msacache`, keyed by sequence and search parameters) and all
256 of its predictions reused the single cached 6ZJF alignment, while the no-database configuration
had no cache and ran one MSA search per prediction call, so a parallel burst tripped the upstream
rate limit.

The run recorded here was taken after mode B was given a workspace-private `msa_cache.db` holding
only the MSA cache. One search is issued for the 6ZJF sequence and all 256 predictions record
`msa_status: hit`, so no call was rate-limited. The remaining differences between the two modes are
the ones tabulated above.

## Results

`analysis/boltz2_ranking_modeA.csv` and `analysis/boltz2_ranking_modeB.csv` are the two full
256-ligand rankings by descending `predicted_pic50`, with all twelve Boltz-2 metrics per ligand (and,
for mode A, the ligand id in `farmaco.db`). Mode A's top ligand is
`COc1ccc(NCc2ccc3nc(N)sc3c2)c(C(=O)Nc2ccc(Cl)cn2)c1` at predicted pIC50 10.14, over a 10.14–4.95
range; mode B's is `COc1ccc(NCc2cccc(NS(C)(=O)=O)c2)c(C(=O)Nc2ccc(Cl)cn2)c1` at 9.39, over
9.39–5.24.

`analysis/plip_interactions_modeA.csv` and `analysis/plip_interactions_modeB.csv` hold every PLIP
contact for the five profiled poses of each run, one row per interaction with residue, type,
distance, and donor angle. All five mode-A poses make a backbone hydrogen bond to ALA111 and the top
pose adds one to GLU109; across the five poses PLIP reports 38 hydrophobic contacts, 14 hydrogen
bonds, 4 π-cation contacts, and 3 halogen bonds. Mode B's five poses give 61 hydrophobic contacts
and 17 hydrogen bonds, none of them to the hinge, plus no π-stacking, salt bridges or halogen bonds.

## Limitations

- The two runs did not ask Boltz-2 for the same computation. Mode B's sampling budget is a fifth of
  mode A's on every knob, so its metrics and poses are not a like-for-like structural comparison —
  only the harness-level quantities (tokens, cost, calls, turns) compare directly.
- Mode B's summed wall clock covers six turns issued over two days; the gaps between turns, where
  the session waited for an operator, are excluded from it and from the Boltz-2 step figure.
- Neither run's top five contains a π–π stacking contact.
- Two of the 256 SMILES strings in mode A's rendered answer are mis-transcribed — they carry
  mismatched ring-closure digits and match no ligand in the database. Their metrics are correct and
  every other reported value agrees with `farmaco.db`; the database, not the answer text, is the
  authoritative record. `scripts/reproduce_paper_numbers.py` names both strings.
- Boltz-2 ran with one diffusion sample per ligand in both modes; no pose refinement, no replicate
  predictions, and no experimental data are included.
