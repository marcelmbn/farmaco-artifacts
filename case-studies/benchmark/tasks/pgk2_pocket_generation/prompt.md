# PGK2 pocket-conditioned generation

Use `receptor.pdb` and the bound pose `reference_ligand.sdf` to define the PGK2 pocket.
Generate 30 new molecules based on that three-dimensional pocket.
Assess molecular validity, properties, structural alerts, receptor clashes and protein contacts.
Identify poses with hydrogen-bond or hydrophobic contacts to TYR242.
Select up to ten candidates with the best balance of pocket fit and molecular properties.
Report candidate SMILES, pose evidence and selection reasons, accounting for unsuccessful samples.
