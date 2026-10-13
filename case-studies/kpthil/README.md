# Dimeric KpThiL: prospective ligand selection and generative continuation

This package contains two interactive El Agente Fármaco sessions on the unpublished experimental
structure `KpThiL_refine_011.pdb`: an initial TPS-pocket analysis and selection of 50 Enamine-catalogue
compounds, followed by a separate chat generating 10 PocketXMol molecules and searching for PrexSyn
analogs. Both complete saved execution records and both complete working directories were recovered
from `mueller@goethe`. The initial session has 16 turns; the continuation has 7.

These are prospective computational suggestions. No screening measurements, experimentally validated
hits, or binding-affinity estimates are included. Catalogue identifiers and vendor links record what
the original lookups returned; present-day stock or delivery was not checked.

## Sources and layout

The source exports are under
`~/source/elagente-demo/ElAgente/ElAgenteFarmaco/eval/prompt_outputs/` on `goethe`:

| Session | Source export | Chat UUID |
|---|---|---|
| Initial | `2026-07-09/01-04-46-ui/` | `65765d9a-5a10-425e-89d4-1c8d9c3d3dd5` |
| Continuation | `2026-07-09/03-12-25-ui/` | `99bf3831-243f-4ae1-a95a-c495e1b11ecc` |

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
- `analysis/`: normalized supplier lookups and all 925 raw hit rows, 40 MolMIM molecules, the
  50-compound selection with descriptors and PAINS results, 10 PocketXMol parents with geometry
  checks, 45 PrexSyn analog hits, turn inventory, run outcomes (including failures), and summary JSON.
- `provenance.json`: original source paths and SHA-256 hashes for every copied source file.
- `manifest.json`: paths, sizes, and SHA-256 hashes for the complete package, excluding the manifest
  itself. Source workspaces are preserved without rewriting database paths or handoff text.
- `scripts/reproduce_paper_numbers.py`: standard-library-only offline extraction and verification.

The two databases are independent snapshots; target, ligand, and run IDs are local to each session.
The continuation carries forward the first session's findings as pasted context, rather than importing
its database or 50-compound set. There are no external working-directory symlinks in this package.
Resolve relative structure paths from `data/initial/` or `data/continuation/`, as appropriate.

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

The manuscript sentence placing all 925 hits before MolMIM should be revised. A supported wording is:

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

## Reproduction and limits

From this directory, run:

```sh
python3 scripts/reproduce_paper_numbers.py
```

The script verifies all 77 copied source files against remote SHA-256 hashes, checks both SQLite
databases and every persisted structure path, rebuilds the prompt extracts and analysis tables, and
checks the counts above. It does not call scientific services or rerun stochastic generation.

The raw exports contain no saved cost reports and their turn `model_name` fields are NULL, so this
package does not infer LLM model, token totals, or costs. Full workspaces include failed/incomplete
outputs such as the seven-byte `KpThiL_initial_findings.md`; use `KpThiL_handoff.md` for the completed
initial report. Both raw handoffs remain unchanged; the audit tables and explanations here distinguish
their recorded results from broader scientific interpretations.
