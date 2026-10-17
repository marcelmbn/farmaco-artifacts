Screened all **10,000** SDF records for use as primary-amine partners in amide coupling. The full classification preserves each `Compound` ID and `Structure No`:

| Classification | Count | Compound IDs | Basis |
|---|---:|---|---|
| **Pass** | 432 | [Full pass list](amidation_pass_compound_ids.txt) | One qualifying primary amine; no matched incompatibility or selectivity alert. |
| **Alert** | 874 | [Full alert list](amidation_alert_compound_ids.txt) | Potential partner, but coupling conditions or chemoselectivity need review—most often an aniline-type amine; other flags include a competing secondary amine or free OH. |
| **Reject** | 8,694 | [Full reject list](amidation_reject_compound_ids.txt) | Predominantly no qualifying primary amine (8,271). Other primary reasons include an N–H sulfonamide (202), carboxylic acid (93), imine (90), or multiple primary amines (27). |

The [record-by-record CSV](amidation_primary_amine_classifications.csv) gives every ID, classification, primary reason, all matched rules, and original SMILES. **Unsuccessful assessments: none**; all 10,000 records were readable and classified. This is a structural compatibility screen, not an experimental guarantee of coupling yield.