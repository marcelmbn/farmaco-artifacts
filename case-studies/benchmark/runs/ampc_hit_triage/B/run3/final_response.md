## AmpC compounds meeting the follow-up criteria

**34 compounds** have a numeric experimental Ki ≤ 50 µM, calculated molecular weight ≤ 500 g/mol, calculated logP ≤ 5, and **no matches** in PAINS_A, PAINS_B, PAINS_C, or Brenk. QED is reported for context; it was not a selection cutoff.

| Compound ID | Ki (µM) | MW (g/mol) | logP | QED |
|---|---:|---:|---:|---:|
| Z6615019214 | 0.46 | 366.83 | 2.74 | 0.742 |
| Z6615018018 | 0.75 | 347.82 | 4.31 | 0.742 |
| Z6615017509 | 0.86 | 389.29 | 4.42 | 0.695 |
| Z6615017782 | 0.95 | 366.83 | 2.76 | 0.874 |
| Z6615022372 | 0.98 | 373.88 | 3.03 | 0.843 |
| Z6615014610 | 1.00 | 383.26 | 4.36 | 0.705 |
| Z6615017736 | 1.89 | 348.81 | 3.70 | 0.756 |
| Z6615017422 | 3.13 | 385.84 | 3.77 | 0.843 |
| Z6615016774 | 4.64 | 367.79 | 4.25 | 0.722 |
| Z2275216423 | 6.49 | 355.84 | 3.77 | 0.827 |
| Z6615022433 | 13.57 | 366.37 | 2.60 | 0.867 |
| Z2610488449 | 13.80 | 315.33 | 2.72 | 0.787 |
| Z2234667624 | 16.64 | 401.27 | 3.63 | 0.819 |
| Z6615020027 | 17.60 | 416.66 | 4.42 | 0.758 |
| Z6615020558 | 20.72 | 364.81 | 2.94 | 0.659 |
| Z2027059604 | 21.14 | 350.78 | 3.50 | 0.751 |
| Z2596056833 | 22.96 | 352.38 | 2.94 | 0.762 |
| Z6615014692 | 25.20 | 382.65 | 3.65 | 0.753 |
| Z3035221028 | 26.29 | 345.42 | 3.13 | 0.842 |
| Z6615020040 | 26.42 | 367.81 | 2.74 | 0.868 |
| Z2775043007 | 30.78 | 333.79 | 1.62 | 0.878 |
| Z6615018801 | 32.62 | 372.79 | 0.37 | 0.690 |
| Z6615015390 | 32.79 | 371.42 | 1.77 | 0.849 |
| Z6615036658 | 35.90 | 387.87 | 2.94 | 0.794 |
| Z6615017593 | 36.74 | 357.38 | 2.63 | 0.873 |
| Z6615017518 | 37.84 | 390.25 | 2.39 | 0.835 |
| Z6615018339 | 39.93 | 418.70 | 3.09 | 0.800 |
| Z2027061106 | 42.34 | 361.78 | 3.00 | 0.855 |
| Z7044112626 | 42.59 | 365.37 | −3.41 | 0.534 |
| Z6615014745 | 42.71 | 418.24 | 1.99 | 0.774 |
| Z6615017528 | 43.53 | 438.25 | 3.43 | 0.721 |
| Z6615022384 | 44.63 | 380.85 | 2.97 | 0.834 |
| Z6615017597 | 44.97 | 429.32 | 3.14 | 0.630 |
| Z6615015126 | 47.38 | 369.46 | 3.10 | 0.760 |

**Methods and counts.** I read `Ki_uM` from `ampc_screening.csv` and used the supplied SMILES with RDKit 2025.09.3 to calculate molecular weight, MolLogP, and QED and to screen the four specified FilterCatalogs separately. Of 1,521 rows, **298** had numeric Ki values; **57** met the Ki cutoff. None of those 57 exceeded either property limit. Among them, **21** matched PAINS_B, **5** matched Brenk, and **3** matched both, excluding **23 distinct compounds**. PAINS_A and PAINS_C had no matches among the 57. The PAINS_B matches were predominantly the `sulfonamide_A(43)` alert; Brenk findings included beta-keto/anhydride, nitro-group, catechol, and hydroquinone alerts. Every compound in the table had zero matches in all four catalogs.

**Unsuccessful or unavailable assessments.** No numeric-Ki row failed SMILES parsing or property/alert calculation. The other **1,223 rows lacked numeric Ki** and therefore could not be assessed for selection under the requested potency rule; this is not a finding that they are inactive.

These results support **prioritizing**, not validating, the 34 as practical follow-up candidates on the specified evidence. Alert-free status does not establish assay specificity or safety, and calculated MW, logP, and QED do not establish solubility, permeability, or exposure. Confirmatory potency and orthogonal/artefact-control assays remain needed. In particular, **Z7044112626 is represented as a sodium salt**; its whole-SMILES calculated properties warrant checking against the intended assay species before comparing it with neutral compounds.