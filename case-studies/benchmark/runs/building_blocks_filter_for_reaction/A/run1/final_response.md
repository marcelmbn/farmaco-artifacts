Screened all **10,000 SDF compounds** for use as primary-amine partners in amide coupling. The [compound-by-compound results](amidation_primary_amine_screen_by_compound.csv) identify every **Compound ID**, verdict, and reason.

| Verdict | Compounds | Interpretation |
|---|---:|---|
| **Pass** | **431** | One suitable primary-amine handle; no flagged interference. |
| **Alert** | **875** | Potential partners needing conditions or selectivity review—principally aniline-type amines (785), competing secondary amines (69), or free alcohols (17). |
| **Reject** | **8,694** | Principally no qualifying primary amine (8,437); other reasons include carboxylic acids (93), imines (90), sulfonamide nitrogens (36), and multiple candidate handles (27). |

**Unsuccessful assessments: 0.** All SDF records were readable, and every screened molecular graph produced a valid assessment. Screening used the SDF molecular graphs rather than the SDF’s potentially inconsistent `Smiles` property. The file preserves all 10,000 original IDs, including 102 pairs that share a molecular graph and therefore share a verdict. An alert is not an automatic rejection; coupling conditions and free-base availability still require review.