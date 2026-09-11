Dataset `ampc_beta-lactamase.csv` was ingested into the Farmaco database.

## Import summary

- Imported ligand subset: `sub_ad739589`
- Compounds / ligands imported: 1,521
- Distinct SMILES: 1,521
- Distinct ZINC IDs: 1,521
- Distinct catalog IDs: 1,521
- Metrics stored: 9,115

No target records or protein structures were imported from the CSV because the file did not contain target PDB, FASTA, or structure fields.

## Imported identifiers

| CSV field | Farmaco storage |
|---|---|
| `SMILES` | ligand SMILES |
| `ZINC ID` | ligand name |
| `Catalog ID` | string metric: `catalog_id` |

The row index field `No.` was omitted because it is not a scientific compound identifier.

## Docking-related fields

| Field | Stored metric | Coverage / range |
|---|---:|---|
| `DOCK score (kcal/mol)` | `dock_score_kcal_mol` | 1,521 values; -100.58 to -28.0 |
| `Global rank` | `global_rank` | 1,521 values; 36 to 778,683,475 |
| `Tc` | `tc` | 1,521 values; 0.149254 to 0.5 |

These fields support retrospective benchmarking of docking score, global rank, and chemical similarity/diversity behavior.

## Experimental activity fields

| Field | Stored metric | Notes |
|---|---|---|
| `Ki (uM)` | `ki_um` | Stored as string because values include numeric Ki values and categorical labels |

Observed `Ki (uM)` values:

- `NH`: 1,149 compounds
- `HB`: 74 compounds
- Numeric or other Ki-like values: 298 compounds

This field is the main experimental outcome for retrospective hit-discovery analysis.

## Selection-strategy fields

The CSV contained an unlabeled strategy column, imported as:

| CSV field | Stored metric |
|---|---|
| `column_9` | `selection_strategy` |

Observed values:

- `auto`: 776
- `auto/manual`: 560
- `manual`: 174
- missing: 11

This enables comparison of automated versus manual or hybrid compound prioritization strategies.

## Key benchmarking variables now available

The imported dataset supports retrospective analysis of:

1. Docking rank versus experimental outcome  
2. Docking score versus experimental outcome  
3. Hit rate by selection strategy  
4. Hit recovery across a very large rank range  
5. Relationship between similarity/diversity field `Tc` and activity  
6. Catalog/ZINC identifier tracing for compounds tested experimentally  

Notably, the CSV itself did not include the AmpC receptor PDB `1L2S` or cocrystal PDB identifiers `9C81`, `9C6P`, `9C84`, or `9DHL`; those would need to be added or downloaded separately for structure-based follow-up workflows.