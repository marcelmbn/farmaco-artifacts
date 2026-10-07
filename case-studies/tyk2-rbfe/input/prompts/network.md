# TYK2 RBFE network design

## Files to upload

Upload the protein structure and all 13 ligand SDFs listed below:

- [protein.pdb](assets/tyk2_rbfe_network/protein.pdb)
- [lig_ejm_31.sdf](assets/tyk2_rbfe_network/ligands/lig_ejm_31.sdf)
- [lig_ejm_42.sdf](assets/tyk2_rbfe_network/ligands/lig_ejm_42.sdf)
- [lig_ejm_43.sdf](assets/tyk2_rbfe_network/ligands/lig_ejm_43.sdf)
- [lig_ejm_45.sdf](assets/tyk2_rbfe_network/ligands/lig_ejm_45.sdf)
- [lig_ejm_46.sdf](assets/tyk2_rbfe_network/ligands/lig_ejm_46.sdf)
- [lig_ejm_47.sdf](assets/tyk2_rbfe_network/ligands/lig_ejm_47.sdf)
- [lig_ejm_48.sdf](assets/tyk2_rbfe_network/ligands/lig_ejm_48.sdf)
- [lig_ejm_50.sdf](assets/tyk2_rbfe_network/ligands/lig_ejm_50.sdf)
- [lig_ejm_54.sdf](assets/tyk2_rbfe_network/ligands/lig_ejm_54.sdf)
- [lig_ejm_55.sdf](assets/tyk2_rbfe_network/ligands/lig_ejm_55.sdf)
- [lig_jmc_23.sdf](assets/tyk2_rbfe_network/ligands/lig_jmc_23.sdf)
- [lig_jmc_27.sdf](assets/tyk2_rbfe_network/ligands/lig_jmc_27.sdf)
- [lig_jmc_28.sdf](assets/tyk2_rbfe_network/ligands/lig_jmc_28.sdf)

For an independent proposal, do not upload `rbfe_pairs.csv`, `pair_inputs/`, or
`metadata/tyk2_rbfe_edges.yml`. These specify the reference network and can be
introduced afterward for comparison. They are not included in these assets.

## Prompt

I’ve uploaded a TYK2 protein structure and 13 ligands with their proposed binding poses. Design an RBFE network to estimate their relative binding affinities efficiently.

Inspect the ligands and poses, identify potential challenges for alchemical transformations, and propose a network that balances computational cost, expected reliability, and opportunities for checking consistency. Choose an appropriate network-design method and explain your assumptions and tradeoffs.

Show the proposed network and an edge table with your reasoning for each transformation. Distinguish a minimal initial set of calculations from additional edges that would improve confidence, and highlight decisions where expert review would be valuable. Be explicit about which assessments you actually computed and which are qualitative.

Present the proposal for my review before submitting any simulations.
