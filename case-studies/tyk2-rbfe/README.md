# TYK2 relative binding free energies: single edge, network design, and first batch

This directory holds the raw data of two El Agente Fármaco sessions (2026-09-29, `gpt-5.5`, Fármaco
Atlas database enabled) that exercise the Opal relative binding free energy (RBFE) integration on
the TYK2 congeneric series:

- **Pair** (4 turns, 15:27–19:36 UTC): one RBFE edge, `lig_jmc_23 → lig_jmc_27`, submitted with
  prescribed cost-conscious settings, collected in later turns, then compared with DiffDock and
  Boltz-2 on the same two ligands.
- **Network** (3 turns, 16:53–19:41 UTC): an RBFE network proposed for 13 ligands and presented for
  review before any simulation, followed by submission and collection of six edges.

Both sessions use the asynchronous job model: a submission call returns durable job records without
waiting, and a later turn collects the results with `opal_collect`. The operator prompts after the
first turn in each session ask only for status checks or for a follow-up comparison.

The RBFE values here are short-simulation estimates, not measurements. The experimental ΔΔG values
used for comparison come from published TYK2 Ki values (see *Reference data*); they were **not**
shown to the agent in either session.

## Input

- `input/prompts/pair.md` and `input/prompts/network.md`: the first-turn instructions, verbatim, and
  the file lists uploaded with them. The follow-up prompts are recorded in `log/*/history.json` and
  `analysis/llm_costs_per_turn.csv`. The pair prompt refers to a collaborator's recommended
  benchmarking settings ("Anu's recommended cost-conscious benchmarking settings") and states them
  explicitly: one protocol repeat, 0.5 ns equilibration, 2 ns production.
- Structures: one TYK2 protein PDB (288 residues, ACE/NME-capped, crystallographic waters) and
  13 posed ligand SDFs in the receptor frame. The uploaded files are in `data/pair/` and
  `data/network/`; the protein file is byte-identical in both sessions.

### Reference data

- `input/reference/tyk2_ligands.yml`: experimental Ki (with reported error and source DOI) for all
  13 ligands, from Liang et al., *Eur. J. Med. Chem.* 2013, 67, 175–187
  (doi:10.1016/j.ejmech.2013.03.070; `lig_ejm_*`) and Liang et al., *J. Med. Chem.* 2013, 56,
  4521–4536 (doi:10.1021/jm400266t; `lig_jmc_*`).
- `input/reference/tyk2_rbfe_edges.yml`: an 18-edge reference network planned with OpenFE's LOMAP
  mapper and scorer. The network prompt told the operator not to upload it, so the agent designed
  its network independently.

Both files, the protein, and the ligands come from the Opal ABFE/RBFE validator bundle provided by
Azulene Labs, which draws on the TYK2 system of the OpenFE/OpenFF protein–ligand benchmark.

## Directory layout

- `log/pair/`, `log/network/`: the execution records of the two sessions. `history.json` covers
  every turn, message, tool call, and tool result. `costs_all_turns.json` and
  `tool_calls_all_turns.json` break costs, tokens, and call arguments down per turn, and
  `metadata.json` holds the LangSmith and Logfire trace ids. `prompt.md`, `final_response.md`,
  `costs.json`, `tool_calls.json`, and `latest_turn.json` describe the last turn only.
- `data/pair/`: the working directory as the session left it. It contains `farmaco.db` (the Opal
  job, its result with the replica-exchange transition matrices, and the DiffDock and Boltz-2
  metrics) and `sqltools/` (the two RDKit conformers, 40 DiffDock poses, the Boltz-2 outputs, and the
  cached MSA).
- `data/network/`: the same for the network session. `farmaco.db` holds the six Opal jobs and the
  five completed results: ΔΔG, uncertainty, and the complex and solvent replica-exchange statistics.
  Opal's per-job result archives, which hold the simulation outputs, are not included. Each full
  bundle (95–104 MB) exceeded Opal's 50 MB storage limit, so Opal published a truncated
  `results.zip` of about 41 MB without the two `checkpoint.chk` files. Only its download link is
  recorded; the agent did not download it. The pair job ran with `keep_dirs=false` and has no
  archive.
