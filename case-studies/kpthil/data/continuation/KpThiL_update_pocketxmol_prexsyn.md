# KpThiL update — persisted structure, PocketXMol, ligand triage, and PrexSyn analogs

This markdown is an update to the previous KpThiL handoff report. It records work completed after the initial pocket analysis and 50-compound purchasable test-set selection.

## Farmaco DB pointers added in this session

- Target: `target.id = 1`, name `KpThiL_refine_011`; `target.pdb = NULL`, `target.fasta = NULL`.
- Imported experimental protein structure:
  - `structure.id = 1`, kind `protein_structure`, path `KpThiL_refine_011.pdb`, `target_id = 1`.
- Cleaned protein structure:
  - `structure.id = 2`, kind `cleaned_protein`, path `sqltools/protein_cleaner/KpThiL_refine_011_clean_efab1aa3.pdb`, `source_run_id = 1`, `parent_structure_id = 1`.
- PocketXMol ligand conformer structures:
  - `structure.id = 3–12`, kind `ligand_conformer`, `source_run_id = 2`, ranks 1–10.
- Useful subsets:
  - `sub_3ef54f2e`: KpThiL target/protein subset.
  - `sub_c9181bcb`: cleaned KpThiL protein structure subset.
  - `sub_39d6ceca`: PocketXMol ligands by name prefix.
  - `sub_b42af663`: PocketXMol ligand conformer structures.
  - `sub_5029dac4`: protein-ligand pairs for target 1 with PocketXMol ligands 2, 3, 4; used for failed DiffDock attempt.
  - `sub_7715c3be`: PocketXMol ligand subset used for PrexSyn.

## New runs

| run_id | Tool | Status / notes |
|---:|---|---|
| 1 | `clean_protein_structure` | Succeeded, produced cleaned protein `structure.id = 2`. |
| 2 | `pocketxmol_sample` | Succeeded, 10/10 molecules generated. |
| 3 | `structural_alerts_screen` | Succeeded, 10/10 PocketXMol ligands passed PAINS A/B/C. |
| 4 | `rdkit_descriptors_calculate` | Failed due incorrect metric name `LogP`; superseded by run 5 using `MolLogP`. |
| 5 | `rdkit_descriptors_calculate` | Succeeded, 10/10 descriptor-valid. |
| 6 | `posebusters_bust_structure` | Succeeded, 10/10 conformers passed 12/12 mol-quality checks. |
| 7 | `diffdock_predict` | Failed for ligands 2, 3, 4: DiffDock workflow requires `target.pdb`; current target is unpublished/local and has `target.pdb = NULL`. |
| 8 | `prexsyn_search` | Succeeded for 9/10 PocketXMol ligands, top 5 analogs per ligand; ligand 10 failed from remote connection abort. |

## PocketXMol run details

- Pocket center used: TPS chain A centroid **(-22.689, -6.431, 10.576) Å**.
- Radius: **10.0 Å**.
- Protein context: cleaned KpThiL experimental structure, `structure.id = 2`.
- PocketXMol run: `run_id = 2`.
- Result: **10/10 molecules generated successfully**.
- Output SDF directory prefix: `sqltools/pocketxmol/run_ad5954ac/sbdd_pxm_20260709_024614/`.

## PocketXMol molecules and triage descriptors

All 10 molecules passed PAINS A/B/C and PoseBusters. Descriptor values are from RDKit descriptor run `run_id = 5`.

