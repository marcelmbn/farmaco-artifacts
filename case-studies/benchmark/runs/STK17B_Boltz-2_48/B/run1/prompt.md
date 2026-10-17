# STK17B (DRAK2)

Load the CSV file `Reductive_Amination_Ligands_48.csv` and extract the 48 ligands.
Use these ligands together with the STK17B (DRAK2) kinase sequence from PDB 6ZJF as input for Boltz-2.
Run Boltz-2 binding predictions for all ligands.
Return a ranked table including: rank, SMILES, and Boltz-2 binding metrics for all ligands.
Select the top five ligands and perform interaction analysis on their predicted binding poses.
Identify and report key interactions including hydrogen bonds, π–π stacking, salt bridges, and hydrophobic contacts.
Pay specific attention to interactions in the kinase hinge region (backbone hydrogen bonds typical for kinase inhibitors).
