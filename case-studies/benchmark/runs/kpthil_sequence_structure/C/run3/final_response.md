One OpenFold3 prediction produced [the KpThiL model](workspace/kpthil_openfold3.pdb). It matches all **315/315 input residues**. Mean pLDDT is **92.1** and pTM is **0.765**. The poorly supported regions are residues **9–10** and **309–315** (pLDDT <70).

The model is useful for **exploratory substrate-pocket analysis**, but the leading candidate cavity includes low-confidence residue H313. Its exact shape and substrate contacts need further validation. There were **no failed structure predictions**. A first pocket-scan attempt failed because of a read-only temporary directory; the retry succeeded.

The [full report](workspace/report.md) includes pocket findings, and [per-residue confidence scores](workspace/per_residue_confidence.csv) are available as CSV.