- `analysis/`: CSV tables rebuilt by the script.
- `scripts/reproduce_paper_numbers.py`: standard library only. It rewrites `analysis/` and
  re-derives each number below, printing `MISMATCH` on any disagreement.

Experimental ΔΔG(A→B) = RT ln(Ki,B / Ki,A) at 298.15 K. Uncertainties are propagated from the
reported Ki errors. Negative ΔΔG favours B in both the calculations and the experiment.

## Pair session

| Turn | Prompt | Outcome |
|---|---|---|
| 1 | submit one RBFE job with the stated settings | inputs inspected; target, ligands, protein and poses registered; one job submitted (`protocol_repeats=1`, 0.5 ns / 2 ns, protonation at pH 7.4) |
| 2 | "Can you check the status?" | `running` |
| 3 | "Did the calculation finish?" | `completed`, ΔΔG = −0.278 kcal/mol, no uncertainty returned (single repeat) |
| 4 | "Can you compare to related metrics by DiffDock and Boltz-2?" | FASTA extracted from the PDB and stored on the target; conformers generated; DiffDock and Boltz-2 run as two subset workflows |

`analysis/pair_method_comparison.csv`:

| Method | Metric | lig_jmc_23 | lig_jmc_27 | Favours |
|---|---|---:|---:|---|
| Opal RBFE | ΔΔG(23→27), kcal/mol | 0 | −0.278 | 27 |
| DiffDock | best pose confidence | 0.305 | 0.492 | 27 (pose confidence, not affinity) |
| Boltz-2 | predicted pIC50 | 6.797 | 6.613 | 23 |
| Boltz-2 | binding probability | 0.750 | 0.664 | 23 |
| Experiment | Ki, nM | 2.5 ± 0.75 | 5.1 ± 1.5 | 23 |

The experimental difference is +0.42 ± 0.25 kcal/mol in favour of `lig_jmc_23`. The RBFE estimate
has the opposite sign, with an absolute error of 0.70 kcal/mol. The Boltz-2 pIC50 difference
corresponds to an energy-equivalent estimate of +0.25 kcal/mol at 298.15 K and matches the
experimental direction. The agent's own summary called the evidence mixed and the two ligands "approximately tied", and suggested longer RBFE repeats or
experimental data to separate them. That was the appropriate reading: both the experimental and
the predicted differences are below the typical accuracy of RBFE.

The conventional pIC50 values above are calculated as `6 - affinity_pred_value` from the
archived API responses (equivalently, `6 - binding_affinity` in the database). The service's
`affinity_pic50` values, 9.2709375 and 9.020515625, already include a factor of 1.364 and were
copied into the historical database metric `predicted_pic50`, labelled pIC50. The analysis
now derives conventional pIC50 from the raw prediction and applies RT ln(10) once to its
difference. The original responses, database, and conversation logs remain unchanged;
the historical agent response therefore still contains the old scale and +0.34 estimate.
This IC50-derived energy equivalent is not a measured binding free-energy difference or
an RBFE result.

DiffDock re-docked the RDKit-generated conformers against the whole protein rather than scoring the
supplied poses, and Boltz-2 co-folded from sequence and SMILES. Neither follow-up used the uploaded
binding poses.

## Network session

**Turn 1 (proposal, no submissions).** The agent parsed all 13 ligands and computed ECFP4 Tanimoto
similarities, RDKit MCS sizes, common-core RMSDs in the supplied pose frame (0.01–0.12 Å on the
proposed edges), and a steric check (no heavy-atom contact below 2.2 Å). It proposed a pose-aware
MCS/Tanimoto network "equivalent in spirit to a LOMAP-style design". The proposal had 12 initial
edges forming a spanning tree and 7 optional cycle-closure edges. The answer marked which
assessments were computed and which were expert judgment, and flagged the acyclic↔cyclic bridge
(`ejm_43–ejm_46`), the urea and carbamate linker changes (`ejm_54`, `ejm_55`), ring-size changes,
and the chiral substituted cyclopropanes for expert review.

