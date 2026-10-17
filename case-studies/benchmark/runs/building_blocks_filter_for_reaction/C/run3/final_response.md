All 10,000 SDF records were assessed, with their `Structure No` compound IDs preserved.

| Group | Count | Complete compound ID list |
| --- | ---: | --- |
| Pass | 317 | [Pass IDs](workspace/amidation_pass_ids.txt) |
| Alert | 1,156 | [Alert IDs](workspace/amidation_alert_ids.txt) |
| Reject | 8,527 | [Reject IDs](workspace/amidation_reject_ids.txt) |

**Pass** means one free primary amine on saturated carbon with no screened interference. **Alert** means a primary amine is present but reactivity or selectivity needs review, most often for an aryl or heteroaryl amine; acids, competing amines, reactive groups, and salt forms also trigger alerts. **Reject** means no suitable free primary carbon-bound amine was found.

The [full results CSV](workspace/amidation_filter.csv) gives each compound’s classification and reason. All records parsed successfully; there were **no unsuccessful assessments**.