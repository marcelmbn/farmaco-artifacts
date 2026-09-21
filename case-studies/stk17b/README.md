# STK17B (DRAK2) Boltz-2 ranking: database-backed vs. plain tool calls

This directory holds the raw data of two single-turn El Agente Fármaco runs that were given the
**same** instruction — rank 256 ligands against STK17B/DRAK2 with Boltz-2 and profile the top five
poses — under the two agent configurations the benchmark harness supports:

- **Mode A** (2026-09-20, 17:05:21 UTC): the Fármaco Atlas database. Tools run as subset-scoped
  workflows, write their results into `farmaco.db`, and the agent reads them back with SQL.
- **Mode B** (2026-09-21, 13:40:31 UTC): no database. The agent calls the same underlying services
  as plain per-ligand tool calls and carries every returned JSON payload in its context.

Mode A completed all 256 predictions. Mode B completed 6 of 12 attempted predictions and stopped:
the remaining calls returned `MSA Search failed with status 429`. Both runs then profiled five poses
with PLIP and answered with what they had.

Everything here is computational. The Boltz-2 `predicted_pIC50` and `binding_affinity` values are
model outputs, not measurements, and no compound in this set was synthesized or assayed.

## Input

- `input/prompt.md`: the verbatim instruction, identical in both runs.
- `input/Reductive_Amination_Ligands.csv`: the 256 ligand SMILES, one column, no header metadata.
- Target: STK17B (DRAK2), PDB **6ZJF**, fetched by the agent at run time.

## Directory layout

- `log/modeA/`, `log/modeB/`: the lossless execution record of each run — `history.json` (every
  message, tool call, and tool result), `tool_calls.json` (call arguments), `final_response.md` (the
  answer as delivered), and `metadata.json` / `summary.json` / `costs.json` with timings, token
  counts, cost, and the LangSmith and Logfire trace ids.
- `data/modeA/`: `farmaco.db` exactly as the run left it, plus `sqltools/` with every file the tools
  wrote: the 256 Boltz-2 complex mmCIFs and per-prediction NIM response JSONs, the cached MSA
  alignment, the downloaded 6ZJF structure, and the five mmCIF-to-PDB conversions PLIP consumed.
- `data/modeB/`: the whole working directory of the no-database run — the 6 completed poses and
  their response JSONs, the 6 rate-limit failure JSONs, the converted PDBs, the PLIP outputs, and
  the MSA alignment it downloaded for itself.
- `analysis/`: normalized CSV tables rebuilt from `data/` and `log/` by the script.
- `scripts/reproduce_paper_numbers.py`: standard library only. Rewrites every table in `analysis/`
  and re-derives each number reported below, printing `MISMATCH` on any disagreement.

## What the two runs did

| | Mode A (database) | Mode B (plain tool calls) |
|---|---:|---:|
| Boltz-2 predictions completed | **256 / 256** | **6 / 12 attempted** |
| Calls lost to `MSA Search failed with status 429` | 0 | 6 |
| MSA searches issued | 1 | 12 |
| Boltz-2 step wall clock | 6,893 s (26.9 s per prediction) | aborted |
| Turn wall clock | 7,397 s | 582 s |
| LLM calls | 51 | 26 |
| Tool calls | 29 | 38 |
| Tokens | 467,408 | 667,759 |
| Cost (USD) | 1.23 | 1.02 |
| Ligands in the delivered ranking | 256 | 6 |
| Poses profiled with PLIP | 5 | 5 |

Mode A issued one `db_run_workflow` call for the Boltz-2 step. The workflow resolved the 256
protein–ligand pairs with a single SQL subset query, ran the predictions, and wrote 256 results,
3,072 metrics, and 256 structures into the database; the agent never saw an individual prediction
payload. Mode B issued one tool call per ligand and received one JSON payload per ligand into its
context, which is why it spent more tokens than mode A while finishing 4 % of the work.

The MSA is the mechanism behind the rate-limit failures. The MSA search result is cached in the
database (`msacache`), keyed by sequence and search parameters; all 256 mode-A predictions reused
the one cached 6ZJF alignment (every mode-A result records `msa_status: hit`). Mode B has no
database and therefore no cache, so every prediction call ran its own MSA search. Its first five
calls, issued serially over seven minutes, all succeeded; the last seven arrived as one parallel
burst within 0.8 s of 13:48:36 UTC, and six of those came back rate-limited.

## Results

`analysis/boltz2_ranking_modeA.csv` is the full 256-ligand ranking by descending
`predicted_pic50`, with all twelve Boltz-2 metrics per ligand and the ligand id in `farmaco.db`.
The top-ranked ligand is `COc1ccc(NCc2ccc3nc(N)sc3c2)c(C(=O)Nc2ccc(Cl)cn2)c1` at predicted pIC50
10.14; the range spans 10.14 to 4.95.

`analysis/boltz2_attempts_modeB.csv` lists all twelve mode-B attempts, successful and rate-limited,
with the same metric columns. Mode B's best ligand,
`COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1c[nH]nc1-c1ccccc1`, is rank 58 of 256 in the mode-A ranking. Its
twelve attempts cover rows 1–9 and 33–35 of the input CSV and the six that completed are rows 1–5
and 8, so its table ranks the head of the file, not the library.

`analysis/plip_interactions_modeA.csv` and `analysis/plip_interactions_modeB.csv` hold every PLIP
contact for the five profiled poses of each run, one row per interaction with residue, type,
distance, and donor angle. All five mode-A poses make a backbone hydrogen bond to the hinge residue
ALA111, and the top pose adds one to GLU109; across the five poses PLIP reports 38 hydrophobic
contacts, 14 hydrogen bonds, 4 π-cation contacts, and 3 halogen bonds. Mode B's five poses give 25
hydrophobic contacts, 6 hydrogen bonds, and 1 salt bridge. Neither run's top five contains a π–π
stacking contact.

## Limitations

- The two runs share a prompt but not a ranking: mode B's six ligands are whichever ones its calls
  happened to reach before the rate limit, so its table is not comparable to mode A's top six.
- Mode B's wall clock (582 s) is the time to *fail*, not the time to do the same work.
- Two of the 256 SMILES strings in mode A's rendered answer are mis-transcribed — they carry
  mismatched ring-closure digits and match no ligand in the database. Their metrics are correct and
  every other reported value agrees with `farmaco.db`; the database, not the answer text, is the
  authoritative record. `scripts/reproduce_paper_numbers.py` names both strings.
- Boltz-2 ran with the workflow's default sampling settings; no pose refinement, no replicate
  predictions, and no experimental data are included.
