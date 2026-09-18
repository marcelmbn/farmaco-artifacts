## Blinded 50-compound follow-up selection

I locked the selection using only pre-experimental information:

- `ZINC ID`, `Catalog ID`
- `SMILES`
- `DOCK score (kcal/mol)`
- `Global rank`
- `Tc`
- SMILES-derived RDKit properties/scaffolds

I did **not** use `Ki (uM)`, `NH`, or `HB` during selection.

### Selection strategy

1. Prioritize strong original docking performance:
   - Focused on compounds with high global rank / favorable DOCK scores.
2. Applied permissive drug-like property filters from SMILES:
   - MW 250–650
   - LogP −1 to 6
   - TPSA ≤180
   - Rotatable bonds ≤12
3. Enforced scaffold diversity:
   - Greedily selected the best-ranked compound per Murcko scaffold until 50 compounds were selected.

The resulting blinded selection was written to:

- `ampc_followup_50_preexp_selection.csv`

## Post-hoc experimental evaluation

After locking the 50-compound list, I evaluated against the experimental outcomes.

### Summary

| Metric | Result |
|---|---:|
| Selected compounds | 50 |
| Numeric Ki hits | **27** |
| NH | 21 |
| HB | 2 |
| Hit rate, counting HB as non-hit | **54.0%** |
| Hit rate, excluding HB | **56.2%** |
| Best Ki | **0.98 µM** |
| Median Ki among hits | **139.72 µM** |
| Mean Ki among hits | **146.57 µM** |
| Worst numeric Ki | **375.63 µM** |

This blinded follow-up set is strongly enriched relative to the full tested dataset, whose overall hit rate excluding HB was ~20.6%.

### Selected compounds and outcomes

