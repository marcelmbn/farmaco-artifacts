## Docking rank versus experimental activity

I treated compounds with a **numeric `Ki (uM)`** as experimental hits/binders.  
Rows annotated `NH` were treated as non-hits. Rows annotated `HB` were excluded from the main hit-rate denominator because they appear to be assay/interference/background flags.

- Total compounds: **1,521**
- Numeric Ki / hits: **298**
- `NH`: **1,149**
- `HB`: **74**
- Evaluable compounds excluding `HB`: **1,447**
- Overall hit rate, excluding `HB`: **20.6%**
- Overall hit rate, counting `HB` as non-hit: **19.6%**

## Hit rate by global docking-rank region

Lower `Global rank` is better.

| Global rank region | Total tested | Hits | HB | Evaluable N | Hit rate excl. HB |
|---:|---:|---:|---:|---:|---:|
| ≤100 | 12 | 8 | 1 | 11 | **72.7%** |
| 101–1,000 | 63 | 29 | 1 | 62 | **46.8%** |
| 1,001–10,000 | 375 | 139 | 9 | 366 | **38.0%** |
| 10,001–100,000 | 628 | 110 | 32 | 596 | **18.5%** |
| 100,001–1,000,000 | 66 | 4 | 7 | 59 | **6.8%** |
| 1,000,001–10,000,000 | 143 | 4 | 6 | 137 | **2.9%** |
| 10,000,001–100,000,000 | 154 | 3 | 8 | 146 | **2.1%** |
| >100,000,000 | 80 | 1 | 10 | 70 | **1.4%** |

### Cumulative hit rate by rank cutoff

| Rank cutoff | Tested compounds | Hits | Hit rate excl. HB |
|---:|---:|---:|---:|
| ≤100 | 12 | 8 | **72.7%** |
| ≤1,000 | 75 | 37 | **50.7%** |
| ≤10,000 | 450 | 176 | **40.1%** |
| ≤100,000 | 1,078 | 286 | **27.6%** |
| ≤1,000,000 | 1,144 | 290 | **26.5%** |
| ≤10,000,000 | 1,287 | 294 | **23.9%** |
| ≤100,000,000 | 1,441 | 297 | **21.6%** |
| Full set | 1,521 | 298 | **20.6%** |

## Hit rate by DOCK-score region

More negative DOCK scores are better.

| DOCK score region, kcal/mol | Total tested | Hits | HB | Evaluable N | Hit rate excl. HB |
|---:|---:|---:|---:|---:|---:|
| ≤ −95 | 6 | 2 | 1 | 5 | **40.0%** |
| −95 to −90 | 49 | 27 | 1 | 48 | **56.2%** |
| −90 to −85 | 417 | 149 | 10 | 407 | **36.6%** |
| −85 to −80 | 553 | 102 | 27 | 526 | **19.4%** |
| −80 to −75 | 119 | 10 | 11 | 108 | **9.3%** |
| −75 to −70 | 72 | 1 | 2 | 70 | **1.4%** |
| −70 to −60 | 198 | 5 | 12 | 186 | **2.7%** |
| > −60 | 107 | 2 | 10 | 97 | **2.1%** |

## Quartile analysis

Because `Global rank` is essentially ordered by docking score, the score and rank quartile results are nearly identical.

| Tested-set quartile | Rank / score region | Hits | HB | Hit rate excl. HB |
|---|---:|---:|---:|---:|
| Best Q1 | ranks 36–8,247; scores −100.58 to −85.52 | 153 | 9 | **41.1%** |
| Q2 | ranks 8,255–20,760; scores −85.52 to −83.36 | 90 | 12 | **24.5%** |
| Q3 | ranks 20,888–355,414; scores −83.35 to −75.98 | 47 | 29 | **13.4%** |
| Worst Q4 | ranks 359,502–778,683,475; scores −75.95 to −28.00 | 8 | 24 | **2.2%** |

The best quartile is therefore enriched roughly **19-fold** over the worst quartile by hit rate.

## Predictive relationship

- Docking score/rank clearly enriches for activity.
- ROC-style discrimination using score or rank gives an approximate AUC of **0.76**, indicating meaningful retrospective enrichment.
- Better scores and ranks are strongly associated with a higher probability of obtaining a measurable Ki.
- However, among compounds that were active, docking rank only weakly tracks potency:
  - Spearman correlation of score vs numeric Ki among hits: **~0.16**
  - Spearman correlation of rank vs numeric Ki among hits: **~0.16**

## Interpretation

The original docking scores and global ranks **do predict experimental activity at the enrichment level**: top-ranked compounds were much more likely to be active than poorly ranked compounds.

However, docking rank is not a precise predictor of potency. The best Ki in the dataset, **0.46 µM**, occurred at global rank **25,807** with DOCK score **−82.79 kcal/mol**, not among the very top-ranked compounds. Thus, docking was useful for prioritizing active-enriched regions of chemical space, but experimental potency was not strictly determined by rank.