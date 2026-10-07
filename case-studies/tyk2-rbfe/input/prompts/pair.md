# TYK2 relative binding free energy benchmark

## Files to upload

- [protein.pdb](assets/tyk2_rbfe/protein.pdb)
- [lig_jmc_23.sdf](assets/tyk2_rbfe/lig_jmc_23.sdf)
- [lig_jmc_27.sdf](assets/tyk2_rbfe/lig_jmc_27.sdf)

## Prompt

I’ve uploaded a TYK2 protein structure and two ligands, `lig_jmc_23` and `lig_jmc_27`, with their proposed binding poses. Run a relative binding free energy (RBFE) calculation to estimate which ligand binds more strongly.

Inspect the inputs and use Anu’s recommended cost-conscious benchmarking settings: one protocol, one repeat (`protocol_repeats=1`), 0.5 ns (500 ps) equilibration (`equil_length=0.5`), and 2 ns production (`prod_length=2.0`). Do not increase these simulation lengths or the number of protocols or repeats for this test. Make other routine preparation and configuration decisions yourself, briefly explaining your choices.

Submit exactly one job and return its job ID and current status. Don’t wait for completion; we’ll retrieve and assess the results in a later interaction.
