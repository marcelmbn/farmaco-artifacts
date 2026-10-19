# KpThiL: rank candidate ligands with Boltz-2 and ADMET predictions

Using the supplied protein and candidate molecules, produce a new ranking for prospective KpThiL
ligand testing based on Boltz-2 predictions and ADMET properties.

## Starting point

KpThiL is a homodimeric ThiL enzyme from Klebsiella pneumoniae. The unpublished experimental
structure contains one non-covalently bound thiamine monophosphate (TPS) per protomer; ATP was not
resolved.

The TPS pocket in chain A was selected as representative, with the experimental dimer retained for
partner-chain contacts. Its ligand centroid is approximately `(-22.689, -6.431, 10.576)` Å.
Important substrate-contact residues include GLU263, ASN53, HIS54, and ASP215. Nearby partner-chain
residues include THR123, THR124, and ASP122. P2Rank and Pocketeer supported this pocket assignment.

The candidate list contains 50 compounds identified in the Enamine catalogue, ten PocketXMol
molecules generated for this pocket, and 45 PrexSyn analogue hits. The first two groups passed
PAINS screening and had valid RDKit descriptors. The PocketXMol molecules also passed molecular
geometry checks, but their binding poses were not validated.
The PrexSyn hits have proposed synthesis routes but no confirmed purchase availability.

## Inputs

- `candidates.csv`
- `KpThiL_refine_011.pdb`
- `target.fasta`

## Task

1. Validate and deduplicate the candidates. Check structural alerts and molecular properties
   where needed.
2. Obtain Boltz-2 complex and affinity predictions. Assess whether the leading predicted poses
   occupy the experimental TPS pocket, considering partner-chain contacts in the dimer.
3. Obtain ADMET predictions, emphasizing solubility, permeability, metabolic liabilities, and
   toxicity risks relevant to testing around 10–20 µM.
4. Rank the candidates considering affinity, prediction confidence, pocket fit, ADMET liabilities,
   chemical diversity, and practical availability. Explain the main tradeoffs.

Return a full ranked CSV and a concise report recommending a small first experimental set.
Distinguish catalogue purchase suggestions from generated candidates requiring synthesis or
availability checks.
