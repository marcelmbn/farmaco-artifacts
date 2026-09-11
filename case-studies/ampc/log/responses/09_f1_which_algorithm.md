I used two molecular generation workflows:

1. **MolMIM molecule sampler**
   - Main generator used for prioritized analogs.
   - Algorithm: similarity-constrained latent-space sampling around the strongest AmpC hit ligands.
   - Seeds: the 9 strongest CSV hits with numeric **Ki ≤2 µM**.
   - Settings inferred by the workflow:
     - `num_molecules`: 20 per seed
     - `min_similarity`: 0.6
   - Output: 80 generated analogs.
   - These were the analogs that produced the final prioritized candidates.

2. **GenMol**
   - Secondary motif-based generation attempt.
   - Prompted around the phenolic aryl-sulfonamide AmpC motif.
   - Output: 25 generated molecules.
   - Most were too small or lost too much of the AmpC pharmacophore, so they were not prioritized.

In short: the main candidate-generation algorithm was **NVIDIA MolMIM**, used for similarity-constrained analog generation from the strongest AmpC hits.