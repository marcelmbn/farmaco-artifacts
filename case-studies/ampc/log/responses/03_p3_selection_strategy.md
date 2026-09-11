## Selection strategy analysis

Analyzed 1,510 compounds with populated selection-strategy labels:

| Selection strategy | Tested | Numeric Ki hits | Numeric hit rate | HB | NH | Non-NH rate |
|---|---:|---:|---:|---:|---:|---:|
| auto | 776 | 149 | 19.2% | 23 | 604 | 22.2% |
| auto/manual | 560 | 104 | 18.6% | 20 | 436 | 22.1% |
| manual | 174 | 45 | 25.9% | 27 | 102 | 41.4% |

Definitions used:

- Numeric Ki value = quantifiable experimental hit
- `NH` = no hit
- `HB` = categorical hit/binder-like outcome, kept separate
- Non-NH = numeric Ki or HB

## Potency among numeric Ki hits

| Selection strategy | Numeric hits | Best Ki, µM | Median Ki, µM | Mean Ki, µM | Hits ≤10 µM | Hits ≤50 µM |
|---|---:|---:|---:|---:|---:|---:|
| auto | 149 | 1.00 | 172.63 | 185.76 | 3 | 15 |
| auto/manual | 104 | 0.86 | 139.05 | 156.55 | 3 | 22 |
| manual | 45 | 0.46 | 61.01 | 93.04 | 10 | 20 |

## Docking-rank context

Median docking rank by strategy:

| Strategy | Median DOCK score | Median global rank |
|---|---:|---:|
| auto | -83.98 | 16,059 |
| auto/manual | -83.14 | 22,651 |
| manual | -82.75 | 26,182 |

Manual selections were not simply the best-ranked set by docking; their median rank was actually somewhat worse than auto-selected compounds.

Within rank bands:

| Strategy | Rank bin | Tested | Numeric hits | Hit rate |
|---|---|---:|---:|---:|
| auto | ≤10k | 258 | 98 | 38.0% |
| auto/manual | ≤10k | 145 | 55 | 37.9% |
| manual | ≤10k | 47 | 23 | 48.9% |
| auto | 10k-100k | 253 | 45 | 17.8% |
| auto/manual | 10k-100k | 290 | 44 | 15.2% |
| manual | 10k-100k | 81 | 21 | 25.9% |
| auto | >100k | 265 | 6 | 2.3% |
| auto/manual | >100k | 125 | 5 | 4.0% |
| manual | >100k | 46 | 1 | 2.2% |

## Key findings

1. **Manual selection had the highest hit rate.**  
   Numeric Ki hit rate was 25.9% for manual compounds versus ~19% for auto and auto/manual selections.

2. **Manual selection produced more potent hits.**  
   Median Ki for manual hits was 61.0 µM, compared with 139.1 µM for auto/manual and 172.6 µM for auto.

3. **Manual selection was especially enriched for strong hits.**  
   Manual selection yielded 10 compounds with Ki ≤10 µM from only 174 tested compounds, while auto and auto/manual each yielded only 3 such compounds despite much larger tested sets.

4. **Manual advantage was not just due to better docking ranks.**  
   Manual compounds had slightly worse median global ranks than auto-selected compounds, yet better hit rate and potency.

5. **Auto and auto/manual had similar overall numeric hit rates.**  
   Their numeric hit rates were nearly identical: 19.2% and 18.6%, respectively.

**Conclusion:** Manual expert selection improved experimental outcome quality, especially potency and non-NH rate, beyond what would be expected from docking rank alone. Automated selection was effective at scale, but manual prioritization appeared to enrich for more ligand-efficient or chemically plausible binders among the docked candidates.