| Ligand ID | Name | SMILES | MW | MolLogP | TPSA | QED | Charge | Ro5 viol. | Assessment |
|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `pocketxmol_KpThiL_refine_011_sample_1` | `O=c1oc2c(c[n+]1C=Cc1ccccc1)c(NCc1ccccc1)[nH+]c1ccccc12` | 407.5 | 4.29 | 60.3 | 0.349 | +2 | 0 | Deprioritize: dicationic, low QED, highly aromatic. |
| 2 | `pocketxmol_KpThiL_refine_011_sample_2` | `O=c1c2nc(nc3ccnn13)CN1CCCCC1CCOCCNc1cccc(c1)N2` | 421.5 | 2.41 | 96.7 | 0.571 | 0 | 0 | **Best balanced neutral parent**; good polarity for TPS pocket. |
| 3 | `pocketxmol_KpThiL_refine_011_sample_3` | `CCn1c2nc3c(c1=O)CCN(C3)CC(O)CNc1nc3cccc(c3[nH]1)N2` | 381.4 | 1.03 | 111.1 | 0.498 | 0 | 0 | Polar neutral candidate; may engage polar anchors. |
| 4 | `pocketxmol_KpThiL_refine_011_sample_4` | `c1ccc(CN2CCN(c3c4ccccc4nc4cccnc34)CC2)nc1` | 355.4 | 3.50 | 45.2 | 0.526 | 0 | 0 | **Good compact neutral candidate**; best neutral synthesis follow-up. |
| 5 | `pocketxmol_KpThiL_refine_011_sample_5` | `Cc1nc2c3cocc3c3ncc4c(=O)nc5cccc6c1c2c3c4c56` | 335.3 | 4.37 | 68.9 | 0.304 | 0 | 0 | Deprioritize: low QED, very fused/planar. |
| 6 | `pocketxmol_KpThiL_refine_011_sample_6` | `c1ccc2c(c1)ncc1c2c2ccccc2n2c3cc4sccc4nc3nc12` | 376.4 | 5.95 | 43.1 | 0.307 | 0 | 1 | Deprioritize: high logP, one Ro5 violation, very aromatic. |
| 7 | `pocketxmol_KpThiL_refine_011_sample_7` | `O=c1c(-c2cc(-c3ccc4ccccc4c3)[nH+]cn2)c[nH]c2cccnc12` | 351.4 | 3.62 | 72.8 | 0.528 | +1 | 0 | Cationic/planar but plausible pocket binder. |
| 8 | `pocketxmol_KpThiL_refine_011_sample_8` | `c1ccc(-c2cc(NCCCN3CCCOCC3)c3c4c[nH+]ccc4nc-3[nH]2)cc1` | 402.5 | 3.67 | 67.3 | 0.483 | +1 | 0 | Flexible, cationic, morpholine-containing. |
| 9 | `pocketxmol_KpThiL_refine_011_sample_9` | `O=C(c1cccc2[nH+]c(-c3nc4ccccc4[nH]3)ccc12)N1CCOCC1` | 359.4 | 2.67 | 72.4 | 0.598 | +1 | 0 | Highest QED parent; cationic, but PrexSyn found a strong neutral-like analog. |
| 10 | `pocketxmol_KpThiL_refine_011_sample_10` | `CC1Cc2c(nc3ccccc3[n+]2Cc2cnc3c[nH]ccc2-3)C[NH+]1C` | 345.5 | 1.36 | 49.9 | 0.539 | +2 | 0 | Dicationic; deprioritize for permeability/assay behavior. |

### Preferred PocketXMol parents

1. **Ligand 2** — most balanced neutral parent.
2. **Ligand 4** — compact neutral scaffold, good follow-up candidate.
3. **Ligand 3** — neutral and polar; may preserve TPS-pocket polar-interaction potential.
4. **Ligand 9** — best QED, but cationic; useful mainly because PrexSyn found high-similarity analogs.

## Structural alerts and PoseBusters

- Structural alerts / PAINS run `run_id = 3`:
  - **10/10 valid**.
  - **10/10 passed**.
  - PAINS A/B/C counts were 0 for every PocketXMol ligand.
- PoseBusters run `run_id = 6`:
  - **10/10 passed**.
  - Each ligand conformer passed **12/12** mol checks.
  - Failed checks: none.

## DiffDock status

DiffDock was attempted on ligands **2, 3, and 4** with target 1 (`run_id = 7`) but failed for all three.

Failure reason:

```text
DiffDockTool requires target.pdb to resolve protein structure.
```

Interpretation: the local unpublished protein structure is now persisted as `Structure` rows and can be used by structure-based workflows such as PocketXMol and PoseBusters, but this DiffDock SQL workflow expects `target.pdb` to be a canonical PDB identifier and does not resolve the imported local PDB through `Structure` rows.

## PrexSyn synthesizable analog search

- PrexSyn run: `run_id = 8`.
- Input: 10 PocketXMol ligands, subset `sub_7715c3be`.
- Parameters: `top = 5`; run record only persisted top explicitly, but workflow used default sampling settings internally.
- Result: **9/10 successful**, **45 analog hits** total.
- Ligand 10 failed due remote connection abort.

### Best PrexSyn analog per successful PocketXMol parent

