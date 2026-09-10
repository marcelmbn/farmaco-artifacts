# Agent pipeline, stage by stage

Every intermediate produced by El Agente Fármaco from the single prompt in
Supplementary Note S1. No filtering or curation was applied by us to these files;
they are the agent's own outputs.

| Stage | File | n | What it contains |
|---|---|---|---|
| 1. Generation | `stage1_generated_705.csv` | 705 | Every returned record across **eight sampling batches** (`source_run_id` 2-9; 83-92 records per batch). Of these, 693 have valid descriptors and 656 are unique among the descriptor-valid SMILES; 668 unique SMILES are present if the 12 descriptor-invalid records are included. The table retains the full descriptor and ADMET panel and the hard/soft filter verdicts. |
| 2. Hard filtering | `stage2_filtered_59.csv` | 59 | Survivors of the thirteen-criterion cascade (8.4 % pass rate), same columns |
| 3. Scoring and clustering | `stage3_selected_34.csv` | 34 | Boltz-2 co-folding results plus cluster assignment: `binding_affinity` (raw `affinity_pred_value`), `predicted_pic50` (Boltz-2 native scale), `binding_probability`, `boltz_confidence`, `cluster_id`, `cluster_rank_by_affinity` |
| 4. Vendor mapping | `stage4_chemdiv_hits.csv` | 458 rows | ChemDiv catalogue matches at Tanimoto ≥ 0.7, capped at 50 per query; 20 of 34 selected compounds returned at least one hit |
| 4. Vendor mapping | `stage4_enamine_hits.csv` | 733 rows | Enamine catalogue matches, same settings; 24 of 34 returned at least one hit |

## A note on the affinity scale

`stage3_selected_34.csv` carries **two** affinity columns and they are not on the
same scale:

- `binding_affinity` is Boltz-2's raw `affinity_pred_value`
- `predicted_pic50` is Boltz-2's native `affinity_pic50`, which is an exact
  linear transform of the raw value, `pIC50 = −1.364 × affinity_pred_value + 8.184`

The manuscript uses the **conventional** scale throughout,
`pIC50 = 6 − affinity_pred_value`, which is what appears as
`boltz_pIC50_conventional` in `../data/01_agent_selected_full.csv`. The two
differ by roughly two log units. Anyone recomputing potency statistics from
`predicted_pic50` will not reproduce the manuscript values.

## Funnel

```
10 x 100  sampling calls invoked (prompt requested 700-1,000 ligands)
     705  returned records
     693  descriptor-valid records     (656 unique valid SMILES)
      59  passed the hard filters   (8.4 %)
      34  selected           (20 clusters x 2, less 6 clusters with a single survivor)
      20  with ChemDiv matches
      24  with Enamine matches
```

The prompt requested 700-1,000 novel ligands; the agent resolved this as 100
ligands per sampling call and invoked ten such calls, of which eight registered
ligands (one of the other two was a failed retry, the other produced structures
that were never ingested). The 34 selected fall short of the nominal 40 because
six of the 20 clusters contained only one compound that survived filtering. All
three points are recorded in the archived execution trace and Supplementary
Note S1.
