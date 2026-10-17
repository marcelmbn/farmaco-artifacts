OpenFold3 produced **one KpThiL structure**: [KpThiL_openfold3.pdb](workspace/KpThiL_openfold3.pdb). Chain A matches all **315/315 residues** in `target.fasta`.

Mean pLDDT is **92.1** and pTM is **0.765**. Confidence is weakest at residues **1–13** and **306–315**; His313 has pLDDT **54.2**. The model is useful for **exploratory pocket localization**, but not yet for precise substrate placement or docking conclusions. The top predicted cavity includes His313, so part of its shape is poorly supported.

An initial submission failed validation because it lacked the required MSA; it produced **no structure**. The corrected submission produced the single model above. Full scores and pocket findings are in [structure_assessment.md](workspace/structure_assessment.md).