I screened all 10,000 SDF records and preserved their `Structure No` IDs. Every record parsed, and all IDs were unique.

| Classification | Count | Compound IDs |
|---|---:|---|
| Pass | 303 | [Pass IDs](workspace/amidation_pass_ids.txt) |
| Alert | 1,075 | [Alert IDs](workspace/amidation_alert_ids.txt) |
| Reject | 8,622 | [Reject IDs](workspace/amidation_reject_ids.txt) |

**Pass** means a single free aliphatic primary amine with no screened interfering group. **Alert** covers potentially usable partners needing review, including less nucleophilic aromatic amines, salts, competing amines, alcohols, thiols, or carbonyl groups. **Reject** covers compounds without a suitable free primary amine and those with an unprotected acid or strongly reactive group that could interfere with coupling.

The [row-by-row results](workspace/amidation_filter_results.csv) give each compound’s classification and reason. **Unsuccessful assessments: 0.**