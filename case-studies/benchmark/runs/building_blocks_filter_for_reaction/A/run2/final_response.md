I screened the molecular graphs in `building_blocks_for_reaction_filter_test.sdf` for use as **primary-amine partners in amidation**. The complete compound-by-compound classifications, preserving every original `Compound N` ID, are in [amidation_primary_amine_classifications.csv](amidation_primary_amine_classifications.csv).

| Verdict | SDF compounds | Interpretation |
|---|---:|---|
| **Pass** | **431** | One suitable primary-amine handle, with no flagged incompatibility. Examples: Compound 31, 42, 62. |
| **Alert** | **875** | Potentially usable, but conditions or chemoselectivity need review—most often an aniline-type amine; other flags include a competing secondary amine or free alcohol. Examples: Compound 3, 19, 20. |
| **Reject** | **8,694** | Usually lacks the required primary-amine handle; other reasons include a carboxylic acid, imine, or multiple matching handles. Examples: Compound 1, 2, 4. |

**Assessment coverage:** All 10,000 SDF records received a verdict; none failed assessment. The database screened 9,898 distinct molecular graphs. The other 102 compound IDs have duplicate graphs and inherit the corresponding verdict; the CSV identifies which compound each was screened as. Classifications use the SDF molecular graph, not its sometimes-discrepant `Smiles` property.