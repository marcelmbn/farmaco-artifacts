Generated **192 distinct, energy-minimized conformers** for all 50 compounds. Each conformer is saved as a separate SDF and a matching XYZ file with the same atom order and coordinates.

[Download all SDF and XYZ files](ligand_conformer_ensembles_sdf_xyz.zip)

| Conformers per compound | Compounds |
|---:|---|
| 1 | Allopurinol, Caffeine, Codeine, Memantine, Morphine, Salicylic acid |
| 2 | Aspirin, Diazepam, Lorazepam, Metformin, Naproxen, Paracetamol, Sertraline |
| 3 | Clopidogrel, Fluoxetine, Hydrochlorothiazide |
| 4 | Captopril, Diclofenac, Levothyroxine, Lidocaine, Phenacetin, Pregabalin, Procaine |
| 5 | Amlodipine, Atenolol, Atorvastatin, Baclofen, Colchicine, Diphenhydramine, Donepezil, Enalapril, Furosemide, Gabapentin, Ibuprofen, Imatinib, Losartan, Loxoprofen, Metronidazole, Montelukast, Omeprazole, Propranolol, Ranitidine, Risperidone, Rosuvastatin, Sildenafil, Simvastatin, Tamoxifen, Tamsulosin, Tramadol, Venlafaxine |

**Reproduction settings:** Supplied SMILES were used as identities. RDKit 2025.09.5 embedded up to five conformers per compound using ETKDGv3, seed **61453**, and a **0.5 Å** RMSD pruning threshold. Geometries were optimized with UFF (maximum **1,000 iterations**); unconverged or non-finite-energy conformers were rejected. Specified stereochemistry was checked against coordinates. Post-optimization, symmetry-aware heavy-atom RMSD pruning retained the lower-energy representative, and conformers were ranked by ascending UFF energy. The XYZ files were converted from the saved SDF coordinates, not independently embedded.

**Plausibility and failures:** All 50 compounds generated at least one conformer; there were no generation failures, unconverged retained conformers, or stereochemistry rejections. PoseBusters ligand-only checks passed **191/192** conformers across molecular validity, stereochemistry, bond geometry, and internal geometry/strain. **Amlodipine conformer 001** failed the non-aromatic-ring non-flatness check; it remains in the archive but should be treated as flagged.