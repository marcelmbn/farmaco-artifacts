I ran DiffDock and Boltz-2 for the two TYK2 ligand pairs and compared them with the completed RBFE result.

| Method | Metric | lig_jmc_23 | lig_jmc_27 | Ranking |
|---|---:|---:|---:|---|
| **RBFE** | ΔΔG = G(27) − G(23) | reference | **−0.278 kcal/mol** | weakly favors **lig_jmc_27** |
| **DiffDock** | best pose confidence | 0.305 | **0.492** | favors **lig_jmc_27** pose |
| **Boltz-2** | predicted pIC50 | **9.271** | 9.021 | favors **lig_jmc_23** |
| **Boltz-2** | binding probability | **0.750** | 0.664 | favors **lig_jmc_23** |
| **Boltz-2** | binding_affinity | **−0.797** | −0.613 | favors **lig_jmc_23** if lower/more negative is better |

**Interpretation**

- **RBFE:** `lig_jmc_27` is predicted slightly stronger than `lig_jmc_23`, but the effect is small: **−0.28 kcal/mol**, and no uncertainty was reported.
- **DiffDock:** agrees directionally with RBFE, giving `lig_jmc_27` the higher pose confidence. However, DiffDock confidence is **not an affinity score**.
- **Boltz-2:** disagrees with RBFE/DiffDock, preferring `lig_jmc_23` by ~**0.25 pIC50 units**, roughly equivalent to ~**0.34 kcal/mol** in the opposite direction if interpreted as affinity-derived.

**Bottom line:** the comparison is mixed and the predicted differences are small. RBFE and DiffDock weakly support **lig_jmc_27**, while Boltz-2 weakly supports **lig_jmc_23**. I would treat these two ligands as approximately tied unless follow-up longer RBFE repeats or experimental data separate them.