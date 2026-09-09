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

The supplied top-level instruction requested 100 generated ligands. The material records eight sampling batches and therefore should be described as one top-level instruction containing eight generation invocations, subject to confirmation from the archived execution trace.

| Stage | Count | Qualification |
|---|---:|---|
| Returned generation records | 705 | Eight batches, `source_run_id` 2-9 |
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

The released comparison tables reproduce the principal descriptive results:

- 34 agent-selected and 39 structurally available purchased compounds;
- docking Mann-Whitney `U = 561.5`, two-sided `p = 0.26`;
- mean QED 0.69 versus 0.52;
- mean rule-of-five violations 0.06 versus 0.54;
- mean calculated logP 2.85 versus 4.87;
- 34 versus 30 scaffold groups; and
- maximum cross-set Tanimoto similarity 0.302.

The script prints `U=562` because it formats the half-integer statistic with zero decimal places. The underlying value is 561.5. The reported p-value remains 0.26 with standard asymptotic tie and continuity corrections.

## Blinded expert-campaign compounds

The expert-led campaign purchased 40 compounds. Structures were retrievable for 39 when these tables were prepared. The released table uses opaque `Matter-####` accession codes and withholds SMILES, InChI/InChIKey, formulae, supplier identifiers, poses, and the confidential accession-to-structure mapping while experimental validation is in progress.

Do not add the accession-to-structure or accession-to-supplier mapping to this repository, figures, presentations, or Git history unless the authors explicitly lift the embargo.

Because the structures are blinded, readers can recompute summaries from the released derived values but cannot independently rerun docking, recompute descriptors, or verify scaffold identities for the purchased set. The zero-shared-scaffold result was calculated before blinding and is reported as an author-verified derived result.

## Important interpretation and provenance notes

- Docking and Boltz-2 outputs are computational ranking signals, not measured affinities.
- The developability comparison reflects explicit filters in the agent instruction that were not applied in the earlier expert campaign; it is not evidence that agent selection is intrinsically superior.
- The supplied figure's Boltz-2 panel compares 34 agent-selected compounds with 37 conventional cluster representatives. This is not the same cohort as the 39 structurally available purchased compounds used in the docking and descriptor panels.
- `pipeline/stage3_selected_34.csv` contains both `binding_affinity` and a backend-native `predicted_pic50` field. The analysis tables use `pIC50 = 6 - affinity_pred_value`, based on interpreting `affinity_pred_value` as `log10(IC50 / micromolar)`. The exact Boltz-2/NIM version and backend field semantics should accompany the final release.
- The standalone draft identifies QVina 2.0, while the supplied package documentation identifies AutoDock Vina. The exact common redocking executable and version must be confirmed from the archived run materials.
- The package contains the prepared 7ZKF receptor but not the prepared 7ZK2 receptor, so the complete two-receptor docking calculation cannot currently be rerun from these files alone.
- The package does not currently contain a Fármaco Atlas run export, sanitized execution trace, execution timestamp, model/tool version manifest, or code commit. These should be added before describing the run as independently auditable autonomous execution.

## Target and analysis files

`target/pocket_definition.csv` records the 7ZKF and 7ZK2 comparison boxes. `target/agent_pocket_definition.json` preserves the agent's ligand-guided pocket assessment. The agent-recommended box is 22 A per side; the retrospective package documentation describes a 24 A box, which should be distinguished in the final methods.

The normalized analysis tables are:

1. `01_agent_selected_full.csv` - structures, raw agent outputs, common rescoring, and descriptors for 34 selected compounds.
2. `02_human_purchased_blinded.csv` - blinded common rescoring and derived properties for 39 purchased compounds.
3. `03_published_reference.csv` - five published structures, common docking scores, and reported SPR Kd values.
4. `04_crossset_similarity.csv` - maximum and mean similarity from each agent compound to the purchased set.
5. `05_within_set_tanimoto.csv` - within-set pairwise similarities.
6. `06_conventional_representatives.csv` - Boltz-2 values for 37 conventional cluster representatives used only in the supplied Boltz-2 figure panel.