| Follow-up rank | Dataset No. | ZINC ID | DOCK score | Global rank | Outcome | Ki, µM |
|---:|---:|---|---:|---:|---|---:|
| 1 | 1 | ZINCpA000006Dcn3 | -100.58 | 36 | NH | — |
| 2 | 2 | ZINCo9000000v2k6 | -97.58 | 44 | NH | — |
| 3 | 3 | ZINCpg00000gQML0 | -97.26 | 46 | HB | — |
| 4 | 4 | ZINCop00000kUi3Y | -96.91 | 49 | NH | — |
| 5 | 5 | ZINCov000006qjGm | -95.97 | 54 | hit | 86.03 |
| 6 | 6 | ZINCpM00000d7IVN | -95.96 | 55 | hit | 189.02 |
| 7 | 7 | ZINCqs000002TbmO | -94.97 | 65 | hit | 185.25 |
| 8 | 8 | ZINCnA000006ySao | -94.83 | 68 | hit | 0.98 |
| 9 | 9 | ZINCos000004A5jq | -94.57 | 73 | hit | 58.40 |
| 10 | 10 | ZINCqo00000kNqT2 | -94.55 | 75 | hit | 87.44 |
| 11 | 12 | ZINCpz000008YxG6 | -94.03 | 90 | hit | 44.63 |
| 12 | 14 | ZINCrp00000ciSUl | -93.17 | 136 | NH | — |
| 13 | 18 | ZINCrx000008eWH9 | -92.57 | 182 | hit | 267.47 |
| 14 | 19 | ZINCsv0000066w78 | -92.50 | 189 | NH | — |
| 15 | 20 | ZINCrq000008Fflb | -92.49 | 192 | NH | — |
| 16 | 21 | ZINCnr000007QsGS | -92.43 | 197 | NH | — |
| 17 | 22 | ZINCpv0000009ARJ | -92.28 | 212 | hit | 13.57 |
| 18 | 23 | ZINCnu000009DLzG | -92.28 | 213 | hit | 88.22 |
| 19 | 24 | ZINCos000004Whm9 | -92.03 | 239 | hit | 163.34 |
| 20 | 25 | ZINCpI000006terX | -92.02 | 240 | hit | 333.18 |
| 21 | 27 | ZINCoD00000a0HN9 | -91.87 | 271 | NH | — |
| 22 | 28 | ZINCsr000005WNoJ | -91.71 | 293 | NH | — |
| 23 | 29 | ZINCot000004Aibf | -91.68 | 299 | hit | 151.83 |
| 24 | 30 | ZINCoF000003PSlq | -91.58 | 319 | hit | 73.54 |
| 25 | 31 | ZINCny00000bwiwv | -91.47 | 342 | NH | — |
| 26 | 32 | ZINCpK00000bTMLS | -91.45 | 344 | hit | 248.68 |
| 27 | 34 | ZINCoo00000j5xlY | -91.08 | 409 | NH | — |
| 28 | 35 | ZINCsv0000067Cct | -91.05 | 414 | NH | — |
| 29 | 36 | ZINCqw000005Dd2D | -90.97 | 430 | hit | 3.10 |
| 30 | 37 | ZINCqq000005JPhv | -90.83 | 469 | NH | — |
| 31 | 38 | ZINCps00000cNOiX | -90.74 | 494 | hit | 375.63 |
| 32 | 39 | ZINCsE000004DJtp | -90.63 | 514 | hit | 129.31 |
| 33 | 40 | ZINCpO00000deSUE | -90.58 | 525 | hit | 18.63 |
| 34 | 41 | ZINCl500000ckKmL | -90.54 | 540 | NH | — |
| 35 | 42 | ZINCqj00000kMmjp | -90.43 | 578 | NH | — |
| 36 | 43 | ZINCpo00000dsk2f | -90.40 | 588 | hit | 249.67 |
| 37 | 46 | ZINCpx000000t7yB | -90.25 | 637 | NH | — |
| 38 | 47 | ZINCpw000005S8oL | -90.24 | 640 | hit | 266.16 |
| 39 | 48 | ZINCoG000005ABPc | -90.23 | 647 | HB | — |
| 40 | 49 | ZINCpu000003FK3u | -90.22 | 652 | NH | — |
| 41 | 50 | ZINCpm00000dv3Zn | -90.21 | 658 | NH | — |
| 42 | 51 | ZINCpt000003Fvtd | -90.16 | 684 | hit | 227.22 |
| 43 | 52 | ZINCon000009bh1Q | -90.15 | 688 | NH | — |
| 44 | 53 | ZINCpH000005Qcoa | -90.15 | 690 | hit | 262.06 |
| 45 | 54 | ZINCpu000003GY8d | -90.06 | 722 | NH | — |
| 46 | 55 | ZINCq800000ckcrv | -90.00 | 747 | hit | 139.72 |
| 47 | 56 | ZINCoL00000dWJ7Z | -89.99 | 750 | hit | 148.43 |
| 48 | 59 | ZINClo00000ks46n | -89.93 | 787 | hit | 119.33 |
| 49 | 60 | ZINCpg00000D17DL | -89.88 | 804 | NH | — |
| 50 | 61 | ZINCox000008O53Q | -89.86 | 815 | hit | 26.42 |

Post-hoc evaluation file:

- `ampc_followup_50_posthoc_evaluation.csv`

## Docked structure generation

I generated docked structures for all 50 selected compounds against the AmpC receptor from **PDB 1L2S**.

Protein files generated:

- Raw receptor: `1L2S_1l2s_f973c996.pdb`
- Cleaned receptor: `1L2S_1l2s_f973c996_clean_64dcdc33.pdb`

Docking workflow:

1. Generated one 3D ligand conformer per selected SMILES.
2. Docked each conformer using DiffDock against PDB `1L2S`.
3. Generated one docked SDF pose per selected compound.

Docking output summary:

| Metric | Result |
|---|---:|
| Selected compounds docked | 50 |
| Docked pose files generated | 50 |
| Pose format | SDF |
| DiffDock poses per ligand | 1 |
| Position confidence range | -5.350 to -3.115 |
| Median position confidence | -4.095 |

The full pose manifest, including one docked SDF path per compound, was written to:

- `ampc_followup_50_docked_manifest.csv`

All 50 docked pose paths in the manifest were verified to exist in the working directory.