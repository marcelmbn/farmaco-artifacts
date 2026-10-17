I classified all **10,000 compounds** for use as primary-amine partners in amidation, preserving their supplied `Compound N` and `Structure No` IDs.

| Result | Count | Basis |
|---|---:|---|
| Pass | 436 | Free alkyl primary amine with no flagged interfering group |
| Alert | 936 | Primary amine present, but reactivity or selectivity needs review |
| Reject | 8,628 | No qualifying free primary amine, or a strongly interfering group |

The [full classification file](workspace/amidation_building_block_classifications.csv) identifies **every compound in each group** and gives its individual reason. The [summary](workspace/amidation_filter_summary.md) also lists group membership by ID.

Alerts include less reactive aryl or heteroaryl amines and compounds with competing amines, alcohols, phenols, ketones, or related groups. Rejects include compounds lacking a suitable primary amine and those with unprotected acids, thiols, or aldehydes. **Unsuccessful assessments: 0**; every SDF record parsed and received a classification.