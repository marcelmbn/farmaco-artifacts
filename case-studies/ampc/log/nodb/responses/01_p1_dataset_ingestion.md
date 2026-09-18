Loaded `ampc_beta-lactamase.csv` and inspected the records.

## Dataset orientation

The dataset contains **1,521 experimentally tested compounds** from a published AmpC β-lactamase docking/virtual-screening campaign. Each row corresponds to one tested compound with identifiers, structure, docking rank/score metadata, experimental activity annotation, and a compound-selection label.

The CSV has **9 fields**:

| Field | Meaning / use |
|---|---|
| `No.` | Row/index number for tested compound |
| `ZINC ID` | ZINC make-on-demand compound identifier |
| `Catalog ID` | Supplier/catalog identifier |
| `DOCK score (kcal/mol)` | Docking score; more negative generally indicates better predicted binding |
| `Global rank` | Rank in the ultra-large docking screen |
| `Tc` | Tanimoto similarity/diversity-related value |
| `Ki (uM)` | Experimental activity result: numeric Ki or categorical outcome |
| `SMILES` | Compound structure |
| `Unnamed: 8` | Selection strategy label; column is unnamed in the CSV but contains `auto`, `manual`, or `auto/manual` |

## Compound and identifier coverage

- Total compounds: **1,521**
- Unique `No.` values: **1,521**
- Unique `ZINC ID` values: **1,521**
- Unique `Catalog ID` values: **1,521**
- Unique `SMILES` values: **1,521**

So the dataset is one compound per row with no duplicated identifiers or SMILES in the imported table.

## Docking-related fields

Available docking/selection-ranking fields:

| Field | Count | Range / summary |
|---|---:|---|
| `DOCK score (kcal/mol)` | 1,521 | min **−100.58**, median **−83.36**, max **−28.00** |
| `Global rank` | 1,521 | best rank **36**, worst rank **778,683,475** |
| `Tc` | 1,521 | min **0.149**, median **0.286**, max **0.500** |

These fields support retrospective benchmarking of whether docking score/rank and diversity/similarity measures relate to experimental hit discovery.

## Experimental activity fields

The key experimental field is `Ki (uM)`.

Breakdown:

| Activity annotation | Count |
|---|---:|
| Numeric Ki values | **298** |
| `NH` | **1,149** |
| `HB` | **74** |

For the **298 compounds with numeric Ki values**:

- Minimum Ki: **0.46 µM**
- Median Ki: **143.07 µM**
- Mean Ki: **161.57 µM**
- Maximum Ki: **464.83 µM**

The non-numeric labels likely represent experimental outcome classes rather than quantitative affinities, e.g. `NH` = no hit and `HB` = high background/assay issue or related flag.

## Selection-strategy field

The final unnamed column contains compound-selection strategy metadata:

| Selection label | Count |
|---|---:|
| `auto` | **776** |
| `auto/manual` | **560** |
| `manual` | **174** |
| missing | **11** |

This field is important for benchmarking whether automated selection, manual selection, or combined selection enriched for experimentally active compounds.

## Key fields for retrospective benchmarking

Most useful fields for analysis:

1. **Compound identity / structure**
   - `ZINC ID`
   - `Catalog ID`
   - `SMILES`

2. **Docking performance**
   - `DOCK score (kcal/mol)`
   - `Global rank`

3. **Diversity / similarity**
   - `Tc`

4. **Experimental outcome**
   - `Ki (uM)` numeric values
   - `NH` / `HB` categorical outcomes

5. **Selection strategy**
   - `auto`
   - `manual`
   - `auto/manual`

Overall, the dataset is suitable for retrospective analysis of how docking rank, docking score, compound-selection strategy, diversity/similarity, and testing scale affected AmpC β-lactamase hit discovery.