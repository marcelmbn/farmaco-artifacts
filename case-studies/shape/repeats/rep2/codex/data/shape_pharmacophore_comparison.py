"""Reproducible RDKit shape and pharmacophore overlay against Aspirin."""

import csv
import json
from pathlib import Path

from rdkit import Chem, rdBase
from rdkit.Chem import AllChem, rdShapeAlign


ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "ligand_library_sample.csv"
N_CONFORMERS = 20
SEED = 20261007


def build_conformers(row, index):
    mol = Chem.MolFromSmiles(row["smiles"])
    if mol is None:
        raise ValueError(f"Invalid SMILES: {row['Compound_ID']}")
    mol = Chem.AddHs(mol)
    params = AllChem.ETKDGv3()
    params.randomSeed = SEED + index
    params.numThreads = 2
    params.maxIterations = 100
    ids = list(AllChem.EmbedMultipleConfs(mol, numConfs=N_CONFORMERS, params=params))
    embed_method = "ETKDGv3"
    if not ids:
        params.useBasicKnowledge = False
        ids = list(AllChem.EmbedMultipleConfs(mol, numConfs=N_CONFORMERS, params=params))
        embed_method = "ETKDGv3 without basic knowledge restraints"
    if not ids:
        raise RuntimeError(f"No conformer generated: {row['Compound_ID']}")
    if AllChem.MMFFHasAllMoleculeParams(mol):
        results = AllChem.MMFFOptimizeMoleculeConfs(mol, numThreads=2, maxIters=300)
        method = "MMFF94"
    else:
        results = AllChem.UFFOptimizeMoleculeConfs(mol, numThreads=2, maxIters=300)
        method = "UFF"
    if len(results) != len(ids):
        raise RuntimeError(f"Energy result count mismatch: {row['Compound_ID']}")
    return mol, ids, results, method, embed_method


def single_conformer(mol, conf_id):
    result = Chem.Mol(mol)
    for conf in list(result.GetConformers()):
        if conf.GetId() != conf_id:
            result.RemoveConformer(conf.GetId())
    return result


def main():
    with INPUT.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    required = {"Compound_ID", "Drug_Name", "smiles"}
    if len(rows) != 50 or not required.issubset(rows[0]) or rows[0]["Compound_ID"] != "DRUG-001":
        raise ValueError("Expected 50 compounds with DRUG-001 first and required columns")
    if any(not all(row.get(key, "").strip() for key in required) for row in rows):
        raise ValueError("Missing required compound input")

    generated = ROOT / "all_generated_conformers.sdf"
    overlays = ROOT / "best_aspirin_overlays.sdf"
    all_writer = Chem.SDWriter(str(generated))
    overlay_writer = Chem.SDWriter(str(overlays))
    ranking = []
    conformer_counts = {}
    embedding_methods = {}

    reference = None
    reference_energy = None
    for index, row in enumerate(rows):
        mol, ids, results, method, embed_method = build_conformers(row, index)
        conformer_counts[row["Compound_ID"]] = len(ids)
        embedding_methods[row["Compound_ID"]] = embed_method
        for conf_id, (status, energy) in zip(ids, results):
            mol.SetProp("Compound_ID", row["Compound_ID"])
            mol.SetProp("Drug_Name", row["Drug_Name"])
            mol.SetProp("Conformer_ID", str(conf_id))
            mol.SetProp("Force_Field", method)
            mol.SetProp("Energy_kcal_mol", f"{energy:.6f}")
            mol.SetProp("Optimization_Converged", str(status == 0))
            all_writer.write(mol, confId=conf_id)

        if index == 0:
            lowest_index = min(range(len(ids)), key=lambda j: results[j][1])
            reference = single_conformer(mol, ids[lowest_index])
            reference_energy = results[lowest_index][1]
            reference.SetProp("Conformer_ID", str(ids[lowest_index]))
            overlay_writer.write(reference)
            continue

        best = None
        for conf_id, (status, energy) in zip(ids, results):
            probe = single_conformer(mol, conf_id)
            shape, color = rdShapeAlign.AlignMol(reference, probe, opt_param=0.5)
            combined = (shape + color) / 2
            candidate = (combined, shape, color, probe, conf_id, energy)
            if best is None or candidate[0] > best[0]:
                best = candidate
        combined, shape, color, probe, conf_id, energy = best
        probe.SetProp("Compound_ID", row["Compound_ID"])
        probe.SetProp("Drug_Name", row["Drug_Name"])
        probe.SetProp("Shape_Score", f"{shape:.8f}")
        probe.SetProp("Color_Score", f"{color:.8f}")
        probe.SetProp("Combined_Score", f"{combined:.8f}")
        probe.SetProp("Conformer_ID", str(conf_id))
        probe.SetProp("Energy_kcal_mol", f"{energy:.6f}")
        overlay_writer.write(probe)
        ranking.append({
            "Compound_ID": row["Compound_ID"],
            "Drug_Name": row["Drug_Name"],
            "shape_score": shape,
            "color_score": color,
            "combined_score": combined,
        })
        print(f"{row['Compound_ID']}: {len(ids)} conformers, best combined {combined:.4f}", flush=True)

    all_writer.close()
    overlay_writer.close()
    ranking.sort(key=lambda item: (-item["combined_score"], item["Compound_ID"]))
    output = ROOT / "aspirin_shape_pharmacophore_ranking.csv"
    with output.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["rank", "Compound_ID", "Drug_Name", "shape_score", "color_score", "combined_score"])
        for rank, row in enumerate(ranking, 1):
            writer.writerow([rank, row["Compound_ID"], row["Drug_Name"],
                             f"{row['shape_score']:.6f}", f"{row['color_score']:.6f}",
                             f"{row['combined_score']:.6f}"])
    metadata = {
        "input": INPUT.name,
        "reference": "DRUG-001 (Aspirin)",
        "reference_conformer_energy_kcal_mol": reference_energy,
        "rdkit_version": rdBase.rdkitVersion,
        "conformer_method": "ETKDGv3; MMFF94 optimization, UFF fallback",
        "conformers_requested_per_compound": N_CONFORMERS,
        "conformer_counts": conformer_counts,
        "embedding_methods": embedding_methods,
        "random_seed_base": SEED,
        "overlay_method": "rdShapeAlign.AlignMol, useColors=True, opt_param=0.5",
        "score_definition": "Shape and color scores from RDKit shape alignment; combined = arithmetic mean; select maximum combined over candidate conformers",
        "files": {"ranking": output.name, "generated_conformers": generated.name,
                  "best_overlays": overlays.name},
    }
    (ROOT / "comparison_method.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(f"Saved {len(ranking)} rankings to {output.name}")


if __name__ == "__main__":
    main()
