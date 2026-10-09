# TBXT retrospective computational case study

This directory supports the TBXT pocket A' case study in the El Agente Farmaco manuscript. It contains the supplied agent-pipeline tables, target artifacts, blinded comparison tables, analysis scripts, figures, and the original standalone manuscript material.

The package supports a retrospective **computational** comparison. Neither the agent-selected set nor the expert-selected campaign set currently has experimental binding measurements in this release. The five compounds in `data/03_published_reference.csv` are a separate literature set with reported SPR measurements.

## Directory layout

- `target/`: sequence, prepared 7ZKF receptor, reference ligand, pocket definitions, and pocket-prediction output.
- `pipeline/`: generation, filtering, affinity/clustering, and vendor-search tables in execution order.
- `data/`: normalized tables used for the retrospective comparison.
- `scripts/`: scripts that reproduce the reported summaries and supplied figure.
- `figures/`: combined and component figures supplied with the case-study material.
- `manuscript-source/`: the original standalone case-study draft, prompt supplement, and local bibliography. These preserve the source material and are not the canonical current manuscript text.

## Pipeline counts

The supplied top-level instruction requested 700-1,000 generated ligands. The agent resolved this as 100 ligands per sampling call and invoked ten such calls; eight registered ligands, one was a failed retry, and one produced structures that were never ingested downstream.

| Stage | Count | Qualification |
|---|---:|---|
| Returned generation records | 705 | Eight productive batches, `source_run_id` 2-9 |
| Descriptor-valid records | 693 | 12 records failed descriptor validation |
| Unique descriptor-valid SMILES | 656 | 668 unique SMILES if invalid records are included |
| Passed hard filters | 59 | 8.4% of all returned records |
| Selected cluster representatives | 34 | Six of 20 clusters had one retained member rather than two |
| Queries with ChemDiv matches | 20 of 34 | Similarity search, not binding validation |
| Queries with Enamine matches | 24 of 34 | Similarity search, not binding validation |

## Reproduce the released summaries

From this directory:

```bash
python -m venv .venv
source .venv/bin/activate
pip install pandas numpy matplotlib
python scripts/reproduce_paper_numbers.py
python scripts/make_figure.py
```

The released comparison tables reproduce the docking and similarity summaries below. Purchased-compound descriptor and scaffold summaries are historical manuscript results and cannot be recomputed from the current blinded release:

- 34 agent-selected and 39 structurally available purchased compounds;
- docking Mann-Whitney `U = 561.5`, two-sided `p = 0.26`;
- mean QED 0.69 versus 0.52;
- mean rule-of-five violations 0.06 versus 0.54;
- mean calculated logP 2.84 versus 4.87;
- 34 versus 30 scaffold groups; and
- maximum cross-set Tanimoto similarity 0.302.

The script prints `U=562` because it formats the half-integer statistic with zero decimal places. The underlying value is 561.5. The reported p-value remains 0.26 with standard asymptotic tie and continuity corrections.

## Blinded expert-campaign compounds

The expert-led campaign purchased 40 compounds. Structures were retrievable for 39 when these tables were prepared. The released table uses opaque `Matter-####` accession codes and withholds SMILES, InChI/InChIKey, formulae, supplier identifiers, poses, and the confidential accession-to-structure mapping while experimental validation is in progress.

Do not add the accession-to-structure or accession-to-supplier mapping to this repository, figures, presentations, or Git history unless the authors explicitly lift the embargo.

The purchased-compound CSV contains only `compound_id`, `set`, `vina_7zkf`, `vina_7zk2`, `boltz_pIC50_conventional`, and `boltz_binding_probability`. Per-compound descriptors and scaffold assignments are withheld. Readers can recompute docking and Boltz-2 summaries from the released scores but cannot independently rerun docking, recompute descriptors, or verify scaffold identities for the purchased set. `reproduce_paper_numbers.py` marks unavailable summaries as withheld; `make_figure.py` shows only the agent summaries in the drug-likeness panel. The supplied manuscript figures preserve the original aggregate comparison. The zero-shared-scaffold result was calculated before blinding and is reported as an author-verified derived result.

## Important interpretation and provenance notes

- Docking and Boltz-2 outputs are computational ranking signals, not measured affinities.
- The developability comparison reflects explicit filters in the agent instruction that were not applied in the earlier expert campaign; it is not evidence that agent selection is intrinsically superior.
- The supplied figure's Boltz-2 panel compares 34 agent-selected compounds with the 39 structurally available purchased compounds, the same cohort used in the docking and descriptor panels. `data/02_human_purchased_blinded.csv` mixes two scoring runs: 31 values are from the original campaign and 8 were scored later for this data availability. `data/06_conventional_representatives.csv` holds the 37 pre-purchase cluster representatives, kept here as a separate reference set.
- `pipeline/stage3_selected_34.csv` contains both `binding_affinity` and a backend-native `predicted_pic50` field. The analysis tables use `pIC50 = 6 - affinity_pred_value`, based on interpreting `affinity_pred_value` as `log10(IC50 / micromolar)`. The exact Boltz-2/NIM version should accompany the final release.
- The common redocking used AutoDock Vina 1.1.2, seed 42, exhaustiveness 16, on a 24 A box built from RDKit-embedded (ETKDGv3), MMFF94-minimized conformers.
- The package contains the prepared 7ZKF receptor but not the prepared 7ZK2 receptor, so the complete two-receptor docking calculation cannot currently be rerun from these files alone.
- Target preparation, pocket detection, and every downstream stage are timestamped to the second in the archived chat transcript and the Fármaco Atlas run table (`raw/`).

## Target and analysis files

`target/pocket_definition.csv` records the 7ZKF and 7ZK2 comparison boxes. `target/agent_pocket_definition.json` preserves the agent's ligand-guided pocket assessment. The agent-recommended box is 22 A per side; because no docking was run inside Farmaco, that box was never used, and the retrospective package's docking used a 24 A box throughout.

The normalized analysis tables are:

1. `01_agent_selected_full.csv` - structures, raw agent outputs, common rescoring, and descriptors for 34 selected compounds.
2. `02_human_purchased_blinded.csv` - blinded identifiers and common docking/Boltz-2 scores for 39 purchased compounds.
3. `03_published_reference.csv` - five published structures, common docking scores, and reported SPR Kd values.
4. `04_crossset_similarity.csv` - maximum and mean similarity from each agent compound to the purchased set.
5. `05_within_set_tanimoto.csv` - within-set pairwise similarities.
6. `06_conventional_representatives.csv` - Boltz-2 values for 37 conventional cluster representatives, a separate reference set from the figure's purchased-compound panel.
