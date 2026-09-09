# PGK2 co-crystal-pocket pilot (v10) — handoff package

Small pilot run of a DiffDock + PLIP (Stage 1) → Boltz-2 co-folding + ADMET (Stage 2)
triage pipeline for PGK2-selective (vs. PGK1) hit finding, scoped to the co-crystal
pocket only. 25 molecules generated, 13 passed Stage 1 (TYR242 gate), all 13 carried
through Stage 2.

Final report: **`pgk2_docking_hits.html`** — open directly in a browser, no server or
external files needed (all data/structures/3D-viewer JS are embedded inline).

## Folder structure

```
input/     what was fed to the agent: target FASTA + receptor PDB (PGK2, PGK1)
           and the exact prompt text (prompt.txt) that produced this run
log/       the agent's full execution transcript for this run
           - agent_transcript.md   human-readable (tool calls/results/reasoning)
           - agent_messages_raw.json  same content, raw/lossless
data/      all data + structures the report is built from, plus the generator
           scripts (see "Reproducing the report" below)
```

Note: this run went through two chat attempts on the agent platform — an earlier
one that was killed mid-execution and restarted from scratch, and this completed
retry. Only the retry's input/log are included here since it is the sole source of
every result in the report; the killed attempt contributed nothing to the data.

## Method summary

- Targets: human PGK2 (chain A) and human PGK1 (chain A), uploaded as FASTA + receptor PDB.
- Stage 1 (per molecule): generate at the co-crystal pocket (`pocketxmol_sample`,
  pocket_coord [52.42, 43.78, 25.95], radius 8.0 Å) → normalize (no tautomer
  enumeration) → SA_Score/QED + hard filters (structural alerts, MW 250-450, cLogP
  1-5.5, TPSA 40-120, HBD<3, HBA<8, rotatable bonds<8, |formal charge|<1) → DiffDock
  vs. PGK2 → PLIP on the rank-1 merged complex. **Gate: PLIP reports an H-bond or
  hydrophobic contact with TYR242.**
- Stage 2 (per Stage-1 passer): Boltz-2 co-folding vs. PGK2 and vs. PGK1 (no pocket
  conditioning in either case) → re-run PLIP on the Boltz-2 PGK2 structure → ADMET-AI.
  Ligand pose RMSD (DiffDock vs. Boltz-2, PGK2) computed via Cα protein alignment
  (`Bio.PDB.Superimposer`) + `AssignBondOrdersFromTemplate` + `rdMolAlign.CalcRMS`
  (in-place, not `GetBestRMS`).
- One Stage 1 "H-bond" (Ligand 7, TYR242) was rejected on manual expert review after
  generation: the acceptor oxygen's lone pairs do not point at the donor, so no
  hydrogen bond is geometrically possible regardless of distance. PLIP's default
  H-bond check only evaluates the donor-side D-H···A angle and does not model
  acceptor lone-pair directionality — this is a known blind spot of the tool, not
  specific to this molecule. Flagged inline in the report rather than silently
  dropped.
- Reading Boltz-2 agreement: Boltz-2 has no pocket-conditioning input, so agreement
  with the pocket-guided DiffDock pose is real positive evidence; disagreement is
  inconclusive, not contradictory. See the note in the report itself for the full
  reasoning — this shaped how the 13 molecules were triaged into Advance/Rescue/Drop.

## Reproducing the report

Dependencies: `rdkit`, `biopython`, `numpy` (stdlib `json`/`html` otherwise).

Run from `data/scripts/`, in order:

```bash
cd data/scripts
python3 gen_svgs.py          # -> data/ligand_svgs.json
python3 align_boltz_full.py  # -> data/structures_boltz2/aligned_*.pdb, aligned_lines_*.json, data/alignment_rmsd.json
python3 build_report.py      # -> ../../pgk2_docking_hits.html
```

All three scripts resolve their inputs/outputs relative to their own location
(`data/scripts/../`), so the package is self-contained — no absolute paths outside
this folder. Re-running produces the same `pgk2_docking_hits.html` at the package
root (verified end-to-end from this exact folder before handoff).

`data/farmaco.db` is a copy of the pipeline's own SQLite run/result/metric log
(every tool call, its parameters, and its raw output) — useful for tracing any
specific number in the report back to the exact tool invocation that produced it.
