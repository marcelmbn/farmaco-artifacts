# Adaptive PGK2 candidate selection using PGK1 as a counter-target

This directory supports the PGK2/PGK1 case study in the El Agente Farmaco manuscript. It contains the single adaptive execution reported in the paper: 369 generated ligand records were reduced to five computational candidates through property and structural-alert filtering, a PGK2 TYR242 interaction gate, and a Boltz-2 NIM target--counter-target score criterion.

The package supersedes the earlier PGK2 pilot previously stored at this path. That pilot remains available through the Git history; it is not combined with the execution reported here.

## Directory layout

- `input/`: the supplied PGK1 and PGK2 sequences and the verbatim adaptive-run instruction.
- `log/`: the human-readable transcript and lossless raw-message export.
- `data/`: the Farmaco Atlas SQLite database and normalized machine-readable exports.
- `structures/boltz2/`: predicted PGK1 and PGK2 complexes for the five selected ligands.
- `structures/diffdock/`: ligand-only rank-1 SDF poses for PGK1 and PGK2.
- `analysis/`: tables reconstructed from the released database.
- `scripts/`: scripts that reconstruct the reported counts, Table 2, and Fig. 4.
- `figures/`: the released Fig. 4 in PNG, SVG, and PDF formats.
- `report.html`: the archived post-run audit report. Internal run labels are retained inside raw provenance files but are not manuscript identifiers.

## Recorded workflow

| Stage | Count | Definition |
|---|---:|---|
| Atlas ligand records | 369 | Four PocketXMol calls across two adaptive search cycles |
| Property and structural-alert filters | 76 | Sum of the four recorded hard-filter subsets |
| PGK2 TYR242 interaction gate | 58 | PLIP hydrogen-bond or hydrophobic interaction in the PGK2 DiffDock rank-1 complex |
| Boltz-2 NIM score criterion | 5 | PGK2 minus PGK1 `predicted_pic50` at least 0.477 |

Cycle 1 registered 181 ligands and yielded three final candidates; cycle 2 registered 188 ligands and yielded two. The workflow stopped after reaching five candidates. The selected ligand IDs are 26, 78, 160, 351, and 369.

The threshold is applied directly to the two `predicted_pic50` fields returned by the Boltz-2 NIM service. These values are model outputs used for computational prioritization, not experimental binding or selectivity measurements.

The prompt also requested PGK2 and PGK1 pose-agreement RMSD gates. A post-run audit found that the recorded RMSD calculation did not constitute an independent comparison between the DiffDock and Boltz-2 poses. The manuscript therefore does not use those RMSD values to define the five candidates, and the reproduction script excludes them from the reported stage counts and Table 2.

## Structural inputs and redistribution

The experimental structural inputs came from [CACHE Challenge #7](https://cache-challenge.org/challenges/finding-selective-inhibitors-of-phosphoglycerate-kinase-2), which provides unpublished human PGK2 bound to compound 47 and human PGK1 bound to compound 45. The challenge page does not assign PDB accessions, so the manuscript uses the working identifiers `PGK2_cmp47` and `PGK1_cmp45`.

Standalone CACHE receptor coordinate files are omitted from this package. However, the archived `report.html` embeds CACHE-derived PGK2 receptor coordinates in the five Stage 1 protein–ligand complexes used by its interactive viewer. The report is retained as supplied, so the package does include those embedded receptor coordinates. The supplied FASTA sequences are included, and the manuscript Supporting Information records the receptor-preparation procedure and structural provenance. The released DiffDock files are ligand-only SDF poses. The Boltz-2 structures are sequence-based predictions generated without a template, pocket coordinate, or TYR242 constraint.

## Software and execution provenance

- Farmaco Atlas: 369 ligands, 39 run records, and 32 recorded subsets.
- RDKit: 2025.09.5 in Python 3.11.15.
- PLIP: 3.0.0; OpenBabel: 3.1.1.
- PocketXMol: commit `69e53681`, PyTorch 2.0.0+cu117, RDKit 2023.9.3, weights from Zenodo record 17801271.
- ADMET-AI: 2.0.1 with Chemprop 2.2.4. Its inference path has no seed setting and produced deterministic repeated output in the recorded environment.
- DiffDock, Boltz-2, and MSA search: NVIDIA-hosted NIM services. Exact service versions were not recorded by the client. DiffDock and Boltz-2 requests did not expose user-configurable seeds.
- PocketXMol effective seeds recorded for the four productive calls: 8849, 8690, 8796, and 8758.
- Boltz-2 defaults recorded in raw responses: three recycling steps, 50 sampling steps, one diffusion sample, step scale 1.638, 50 affinity sampling steps, and one affinity diffusion sample.
- MSA search returned 217 sequences for each target using the recorded ColabFold databases.

## Reproduce the manuscript outputs

From this directory:

```bash
python scripts/reproduce_paper_numbers.py
python scripts/make_figure.py \
  --db data/farmaco.db \
  --stage-counts analysis/stage_counts.csv \
  --output figures/pgk2_case_study
```

The figure script requires Matplotlib; the numerical reconstruction uses only the Python standard library.

The first script writes:

- `analysis/stage_counts.csv`, containing the four manuscript stage counts;
- `analysis/table2_candidates.csv`, containing the five rows and values shown in Table 2; and
- `analysis/stage2_scores.csv`, containing the paired PGK2 and PGK1 Boltz-2 NIM scores for all 58 Stage 1 passers.

The figure script regenerates `figures/pgk2_case_study.png`, `.svg`, and `.pdf` from the released database.

## Interpretation limits

- All binding, interaction, ADMET, and target--counter-target values are computational outputs.
- DiffDock used one returned pose per ligand in this execution.
- Boltz-2 co-folding was not conditioned on the CACHE pocket or TYR242.
- Exact hosted NIM versions cannot be reconstructed from the archived responses.
- None of the five selected ligands has yet been synthesized or experimentally evaluated in this study.
