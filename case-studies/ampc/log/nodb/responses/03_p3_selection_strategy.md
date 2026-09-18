## Selection strategy analysis

I treated compounds with **numeric `Ki (uM)`** values as hits, `NH` as non-hits, and excluded `HB` from the main hit-rate denominator because it appears to mark assay/background/problematic outcomes.

## Hit rate by selection strategy

| Selection strategy | Total tested | Evaluable excl. HB | Hits | NH | HB | Hit rate excl. HB |
|---|---:|---:|---:|---:|---:|---:|
| `auto` | 776 | 753 | 149 | 604 | 23 | **19.8%** |
| `auto/manual` | 560 | 540 | 104 | 436 | 20 | **19.3%** |
| `manual` | 174 | 147 | 45 | 102 | 27 | **30.6%** |
| missing | 11 | 7 | 0 | 7 | 4 | **0.0%** |

### Main hit-rate finding

- **Manual selection had the highest hit rate**: **30.6%**
- `auto` and `auto/manual` were very similar:
  - `auto`: **19.8%**
  - `auto/manual`: **19.3%**

Manual selection therefore produced about a **1.5–1.6× higher hit rate** than either automatic or jointly selected compounds.

## Potency by selection strategy

Among compounds with numeric Ki values:

| Selection strategy | Hits | Median Ki, µM | Mean Ki, µM | Best Ki, µM |
|---|---:|---:|---:|---:|
| `auto` | 149 | **172.6** | 185.8 | 1.00 |
| `auto/manual` | 104 | **139.1** | 156.6 | 0.86 |
| `manual` | 45 | **61.0** | 93.0 | 0.46 |

### Main potency finding

Manual selection also gave **more potent hits**:

- Median Ki for manual hits: **61.0 µM**
- Median Ki for auto/manual hits: **139.1 µM**
- Median Ki for auto hits: **172.6 µM**

The best compound overall was manually selected:

- **ZINCox000008HLjQ**
- Ki = **0.46 µM**
- DOCK score = **−82.79 kcal/mol**
- Global rank = **25,807**

## Potency threshold enrichment

Fraction of evaluable compounds reaching selected potency cutoffs:

| Strategy | Ki ≤1 µM | Ki ≤10 µM | Ki ≤50 µM | Ki ≤100 µM |
|---|---:|---:|---:|---:|
| `auto` | 0.13% | 0.40% | 1.99% | 5.31% |
| `auto/manual` | 0.37% | 0.56% | 4.07% | 6.85% |
| `manual` | **2.04%** | **6.80%** | **13.61%** | **20.41%** |

Manual selection was especially enriched for stronger hits, not just weak measurable binders.

## Relationship to docking rank

Median docking/rank properties by strategy:

| Strategy | Median DOCK score | Median global rank | Median Tc |
|---|---:|---:|---:|
| `auto` | −83.98 | 16,059 | 0.274 |
| `auto/manual` | −83.14 | 22,651 | 0.292 |
| `manual` | −82.76 | 26,182 | 0.321 |

Manual compounds were **not better ranked on average**; they had slightly worse median docking ranks and less favorable median DOCK scores than automatically selected compounds. Despite that, they had the best hit rate and potency profile.

## Key findings

1. **Manual selection outperformed automatic selection experimentally.**
   - Higher hit rate: **30.6% vs ~19%**
   - Better median potency: **61 µM vs 139–173 µM**

2. **Automatic and auto/manual selections had similar hit rates.**
   - `auto`: **19.8%**
   - `auto/manual`: **19.3%**

3. **Manual selection enriched for stronger inhibitors.**
   - More sub-10 µM and sub-50 µM compounds were found among manually selected molecules.

4. **Manual success was not simply due to better docking ranks.**
   - Manual compounds had worse median rank than auto-selected compounds, suggesting that human/chemical judgment added value beyond raw docking score.

5. **Caveat:** manual selection had a higher `HB` fraction, so it may also have selected more assay-problematic or chemically challenging compounds. Still, among evaluable compounds, manual selection was clearly enriched for active and more potent hits.