"""Reproducible 3D shape and pharmacophore overlay for the sample library."""

import csv
import json
import subprocess
from pathlib import Path

from rdkit import Chem, rdBase
from rdkit.Chem import AllChem, rdShapeAlign


ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "ligand_library_sample.csv"
SDF = ROOT / "ligand_conformers.sdf"
OUTPUT = ROOT / "aspirin_shape_color_ranked.csv"
METADATA = ROOT / "shape_comparison_method.json"
SEED = 20261007
N_CONFS = 10
N_REF = 3


def read_library():
    with INPUT.open(newline="") as handle:
        reader = csv.DictReader(handle)
        if not {"Compound_ID", "Drug_Name", "smiles"}.issubset(reader.fieldnames or []):
            raise ValueError("CSV needs Compound_ID, Drug_Name, and smiles columns")
        rows = list(reader)
    expected = {f"DRUG-{i:03d}" for i in range(1, 51)}
    ids = [row["Compound_ID"] for row in rows]
    if len(rows) != 50 or set(ids) != expected or len(set(ids)) != 50:
        raise ValueError("Expected exactly one row for each DRUG-001 through DRUG-050")
    if next(row for row in rows if row["Compound_ID"] == "DRUG-001")["Drug_Name"] != "Aspirin":
        raise ValueError("DRUG-001 is not labeled Aspirin")
    return rows


def make_conformers(row):
    molecule = Chem.MolFromSmiles(row["smiles"])
    if molecule is None:
        raise ValueError(f"Invalid SMILES: {row['Compound_ID']}")
    molecule = Chem.AddHs(molecule)
    settings = AllChem.ETKDGv3()
    settings.randomSeed = SEED
    settings.numThreads = 1
    ids = list(AllChem.EmbedMultipleConfs(molecule, numConfs=N_CONFS, params=settings))
    if not ids:
        fallback = subprocess.run(
            ["obabel", "-ismi", "-osdf", "--gen3d"],
            input=row["smiles"] + "\n", text=True, capture_output=True, check=True,
        )
        molecule = Chem.MolFromMolBlock(fallback.stdout, removeHs=False)
        if molecule is None or Chem.MolToSmiles(Chem.RemoveHs(molecule)) != Chem.MolToSmiles(Chem.MolFromSmiles(row["smiles"])):
            raise ValueError(f"Could not embed matching structure: {row['Compound_ID']}")
        ids = [conf.GetId() for conf in molecule.GetConformers()]
    if AllChem.MMFFHasAllMoleculeParams(molecule):
        energies = AllChem.MMFFOptimizeMoleculeConfs(molecule, numThreads=1, maxIters=2000)
        force_field = "MMFF94"
    else:
        energies = AllChem.UFFOptimizeMoleculeConfs(molecule, numThreads=1, maxIters=2000)
        force_field = "UFF"
    if len(energies) != len(ids):
        raise ValueError(f"Energy count mismatch: {row['Compound_ID']}")
    for conf_id, (status, energy) in zip(ids, energies):
        if status != 0:
            raise ValueError(f"Conformer optimization failed: {row['Compound_ID']} / {conf_id}")
        conf = molecule.GetConformer(conf_id)
        conf.SetProp("Compound_ID", row["Compound_ID"])
        conf.SetProp("Drug_Name", row["Drug_Name"])
        conf.SetDoubleProp("Energy_kcal_mol", float(energy))
        conf.SetProp("Force_field", force_field)
    return molecule, ids, [float(value[1]) for value in energies]


def main():
    rows = read_library()
    library = {}
    conformer_counts = {}
    with Chem.SDWriter(str(SDF)) as writer:
        for row in rows:
            molecule, ids, energies = make_conformers(row)
            conformer_counts[row["Compound_ID"]] = len(ids)
            heavy = Chem.RemoveHs(molecule)
            library[row["Compound_ID"]] = (heavy, ids, energies)
            for conf_id, energy in zip(ids, energies):
                molecule.SetProp("_Name", row["Compound_ID"])
                molecule.SetProp("Compound_ID", row["Compound_ID"])
                molecule.SetProp("Drug_Name", row["Drug_Name"])
                molecule.SetProp("SMILES", row["smiles"])
                molecule.SetIntProp("Conformer_ID", int(conf_id))
                molecule.SetDoubleProp("Energy_kcal_mol", energy)
                writer.write(molecule, confId=conf_id)

    reference, ref_ids, ref_energies = library["DRUG-001"]
    selected_refs = [ref_ids[i] for i in sorted(range(len(ref_ids)), key=lambda i: ref_energies[i])[:N_REF]]
    results = []
    for row in rows:
        if row["Compound_ID"] == "DRUG-001":
            continue
        probe, probe_ids, _ = library[row["Compound_ID"]]
        best = None
        for ref_id in selected_refs:
            for probe_id in probe_ids:
                aligned = Chem.Mol(probe)
                shape, color = rdShapeAlign.AlignMol(
                    reference, aligned, int(ref_id), int(probe_id), True, 0.5
                )
                combined = shape + color
                if best is None or combined > best[0]:
                    best = (combined, shape, color, ref_id, probe_id)
        results.append({
            "Compound_ID": row["Compound_ID"],
            "Drug_Name": row["Drug_Name"],
            "shape score": best[1],
            "color score": best[2],
            "combined score": best[0],
            "reference conformer": best[3],
            "probe conformer": best[4],
        })
    results.sort(key=lambda result: (-result["combined score"], result["Compound_ID"]))
    with OUTPUT.open("w", newline="") as handle:
        fields = ["rank", "Compound_ID", "Drug_Name", "shape score", "color score", "combined score"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for rank, result in enumerate(results, 1):
            writer.writerow({
                "rank": rank,
                "Compound_ID": result["Compound_ID"],
                "Drug_Name": result["Drug_Name"],
                "shape score": f"{result['shape score']:.4f}",
                "color score": f"{result['color score']:.4f}",
                "combined score": f"{result['combined score']:.4f}",
            })
    METADATA.write_text(json.dumps({
        "rdkit_version": rdBase.rdkitVersion,
        "embedding": "ETKDGv3, 10 attempted conformers per molecule, fixed seed; Open Babel --gen3d fallback when ETKDG fails",
        "conformer_counts": conformer_counts,
        "seed": SEED,
        "optimization": "MMFF94, with UFF fallback",
        "reference": "DRUG-001 Aspirin",
        "reference_conformers": selected_refs,
        "alignment": "RDKit rdShapeAlign.AlignMol, hydrogens removed, color enabled, opt_param=0.5",
        "selection": "maximum shape + color over 3 lowest-energy reference and all available probe conformers",
        "combined_score": "shape score + color score",
        "scores": "RDKit shape and pharmacophore color overlap scores; higher is better",
        "overlays": [{"Compound_ID": item["Compound_ID"], "reference_conformer": item["reference conformer"], "probe_conformer": item["probe conformer"]} for item in results],
    }, indent=2) + "\n")
    print(f"Wrote {len(results)} rankings and {sum(len(item[1]) for item in library.values())} conformers")


if __name__ == "__main__":
    main()
