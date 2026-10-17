Screened all 10,000 records as primary-amine partners for amide coupling, retaining their **Compound** IDs. The [classification file](amidation_primary_amine_classification.csv) identifies every compound and its primary reason.

| Classification | Count | Interpretation |
|---|---:|---|
| Pass | 430 | One eligible primary amine; no screened incompatibility or selectivity alert. |
| Alert | 874 | Primary amine present, but coupling needs review—most often an aniline, an additional secondary amine, or a free alcohol. |
| Reject | 8,694 | Usually no eligible primary amine (8,433); other reasons include carboxylic acids, imines, and multiple primary-amine sites. |
| Unsuccessful | 2 | **Compound 6572** has invalid source SMILES. **Compound 7568** has conflicting SDF and SMILES structures that change its classification. |

The CSV supplies the full compound-ID lists for each group. Salt components were removed only when explicitly recognized by the screening profile; a *pass* remains a computational suitability screen, not confirmation of coupling yield.