"""Reproducible aspirin shape and pharmacophore-color comparison."""

import csv
import subprocess
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import AllChem, rdShapeAlign


ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "ligand_library_sample.csv"
CONFORMERS = ROOT / "all_conformers.sdf"
OVERLAYS = ROOT / "best_overlays.sdf"
OUTPUT = ROOT / "aspirin_3d_ranked.csv"
SEED = 20261007
N_CONFS = 10


def make_conformers(smiles):
    mol = Chem.AddHs(Chem.MolFromSmiles(smiles))
    params = AllChem.ETKDGv3()
    params.randomSeed = SEED
    params.numThreads = 1
    params.maxIterations = 30
    ids = list(AllChem.EmbedMultipleConfs(mol, numConfs=N_CONFS, params=params))
    if not ids:
        # Open Babel can construct difficult bridged systems where ETKDG fails.
        fallback = ROOT / ".tmp" / "fallback.sdf"
        fallback.parent.mkdir(exist_ok=True)
        subprocess.run(["obabel", f"-:{smiles}", "-O", str(fallback), "--gen3d"],
                       check=True, timeout=40, capture_output=True, text=True)
        recovered = next(iter(Chem.SDMolSupplier(str(fallback), removeHs=False)))
        if recovered is None:
            raise RuntimeError(f"No conformer generated for {smiles}")
        mol = recovered
        ids = [0]
    if AllChem.MMFFHasAllMoleculeParams(mol):
        results = AllChem.MMFFOptimizeMoleculeConfs(mol, numThreads=1, maxIters=300)
        forcefield = "MMFF94"
    else:
        results = AllChem.UFFOptimizeMoleculeConfs(mol, numThreads=1, maxIters=300)
        forcefield = "UFF"
    energies = {cid: result[1] for cid, result in zip(ids, results)}
    return mol, ids, energies, forcefield


def load_existing():
    cached = {}
    if not CONFORMERS.exists():
        return cached
    for mol in Chem.SDMolSupplier(str(CONFORMERS), removeHs=False):
        if mol is None or not mol.HasProp("Compound_ID"):
            continue
        group = cached.setdefault(mol.GetProp("Compound_ID"), [])
        if len(group) < N_CONFS:
            group.append(mol)
    return cached


def from_cache(molecules):
    mol = Chem.Mol(molecules[0])
    mol.RemoveAllConformers()
    energies = {}
    for source in molecules:
        cid = mol.AddConformer(source.GetConformer(), assignId=True)
        energies[cid] = float(source.GetProp("Energy"))
    return mol, list(energies), energies, molecules[0].GetProp("Force_Field")


def one_conformer(mol, conf_id):
    copy = Chem.Mol(mol)
    for conf in list(copy.GetConformers()):
        if conf.GetId() != conf_id:
            copy.RemoveConformer(conf.GetId())
    return copy


def main():
    with INPUT.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 50
    assert rows[0]["Compound_ID"] == "DRUG-001"
    assert rows[0]["Drug_Name"] == "Aspirin"
    assert len({row["Compound_ID"] for row in rows}) == 50

    cached = load_existing()
    structures = {}
    for row in rows:
        compound_id = row["Compound_ID"]
        structures[compound_id] = (from_cache(cached[compound_id]) if compound_id in cached
                                   else make_conformers(row["smiles"]))
    with Chem.SDWriter(str(CONFORMERS)) as writer:
        for row in rows:
            mol, ids, energies, forcefield = structures[row["Compound_ID"]]
            for cid in ids:
                mol.SetProp("_Name", f"{row['Compound_ID']}_{cid}")
                mol.SetProp("Compound_ID", row["Compound_ID"])
                mol.SetProp("Drug_Name", row["Drug_Name"])
                mol.SetProp("Force_Field", forcefield)
                mol.SetProp("Energy", f"{energies[cid]:.8f}")
                writer.write(mol, confId=cid)

    ref_mol, ref_ids, ref_energies, _ = structures["DRUG-001"]
    ref_id = min(ref_ids, key=lambda cid: ref_energies[cid])
    ref = one_conformer(ref_mol, ref_id)
    ranked = []
    best_molecules = {}
    for row in rows[1:]:
        compound_id = row["Compound_ID"]
        mol, ids, _, _ = structures[compound_id]
        best = None
        for cid in ids:
            probe = one_conformer(mol, cid)
            shape, color = rdShapeAlign.AlignMol(ref, probe, opt_param=0.5)
            combined = (shape + color) / 2
            if best is None or combined > best[0]:
                best = (combined, shape, color, cid, probe)
        combined, shape, color, cid, probe = best
        ranked.append({
            "Compound_ID": compound_id,
            "Drug_Name": row["Drug_Name"],
            "shape_score": shape,
            "color_score": color,
            "combined_score": combined,
            "conformer_id": cid,
        })
        best_molecules[compound_id] = probe

    ranked.sort(key=lambda row: (-row["combined_score"], row["Compound_ID"]))
    with OUTPUT.open("w", newline="") as handle, Chem.SDWriter(str(OVERLAYS)) as writer:
        fields = ["rank", "Compound_ID", "Drug_Name", "shape_score", "color_score", "combined_score", "conformer_id"]
        csv_writer = csv.DictWriter(handle, fieldnames=fields)
        csv_writer.writeheader()
        for rank, row in enumerate(ranked, 1):
            csv_writer.writerow({"rank": rank, **row})
            mol = best_molecules[row["Compound_ID"]]
            mol.SetProp("_Name", row["Compound_ID"])
            for key in fields[1:]:
                mol.SetProp(key, str(row[key]))
            writer.write(mol)

    print(f"Generated {sum(len(v[1]) for v in structures.values())} conformers for {len(structures)} compounds")
    print(f"Aspirin reference conformer: {ref_id} (energy {ref_energies[ref_id]:.4f})")
    print(f"Ranked {len(ranked)} compounds; wrote {OUTPUT.name}, {CONFORMERS.name}, {OVERLAYS.name}")


if __name__ == "__main__":
    main()
