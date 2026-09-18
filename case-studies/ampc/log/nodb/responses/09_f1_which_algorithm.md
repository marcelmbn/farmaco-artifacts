I used two generative/analog-design workflows:

1. **MolMIM**
   - A molecular generation model that starts from a seed SMILES and searches nearby chemical space.
   - I used it in **QED-optimization mode**, so it proposed analogs similar to the strongest AmpC hits while trying to improve drug-likeness.
   - Main settings used:
     - Seed ligands: strongest AmpC hits, e.g. ZINCox000008HLjQ, ZINCox0000081DUA, ZINCnA000006ySao
     - Objective: maximize **QED**
     - Minimum similarity: ~0.65
     - Generated ~20 molecules per seed

2. **PrexSyn**
   - A synthesis-aware analog search/generation workflow.
   - It proposes analogs with plausible synthetic routes from available building blocks.
   - I used it to find makeable analogs of the strongest hits and cocrystal-validated ligands.
   - Main settings used:
     - Seed ligands: strongest hit and 9DHL cocrystal ligand
     - Top analogs returned: 10
     - Number of samples: 64
     - Maximum route length: 16

Then I filtered/ranked the generated candidates using:

- RDKit molecular descriptors
- Structural-alert screens
- ADMET-AI predictions when available
- Similarity to known active hits
- Supplier/make-on-demand availability

So, in short: **MolMIM for QED-guided local molecular generation**, and **PrexSyn for synthesis-aware analog generation/search**.