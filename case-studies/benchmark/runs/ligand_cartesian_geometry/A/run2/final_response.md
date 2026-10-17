Generated **192 energy-minimized conformers for all 50 compounds** in `ligand_library_sample.csv`. Each conformer is saved as a separate SDF and a matching-coordinate XYZ file.

[Download all SDF and XYZ files](ligand_conformer_ensembles_sdf_xyz.zip)

| Conformers per compound | Compounds |
|---:|---|
| **1** | Caffeine, Salicylic acid, Morphine, Codeine, Allopurinol, Memantine |
| **2** | Aspirin, Paracetamol, Metformin, Naproxen, Sertraline, Diazepam, Lorazepam |
| **3** | Fluoxetine, Hydrochlorothiazide, Clopidogrel |
| **4** | Diclofenac, Phenacetin, Procaine, Lidocaine, Captopril, Levothyroxine, Pregabalin |
| **5** | Ibuprofen, Loxoprofen, Diphenhydramine, Atorvastatin, Simvastatin, Losartan, Amlodipine, Omeprazole, Ranitidine, Metronidazole, Propranolol, Atenolol, Enalapril, Furosemide, Colchicine, Imatinib, Sildenafil, Montelukast, Rosuvastatin, Tamsulosin, Tamoxifen, Risperidone, Donepezil, Baclofen, Gabapentin, Venlafaxine, Tramadol |

**Reproduction settings:** RDKit 2025.09.5 ETKDGv3 embedding; seed **61453**; up to five conformers per SMILES; 0.5 Å RMSD pruning during embedding and symmetry-aware heavy-atom RMSD pruning after optimization; UFF optimization with a 1,000-iteration maximum and default convergence tolerances. Unconverged conformers were rejected, and retained conformers were ranked by ascending UFF energy. Defined stereochemistry was checked against the generated coordinates. The XYZ files were converted from the saved SDFs, **not independently embedded**.

**Geometric checks:** All 192 retained conformers converged under UFF, had finite energies, and passed the generation stereochemistry check. XYZ atom identities, counts, and coordinates were checked against their SDF counterparts. In ligand-only PoseBusters checks, **191/192 passed**; Amlodipine conformer 1 was flagged for *non-aromatic ring non-flatness* and remains in the archive for inspection. There were **no complete generation failures**; compounds with fewer than five conformers had fewer distinct geometries survive embedding and pruning.