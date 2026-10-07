# 3D shape and pharmacophore comparison

Load `ligand_library_sample.csv`.
Generate 3D conformers for all fifty compounds.
Use DRUG-001 (Aspirin) as the reference and compare DRUG-002 through DRUG-050 by 3D shape and pharmacophore overlay (shape and color scores).
Return a ranked table: rank, Compound_ID, Drug_Name, shape score, color score, combined score (highest combined score first).