| Source ligand | Best similarity | Top PrexSyn analog SMILES | Triage note |
|---:|---:|---|---|
| 9 | **0.690** | `O=C(c1cccc2c(-c3nc4ccccc4[nH]3)cccc12)N1CCOCC1` | Best overall similarity; parent had highest QED but was cationic. This analog appears more neutral/drug-like. |
| 4 | **0.638** | `c1ccc(CN2CCN(c3c4ccccc4cc4ccccc34)CC2)nc1` | Best analog for a prioritized neutral parent; strong synthetic follow-up. |
| 8 | 0.575 | `c1ccc(-c2cnc(-c3ccc(NCCCN4CCCOCC4)c4ccccc34)[nH]2)cc1` | Keeps morpholine/aminopropyl motif; more extended aromaticity. |
| 7 | 0.557 | `O=c1cc(-c2c[nH]c3cccnc23)c2nc(-c3ccc4ccccc4c3)ccc2[nH]1` | Reasonable similarity, but planar/fused heteroaromatic. |
| 6 | 0.400 | `c1ccc2c(c1)ncc1nc(-c3ccc4sccc4n3)oc12` | Parent already deprioritized for high logP/Ro5 violation. |
| 3 | 0.396 | `CCn1c(N2CCc3nc(N4C[C@@H](O)CO4)[nH]c3C2)nc2ccccc2c1=O` | Best analog for polar neutral parent 3. |
| 5 | 0.393 | `Cc1nc2c(c(C)nc3ccccc32)c(C)c1-c1cnoc1` | Parent low-priority due low QED/high aromaticity. |
| 2 | 0.372 | `C1=C(C2(c3nc4ccnn4c4c3CCCC4)CCN(C3CCOCC3)CC2)CNC12CCOCC2` | Analog for best balanced parent, but similarity is modest. |
| 1 | 0.329 | `O=c1c(C=C/C=C/c2ccccc2)c(NC2CS(=O)(=O)CC2NCc2ccccc2)oc2ccccc12` | Low similarity; parent was low-priority. |

### Notable PrexSyn route snippets

**Ligand 4 analog rank 1**

Analog:

```text
c1ccc(CN2CCN(c3c4ccccc4cc4ccccc34)CC2)nc1
```

PrexSyn route uses:

- `c1ccc(CN2CCNCC2)nc1`, building block ID `EN300-15440`.
- `Brc1c2ccccc2cc2ccccc12`, building block ID `EN300-17978`.

**Ligand 9 analog rank 1**

Analog:

```text
O=C(c1cccc2c(-c3nc4ccccc4[nH]3)cccc12)N1CCOCC1
```

PrexSyn route includes morpholine and naphthalene diacid/amide chemistry; representative building blocks reported by PrexSyn include:

- `C1COCCN1`, building block ID `EN300-260532`.
- `O=C(O)c1cccc2c(C(=O)O)cccc12`, building block ID `EN300-1425987`.

**Ligand 3 analog rank 1**

Analog:

```text
CCn1c(N2CCc3nc(N4C[C@@H](O)CO4)[nH]c3C2)nc2ccccc2c1=O
```

Representative PrexSyn building blocks:

- `CCn1c(O)nc2ccccc2c1=O`, building block ID `EN300-14936`.
- `Brc1nc2c([nH]1)CNCC2`, building block ID `EN300-6473267`.
- `O[C@@H]1CNOC1`, building block ID `EN300-211205`.

## Updated recommendations

### For PocketXMol parents

Prioritize parent ligands **2, 4, and 3** if continuing with the generated structures themselves. They are neutral, pass PAINS/PoseBusters, and have no Ro5 violations.

### For synthesizable analog follow-up

Prioritize:

1. **Ligand 4 rank-1 PrexSyn analog** — strongest synthesis follow-up from a prioritized neutral parent.
2. **Ligand 9 rank-1 PrexSyn analog** — highest PrexSyn similarity overall and appears to remove/soften the charged parent liability.
3. **Ligand 3 rank-1 PrexSyn analog** — best analog for the polar neutral parent.
4. **Ligand 2 rank-1 PrexSyn analog** — connected to the best balanced parent, but similarity is modest.

## Remaining blockers / next steps

- **DiffDock blocker remains:** current SQL DiffDock workflow cannot use the local imported unpublished structure because `target.pdb` is NULL and it expects a canonical PDB identifier.
- If docking is required, use a workflow variant that accepts a persisted local `Structure` row, or export/prepare the cleaned protein and ligand SDFs for an external/local docking workflow.
- Next computational steps that are feasible in the current DB state:
  - Run supplier lookup on prioritized PrexSyn analogs if they are imported as Ligand rows.
  - Run RDKit descriptors/PAINS on selected PrexSyn analogs after import.
  - Use the persisted PocketXMol SDFs for manual inspection against the TPS pocket and key residues ASN53/HIS54/GLU263/ASP215.
