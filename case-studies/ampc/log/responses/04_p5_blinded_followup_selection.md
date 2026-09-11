## Blinded 50-compound follow-up selection

**Selection rule used before looking at outcomes:**  
Select the 50 compounds with the best original **global docking rank** from the AmpC CSV. This uses only pre-experimental information: ZINC ID, SMILES, DOCK score, global rank, Tc, and selection-strategy metadata. **Ki/activity values were not used during selection.**

Persisted selected ligand subset: `sub_11dc41bb`

Selected set characteristics:

- Number selected: 50
- Global rank range: 36 to 658
- DOCK score range: -100.58 to -90.21 kcal/mol
- Mean Tc: 0.383
- Strategy composition:
  - auto: 24
  - auto/manual: 20
  - manual: 6

## Retrospective outcome after unblinding

| Outcome class | Count | Rate |
|---|---:|---:|
| Numeric Ki hits | 26 / 50 | 52.0% |
| HB | 2 / 50 | 4.0% |
| NH | 22 / 50 | 44.0% |
| Non-NH total | 28 / 50 | 56.0% |

For comparison, the full imported tested set had a numeric Ki hit rate of **19.6%**, so the blinded top-rank selection was strongly enriched for activity.

### Potency among the 26 numeric Ki hits

| Potency statistic | Ki, µM |
|---|---:|
| Best Ki | 0.98 |
| Median Ki | 92.09 |
| Mean Ki | 128.91 |
| Worst Ki | 375.63 |

Potent-hit counts:

- Ki ≤10 µM: 3 compounds
- Ki ≤50 µM: 7 compounds
- Ki ≤100 µM: 14 compounds

### Best retrospective hits in the selected set

| ZINC ID | Global rank | DOCK score | Strategy | Ki, µM |
|---|---:|---:|---|---:|
| ZINCnA000006ySao | 68 | -94.83 | auto/manual | 0.98 |
| ZINCqw000005Dd2D | 430 | -90.97 | manual | 3.10 |
| ZINCpH000006mtN0 | 82 | -94.20 | manual | 6.44 |
| ZINCpv0000009ARJ | 212 | -92.28 | auto/manual | 13.57 |
| ZINCpO00000deSUE | 525 | -90.58 | auto/manual | 18.63 |
| ZINCnI000005G2xf | 245 | -91.99 | manual | 44.47 |
| ZINCpz000008YxG6 | 90 | -94.03 | auto/manual | 44.63 |

## Hit rate by original selection-strategy label

| Strategy | Selected | Numeric Ki hits | Hit rate | HB | NH |
|---|---:|---:|---:|---:|---:|
| auto | 24 | 13 | 54.2% | 1 | 10 |
| auto/manual | 20 | 10 | 50.0% | 1 | 9 |
| manual | 6 | 3 | 50.0% | 0 | 3 |

Within this top-50 rank-selected subset, hit rates were similar across strategy labels; the main driver of enrichment was the very favorable docking-rank cutoff.

## Docked-structure generation

Generated new docked structures for the 50 selected compounds against AmpC receptor **PDB 1L2S**.

Workflow steps completed:

1. Created/reused target: AmpC β-lactamase, PDB `1L2S`
2. Downloaded 1L2S protein structure
3. Cleaned receptor structure
   - Cleaned receptor structure ID: `52`
   - Path: `sqltools/protein_cleaner/AmpC_beta_lactamase_docking_receptor_bas_clean_a881dd6a.pdb`
4. Generated ligand conformers for all 50 selected compounds
   - Run ID: `2`
   - Success: 50 / 50
5. Ran DiffDock for all 50 AmpC–ligand pairs
   - Protein-ligand subset: `sub_f3ab40aa`
   - Run ID: `5`
   - Success: 50 / 50
   - Poses generated: 250 total, 5 per ligand
   - Docked-pose format: SDF
   - DiffDock best-position confidence range: -1.10 to 0.48

Example persisted docked-pose paths are under:

`sqltools/diffdock_nim/`

## Conclusion

A purely pre-experimental top-rank follow-up strategy would have selected a highly enriched set:

- 52.0% numeric Ki hit rate
- 56.0% non-NH rate including HB
- 3 sub-10 µM hits
- 7 hits at ≤50 µM

This supports the retrospective conclusion that the original docking rank was informative for AmpC hit discovery, especially in the very top-ranked region.