Against the withheld 18-edge LOMAP reference, 6 of the 12 initial edges and 3 of the 7 optional
edges also appear in the reference (`analysis/network_edges_agent_vs_reference.csv`). The agent's
network links the two series through `ejm_43–ejm_46–jmc_23`. The reference links them through
`ejm_31` and `ejm_42` hub edges to the cyclic ligands.

**Turn 2 ("Can you submit the first 6 most interesting calculations?").** The agent submitted the
first six rows of its initial edge table, a star from `lig_ejm_42` to `ejm_31`, `ejm_43`, `ejm_50`,
`ejm_55`, `ejm_54`, and `ejm_45`, as one subset workflow. It did not specify simulation lengths. The
jobs therefore ran with the tool defaults: 0.005 ns equilibration, 0.01 ns production, three repeats,
pH 7.0. The agent reported these effective settings in its answer.

**Turn 3 ("Check if the calculations are ready.").** One `opal_collect` call returned five completed
edges and one failure. The agent labelled the values triage-level.

`analysis/network_star_rbfe_vs_experiment.csv`:

| Edge (from ejm_42) | RBFE ΔΔG | Uncertainty | Experimental ΔΔG | Error |
|---|---:|---:|---:|---:|
| → ejm_31 | −1.06 | 0.87 | +0.24 | −1.30 |
| → ejm_43 | +2.20 | 1.22 | +1.53 | +0.67 |
| → ejm_50 | +0.50 | 0.72 | +0.81 | −0.31 |
| → ejm_55 | failed | — | +0.58 | — |
| → ejm_54 | −0.05 | 0.81 | −0.75 | +0.70 |
| → ejm_45 | +2.86 | 0.65 | +0.23 | +2.63 |

All values are in kcal/mol. Across the five completed edges, the mean unsigned error is
1.12 kcal/mol and the RMSE is 1.39 kcal/mol. Four of five signs are correct, and four of five
estimates lie within twice their reported uncertainty of experiment. The largest error is the
cyclopropylmethyl growth to `ejm_45`, overestimated by 2.6 kcal/mol. The `ejm_42 → ejm_55`
(propanamide CH₂ → methyl-carbamate O) job failed with
`Propagating replica 7 at state 7 resulted in a NaN!`. The agent had rated this edge "moderate" and
recommended review of its heteroatom mapping.

## LLM accounting

`analysis/llm_costs_per_turn.csv` breaks these totals down per turn. LLM costs exclude Opal, NVIDIA
NIM, and other service costs.

| Session | Turns | Tool calls | LLM calls | Tokens | LLM cost (USD) |
|---|---:|---:|---:|---:|---:|
| Pair | 4 | 29 | 38 | 344,656 | 0.73 |
| Network | 3 | 25 | 24 | 396,404 | 0.95 |

## Limitations

- The network batch used 10 ps of production per replica, the tool default, because the agent did
  not request longer simulations. These are smoke-test lengths, far below production RBFE practice,
  so the star results show that the workflow runs end to end. They do not assess Opal's accuracy.
- The pair estimate comes from a single repeat, so Opal returned no uncertainty.
- The six submitted edges form a star with no cycles, so none of the proposed cycle-closure checks
  could be evaluated.
- "Most interesting" was interpreted as the first six rows of the initial edge table. The agent did
  not re-rank edges by expected information gain.
- Only relative calculations are included. The absolute binding free energy tool
  (`opal_abfe_submit`) was not exercised in these sessions.
- An earlier Opal session on the same day (trace `01a0edb8`, 2026-09-29 15:12 UTC) failed inside
  the service container with `ModuleNotFoundError: No module named 'azulene'` because a client
  package was missing. It is not included.
- n = 6 edges is far too few for accuracy statistics. The MUE and RMSE above describe this batch only.
