I searched all ten AmpC seeds and retained **20 distinct, non-parent analogues**—two per seed. Each retained candidate has a proposed route from identified building blocks. The [candidate CSV](ampc_analogues_routes_properties.csv) contains every SMILES, parent ID, similarity, synthetic-accessibility score, molecular properties, structural-alert result, building-block ID and SMILES, and the full proposed reaction tree.

| Seed parent | Retained candidates (similarity) | Selected for further study |
|---|---|---|
| Z6615179000 | 01a (0.869), 01b (0.814) | None—route chemistry needs validation |
| Z2940604667 | 02a (0.810), 02b (0.750) | 02b |
| Z6615022370 | 03a (0.836), 03b (0.714) | Both |
| Z6615022372 | 04a (0.827), 04b (0.672) | Both |
| Z6615022373 | 05a (0.781), 05b (0.706) | Both |
| Z6615022375 | 06a (0.806), 06b (0.754) | 06b |
| Z6615019960 | 07a (0.759), 07b (0.721) | None—both carry a PAINS_B alert |
| Z6615022384 | 08a (0.960), 08b (0.750) | Both |
| Z6615022388 | 09a (0.742), 09b (0.701) | 09b |
| Z6615022393 | 10a (0.789), 10b (0.704) | 10b |

**Selection: 12 candidates.** Across the retained set, calculated MW spans 335.72–479.88 Da, logP 0.67–4.31, TPSA 63.99–141.00 Å², and RDKit SA score 2.05–3.88 (*lower is easier*). Structural screening found PAINS_B alerts for 02a, 07a and 07b, and a BRENK alert for 10a; these were not selected. The [screening summary](ampc_analogue_summary.md) records the individual property comparisons and hold decisions.

All ten initial searches succeeded, and **none of the 20 retained candidates lacks route information**. Expanded searches succeeded for two seeds but failed for the other eight with remote-disconnect errors; the initial results remain available for every seed. Routes are computational proposals, not verified syntheses or evidence of AmpC activity.