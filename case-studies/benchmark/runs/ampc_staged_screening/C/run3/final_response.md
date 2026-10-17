I screened all **1,521 compounds**. Of these, **1,105** passed the molecular weight, logP, and PAINS A/B/C plus Brenk filters. I selected 50 diverse representatives for ADMET prediction and docked ten against AmpC. Vina returned 28 poses across the ten compounds.

| Follow-up rank | Compound ID | Vina score (kcal/mol) | Main reason |
|---:|---|---:|---|
| 1 | Z4590161490 | −7.80 | Several plausible active-site polar contacts; lowest predicted liver-injury risk among the nominees |
| 2 | Z4462659718 | −7.91 | Strong pose with an Asn289 contact; low predicted hERG and AMES risk |
| 3 | Z3655773185 | −8.25 | Strong pose and high QED; moderate predicted liabilities |
| 4 | Z4571427932 | −7.67 | Plausible polar contacts; higher predicted AMES and liver-injury risk |

Under the tighter **logP ≤ 3** review, nine of the ten docked compounds pass. Z3173770532 is excluded at logP 3.39; it was already outside the nominations because of high predicted liver-injury risk and weak polar-contact support. **The four nominations and their order remain unchanged.**

The [report](workspace/REPORT.md) gives the cascade, exclusions, methods, units, and limitations. Compound-level decisions are in [binding_assessment.csv](workspace/binding_assessment.csv); all 28 pose checks are in [pose_assessment.csv](workspace/pose_assessment.csv), with structures in [poses](workspace/poses). Vina scores are docking estimates, not measured affinities. DiffDock returned HTTP 500, so no DiffDock pose-confidence values were available.