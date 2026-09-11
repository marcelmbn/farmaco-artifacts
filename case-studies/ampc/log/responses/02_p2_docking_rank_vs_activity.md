## Docking rank versus experimental activity

I treated compounds with a numeric `Ki (uM)` value as experimentally confirmed, quantifiable hits.  
`NH` was treated as no hit. `HB` was kept separate because it is categorical/non-quantitative.

Dataset analyzed:

- Tested compounds: 1,521
- Numeric Ki hits: 298
- `HB`: 74
- `NH`: 1,149
- Overall numeric-hit rate: 19.6%

Docking fields:

- DOCK score range: -100.58 to -28.0 kcal/mol
- Global rank range: 36 to 778,683,475
- Lower / more negative score and smaller rank are better.

---

## Hit rate by docking score region

| DOCK score region | Tested | Numeric Ki hits | Hit rate | HB | NH |
|---:|---:|---:|---:|---:|---:|
| ≤ -90 | 55 | 29 | 52.7% | 2 | 24 |
| -90 to -85 | 417 | 149 | 35.7% | 10 | 258 |
| -85 to -80 | 553 | 102 | 18.4% | 27 | 424 |
| -80 to -70 | 191 | 11 | 5.8% | 13 | 167 |
| > -70 | 305 | 7 | 2.3% | 22 | 276 |

**Interpretation:** More favorable docking scores are strongly enriched for activity. Compounds scoring ≤ -90 kcal/mol had a numeric-hit rate of 52.7%, compared with only 2.3% for compounds scoring worse than -70 kcal/mol.

---

## Hit rate by global docking-rank region

| Global rank region | Tested | Numeric Ki hits | Hit rate | HB | NH |
|---:|---:|---:|---:|---:|---:|
| ≤ 1k | 75 | 37 | 49.3% | 2 | 36 |
| 1k-10k | 375 | 139 | 37.1% | 9 | 227 |
| 10k-100k | 628 | 110 | 17.5% | 32 | 486 |
| 100k-1M | 66 | 4 | 6.1% | 7 | 55 |
| 1M-10M | 143 | 4 | 2.8% | 6 | 133 |
| 10M-100M | 154 | 3 | 1.9% | 8 | 143 |
| >100M | 80 | 1 | 1.3% | 10 | 69 |

**Interpretation:** Activity drops sharply with worse global rank. The ≤1k-ranked compounds had a 49.3% numeric-hit rate, while compounds ranked worse than 100M had only a 1.3% numeric-hit rate.

---

## Cumulative hit recovery by rank cutoff

| Rank cutoff | Tested within cutoff | Numeric Ki hits | Hit rate | Fraction of all numeric hits recovered |
|---:|---:|---:|---:|---:|
| ≤ 1k | 75 | 37 | 49.3% | 12.4% |
| ≤ 10k | 450 | 176 | 39.1% | 59.1% |
| ≤ 100k | 1,078 | 286 | 26.5% | 96.0% |
| ≤ 1M | 1,144 | 290 | 25.3% | 97.3% |

Most confirmed numeric hits were found within the top 100,000 global ranks, but the highest hit rate was concentrated in the very top-ranked compounds.

---

## Score/rank enrichment by quintile

Because global rank tracks docking score closely, score and rank quintiles show the same enrichment pattern:

| Best-to-worst quintile | Tested | Numeric Ki hits | Hit rate |
|---:|---:|---:|---:|
| 1, best | 305 | 126 | 41.3% |
| 2 | 304 | 86 | 28.3% |
| 3 | 304 | 53 | 17.4% |
| 4 | 304 | 26 | 8.6% |
| 5, worst | 304 | 7 | 2.3% |

Including `HB` as a non-NH positive gives the same monotonic trend: 43.9%, 30.9%, 22.4%, 15.8%, and 9.2% from best to worst rank quintile.

---

## Overall conclusion

The original docking score and global rank were predictive of experimental activity in this tested set.

- Better-ranked compounds were much more likely to be active.
- Numeric-hit rate declined from ~49-53% in the very best score/rank regions to ~1-2% in the worst-ranked regions.
- The top 10,000 global ranks recovered 59.1% of all numeric Ki hits among tested compounds.
- The top 100,000 ranks recovered 96.0% of numeric Ki hits.

However, docking was not perfect:

- Many top-ranked compounds were still inactive.
- A small number of hits occurred at poor ranks.
- The dataset is a prioritized experimental subset, not a random sample of the full make-on-demand library, so these hit rates describe retrospective enrichment among tested compounds rather than absolute prospective library-wide performance.