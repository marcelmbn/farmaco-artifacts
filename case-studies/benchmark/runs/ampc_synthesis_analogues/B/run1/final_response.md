## AmpC analogue search

All **10 seeds** were searched successfully. The search returned 73 hits, including the seeds themselves. After excluding parent structures and less suitable routes, **35 distinct analogues** were retained—no more than five per seed—and **20** were selected for further study.

| Deliverable | Contents |
|---|---|
| [All 35 analogues](ampc_analog_candidates.csv) | Candidate SMILES, parent ID, similarity, molecular properties, synthetic-accessibility score, structural alerts, proposed reaction steps, building-block SMILES and IDs, and full proposed route |
| [20-candidate shortlist](ampc_shortlist_20.csv) | The same decision-relevant fields for selected compounds |
| [Seed-by-seed search summary](ampc_seed_search_summary.csv) | Search outcome, hit and retention counts, and parent properties |

**Seed accounting:** Z6615179000: 4 retained; Z2940604667: 1; Z6615022370: 5; Z6615022372: 2; Z6615022373: 2; Z6615022375: 5; Z6615019960: 4; Z6615022384: 2; Z6615022388: 5; Z6615022393: 5. Every retained analogue has a proposed route and identified building blocks; **none has missing route information**. No search failed. The one- and two-analogue series reflect sparse or less suitable returned alternatives, not unsearched seeds.

The shortlist favors tractable matched changes while retaining representation from every seed. Its RDKit synthetic-accessibility scores span **2.08–3.59** (lower is easier by this heuristic). **18 of 20** selected compounds have no match in the screened PAINS A/B/C and BRENK catalogs. The two selected Z6615019960 analogues, **A07-04 and A07-06**, carry a **PAINS_B sulfonamide_A** alert and should be treated as flagged exploratory comparators. **A02-02** is also exploratory: it is the sole retained analogue for its seed, with similarity **0.529** and cLogP **5.62**.

Routes are computational proposals, **not experimentally verified syntheses**; building-block availability, reaction selectivity, and stereochemistry need confirmation. Similarity, properties, and alert results do not establish AmpC potency.