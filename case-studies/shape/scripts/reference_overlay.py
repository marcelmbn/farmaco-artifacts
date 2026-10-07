"""Independent, conformer-converged reference ranking for the aspirin shape/color task.

Requires RDKit. Writes analysis/reference_ranking.csv, against which
reproduce_paper_numbers.py measures each run's ranking.

Same scoring function as all three runs (RDKit rdShapeAlign.AlignMol, heavy atoms,
color features on, opt_param=0.5, combined = shape + color), but with far more conformational
sampling than any run: up to N_PROBE ETKDGv3/MMFF94 conformers per probe against N_REF aspirin
conformers, keeping the best combined score per probe.
"""

import csv
import subprocess
from pathlib import Path

from rdkit import Chem, rdBase
from rdkit.Chem import AllChem, rdShapeAlign

ROOT = Path(__file__).resolve().parents[1]
SEED = 42
N_PROBE = 30
N_REF = 10
OBABEL = {"COc1ccc2c3c1O[C@H]1[C@@H](O)C=C[C@H]4[C@@H](C3)N(C)CC[C@@]41C2"}  # codeine, DRUG-023


def conformers(smiles, n):
    if smiles in OBABEL:
        # ETKDG does not terminate on codeine's fused, stereo-dense ring system (the Codex run
        # hit the same failure); the scaffold is rigid, so one Open Babel --gen3d conformer.
        sdf = subprocess.run(
            ["obabel", "-ismi", "-osdf", "--gen3d"], input=smiles + "\n", text=True, capture_output=True, check=True
        ).stdout
        mol = Chem.MolFromMolBlock(sdf, removeHs=False)
        assert Chem.MolToSmiles(Chem.RemoveHs(mol)) == Chem.CanonSmiles(smiles), "Open Babel changed the molecule"
        ids = [0]
    else:
        mol = Chem.AddHs(Chem.MolFromSmiles(smiles))
        params = AllChem.ETKDGv3()
        params.randomSeed = SEED
        ids = list(AllChem.EmbedMultipleConfs(mol, numConfs=n, params=params))
    AllChem.MMFFOptimizeMoleculeConfs(mol, maxIters=2000)
    return Chem.RemoveHs(mol), ids


def main():
    rows = list(csv.DictReader(open(ROOT / "input/ligand_library_sample.csv", newline="")))
    ref_row = next(r for r in rows if r["Compound_ID"] == "DRUG-001")
    ref, ref_ids = conformers(ref_row["smiles"], N_REF)
    results = []
    for row in rows:
        if row is ref_row:
            continue
        probe, probe_ids = conformers(row["smiles"], N_PROBE)
        shape, color = max(
            (rdShapeAlign.AlignMol(ref, Chem.Mol(probe), r, p, True, 0.5) for r in ref_ids for p in probe_ids),
            key=sum,
        )
        results.append((row["Compound_ID"], row["Drug_Name"], shape, color, len(probe_ids)))
        print(row["Compound_ID"], f"{shape + color:.4f}", flush=True)
    results.sort(key=lambda r: -(r[2] + r[3]))
    with open(ROOT / "analysis/reference_ranking.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["rank", "Compound_ID", "Drug_Name", "shape_score", "color_score", "combined_score", "probe_conformers"])
        for rank, (cid, name, shape, color, n) in enumerate(results, 1):
            writer.writerow([rank, cid, name, f"{shape:.4f}", f"{color:.4f}", f"{shape + color:.4f}", n])
    print("RDKit", rdBase.rdkitVersion, "reference conformers", len(ref_ids))


if __name__ == "__main__":
    main()
