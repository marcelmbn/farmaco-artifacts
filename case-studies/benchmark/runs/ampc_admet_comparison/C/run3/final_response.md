I predicted all seven requested endpoints for **all 50 compounds** in `ampc_ligands.csv`. All SMILES were valid, every response matched its input, and there were **no missing predictions or failed assessments**. The [full 50-compound comparison](workspace/ampc_admet_report.md) includes each result and its selection or exclusion reason; the [CSV](workspace/ampc_admet_predictions.csv) retains full precision.

Solubility is **log₁₀(mol/L)**, so higher (less negative) is better. Hepatocyte clearance is **µL/min/10⁶ cells** and microsomal clearance is **µL/min/mg protein**; lower suggests greater metabolic stability. HIA, hERG, AMES, and DILI are unitless model scores: higher HIA favors absorption, while lower hERG, AMES, and DILI scores favor lower predicted risk. These classifier scores are not measured clinical probabilities.

| Shortlist, ranked | Solubility | HIA | Hepatocyte / microsome clearance | hERG | AMES | DILI |
|---|---:|---:|---:|---:|---:|---:|
| Z6615014498 | -2.15 | 0.98 | 17.9 / 13.4 | 0.08 | 0.04 | 0.96 |
| Z6615014525 | -2.69 | 0.95 | 27.0 / 11.6 | 0.11 | 0.03 | 0.93 |
| Z6615022375 | -2.51 | 0.94 | 18.2 / 9.2 | 0.18 | 0.04 | 0.95 |
| Z6615020109 | -2.38 | 0.87 | 9.0 / 4.1 | 0.04 | 0.17 | 0.89 |
| Z6615014517 | -2.52 | 0.92 | 25.7 / 9.3 | 0.11 | 0.04 | 0.95 |
| Z6615022459 | -2.87 | 0.95 | 24.0 / 9.2 | 0.26 | 0.03 | 0.94 |
| Z6615022373 | -3.03 | 0.92 | 24.0 / 11.9 | 0.16 | 0.05 | 0.95 |
| Z3523549303 | -3.39 | 0.91 | 10.1 / 5.9 | 0.30 | 0.26 | 0.62 |
| Z6615014448 | -3.01 | 0.97 | 29.9 / 19.7 | 0.26 | 0.04 | 0.91 |
| Z6615022393 | -3.64 | 1.00 | 28.2 / 16.6 | 0.17 | 0.01 | 0.93 |

The shortlist uses a documented, weighted balance score; it is a prioritization aid, not a validated drug score. **Liver risk is the main limitation:** every DILI score exceeds 0.5, including all ten shortlisted compounds. Z3523549303 has the lowest DILI score on the shortlist, at the cost of higher hERG and AMES scores than most other leaders. Z6615020109 has the lowest predicted clearance and hERG score, but lower HIA and a higher AMES score.

Among the exclusions, 11 compounds have hERG scores at or above 0.5, and Z6615072286 has an AMES score above 0.5. Others lose ground on solubility, clearance, or their combined profile; the report records the leading reason for each of the remaining 40 compounds. These predictions support follow-up testing, particularly for liver toxicity, before advancement.