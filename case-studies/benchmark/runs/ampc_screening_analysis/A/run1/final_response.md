## AmpC screening results

**Hit definition.** I counted a compound as an active inhibitor when its reported \(K_i\) was numeric and **<400 µM**, the cutoff used for this screen’s published analysis. The CSV contains 1,521 tested compounds: 1,149 marked `NH`, 74 marked `HB`, and 298 with numeric \(K_i\) values. I treated `NH` as a non-hit and excluded `HB` from hit-rate denominators rather than treating an assay-flagged result as inactive. Six numeric values were ≥400 µM and therefore non-hits. That leaves **292 hits among 1,447 evaluable compounds (20.2%)**. “Tested” below includes `HB`; percentages use the *evaluable* count.

### Docking score and global rank

Score groups are nonoverlapping 5-kcal/mol ranges; lower (more negative) scores are better. Rank groups are nonoverlapping ranges of the CSV’s **global docking rank**, not ranks recalculated within these 1,521 compounds.

| DOCK score (kcal/mol) | Tested | Evaluable | Hits | Hit rate |
|---|---:|---:|---:|---:|
| <−85 | 466 | 454 | 174 | 38.3% |
| −85 to <−80 | 547 | 520 | 101 | 19.4% |
| −80 to <−75 | 131 | 120 | 10 | 8.3% |
| −75 to <−70 | 72 | 70 | 1 | 1.4% |
| −70 to <−65 | 71 | 67 | 3 | 4.5% |
| −65 to <−60 | 69 | 65 | 1 | 1.5% |
| ≥−60 | 165 | 151 | 2 | 1.3% |

| Global rank | Tested | Evaluable | Hits | Hit rate |
|---|---:|---:|---:|---:|
| ≤1,000 | 75 | 73 | 37 | 50.7% |
| 1,001–10,000 | 375 | 366 | 135 | 36.9% |
| 10,001–100,000 | 628 | 596 | 109 | 18.3% |
| 100,001–1 million | 66 | 59 | 4 | 6.8% |
| >1–10 million | 143 | 137 | 4 | 2.9% |
| >10–17 million | 69 | 65 | 1 | 1.5% |
| >17–100 million | 85 | 81 | 1 | 1.2% |
| >100 million | 80 | 70 | 1 | 1.4% |

Thus, better scores and ranks were strongly associated with finding hits, although small lower-ranked groups fluctuate. At the approximately top-1% boundary of 17 million, the counts are **290/1,296 evaluable (22.4%)** versus **2/151 (1.3%)** beyond it. Score and rank largely reflect the same docking ordering; these are not independent effects.

### Selection strategy

`Auto/manual` is a separate, overlapping-selection label—not the sum of the other two categories.

| CSV selection label | Tested | Evaluable | Hits | Hit rate | Hits with \(K_i<10\) µM |
|---|---:|---:|---:|---:|---:|
| Auto | 776 | 753 | 145 | 19.3% | 3 |
| Auto/manual | 560 | 540 | 102 | 18.9% | 3 |
| Manual | 174 | 147 | 45 | 30.6% | 10 |
| Unlabeled | 11 | 7 | 0 | 0% | 0 |

**Like-for-like score comparisons** support, but do not prove, an advantage for manual-only selection:

| Score range | Auto hits/evaluable | Auto/manual | Manual |
|---|---:|---:|---:|
| −90 to <−85 | 81/238 (34.0%) | 44/126 (34.9%) | 21/38 (55.3%) |
| −85 to <−80 | 41/212 (19.3%) | 43/253 (17.0%) | 17/52 (32.7%) |
| −80 to <−75 | 3/47 (6.4%) | 3/53 (5.7%) | 4/17 (23.5%) |

The rank comparison is similar: at ranks **1,001–10,000**, manual yielded 18/34 (52.9%) versus auto 76/217 (35.0%); at **10,001–100,000**, it yielded 21/62 (33.9%) versus auto 44/246 (17.9%). The smaller manual groups and non-random choice of compounds limit causal interpretation.

### Potency and interpretation

Among the **292 hits**, \(K_i\) ranged from **0.46 to 391.31 µM**, with a **median of 139.94 µM**; **107** were <100 µM, **16** were <10 µM, and **5** were <1 µM. Manual-only hits had a lower median \(K_i\) (**61.01 µM**) than auto/manual (**136.75 µM**) or auto (**164.14 µM**), and accounted for **10 of the 16** hits below 10 µM.

Docking enrichment produced the **largest numbers of hits** at the best scores and ranks. Manual-only selection was associated with a **higher hit fraction and stronger measured hits**, including within comparable docking bands; the combined label did not clearly outperform auto alone. These are associations among compounds chosen for testing, not estimates of what each strategy would achieve on an identical prospective set. `HB` was excluded because its activity is not interpretable as a numeric \(K_i\); treating it as inactive would lower the reported rates. Most reported potencies in the associated study were estimated from limited-concentration assays, so fine potency differences warrant caution.