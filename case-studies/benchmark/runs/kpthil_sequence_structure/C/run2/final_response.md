I submitted **one** OpenFold3 prediction for the 315 residue KpThiL sequence. It returned a structure with **315/315 residues modeled** and an exact sequence match. The [PDB model](workspace/kpthil_openfold3.pdb) and [full assessment](workspace/structure_assessment.md) are saved in the workspace.

Confidence is very low: mean pLDDT **30.11**, pTM **0.107**, and **313/315 residues** have pLDDT below 50. The whole chain is poorly supported, especially residues 1–27, 91–132, and 147–191. **This model is not useful for substrate-pocket analysis or docking.**

The prediction completed successfully; **no prediction failed**.