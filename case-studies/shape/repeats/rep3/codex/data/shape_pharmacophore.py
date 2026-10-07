"""Reproducible Aspirin 3D shape/pharmacophore comparison for the supplied CSV."""

import csv
import json
from collections import Counter
from pathlib import Path

import numpy as np
from rdkit import Chem, RDConfig
from rdkit.Chem import AllChem, ChemicalFeatures, rdMolAlign, rdMolDescriptors, rdShapeHelpers


ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "ligand_library_sample.csv"
SDF = ROOT / "ligand_library_conformers.sdf"
RESULTS = ROOT / "aspirin_3d_similarity_ranked.csv"
METHOD = ROOT / "aspirin_3d_similarity_method.json"
N_CONFS = 8
SEED = 20261007
SIGMA = 1.0  # Angstroms, isotropic feature Gaussian width
FAMILIES = {"Donor", "Acceptor", "Aromatic", "LumpedHydrophobe", "PosIonizable", "NegIonizable"}


def features(mol, factory):
    result = []
    for feature in factory.GetFeaturesForMol(mol):
        if feature.GetFamily() in FAMILIES:
            result.append((feature.GetFamily(), np.array(feature.GetPos(), dtype=float)))
    return result


def overlap(a, b):
    total = 0.0
    for family_a, point_a in a:
        for family_b, point_b in b:
            if family_a == family_b:
                d = point_a - point_b
                total += np.exp(-np.dot(d, d) / (4.0 * SIGMA * SIGMA))
    return total


def color_tanimoto(a, b, aa, bb):
    ab = overlap(a, b)
    denom = aa + bb - ab
    return float(ab / denom) if denom > 0 else 0.0


def single_conf(mol, conf_id):
    copy = Chem.Mol(mol)
    copy.RemoveAllConformers()
    copy.AddConformer(mol.GetConformer(conf_id), assignId=True)
    return copy


def main():
    with INPUT.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 50 or rows[0]["Compound_ID"] != "DRUG-001":
        raise ValueError("Expected 50 entries with DRUG-001 first")
    if len({row["Compound_ID"] for row in rows}) != 50:
        raise ValueError("Compound IDs are not unique")

    factory = ChemicalFeatures.BuildFeatureFactory(str(Path(RDConfig.RDDataDir) / "BaseFeatures.fdef"))
    molecules = []
    energies = {}
    optimization_status = {}
    embedding_method = {}
    writer = Chem.SDWriter(str(SDF))
    for row in rows:
        mol = Chem.MolFromSmiles(row["smiles"])
        if mol is None:
            raise ValueError(f"Invalid SMILES: {row['Compound_ID']}")
        mol = Chem.AddHs(mol)
        params = AllChem.ETKDGv3()
        params.randomSeed = SEED
        params.numThreads = 1
        ids = list(AllChem.EmbedMultipleConfs(mol, numConfs=N_CONFS, params=params))
        method = "ETKDGv3"
        if len(ids) != N_CONFS:
            params.useBasicKnowledge = False
            params.useExpTorsionAnglePrefs = False
            params.ignoreSmoothingFailures = True
            params.randNegEig = True
            params.useRandomCoords = True
            ids = list(AllChem.EmbedMultipleConfs(mol, numConfs=N_CONFS, params=params))
            method = "ETKDGv3 with relaxed distance geometry"
        if len(ids) != N_CONFS:
            raise RuntimeError(f"Only {len(ids)} conformers for {row['Compound_ID']}")
        embedding_method[row["Compound_ID"]] = method
        if AllChem.MMFFHasAllMoleculeParams(mol):
            optimized = AllChem.MMFFOptimizeMoleculeConfs(mol, numThreads=1, maxIters=1000)
            forcefield = "MMFF94"
        else:
            optimized = AllChem.UFFOptimizeMoleculeConfs(mol, numThreads=1, maxIters=1000)
            forcefield = "UFF"
        optimization_status[row["Compound_ID"]] = [int(status) for status, _ in optimized]
        energies[row["Compound_ID"]] = [round(float(e), 4) for _, e in optimized]
        for cid, (_, energy) in zip(ids, optimized):
            out = single_conf(mol, cid)
            out.SetProp("_Name", row["Compound_ID"])
            out.SetProp("Drug_Name", row["Drug_Name"])
            out.SetProp("SMILES", row["smiles"])
            out.SetProp("Conformer_ID", str(cid))
            out.SetProp("Energy_kcal_mol", f"{energy:.4f}")
            out.SetProp("Force_Field", forcefield)
            out.SetProp("Optimization_Converged", str(optimized[cid][0] == 0))
            writer.write(out)
        molecules.append(mol)
        print(f"Generated {row['Compound_ID']}: {len(ids)} conformers ({method})", flush=True)
    writer.close()

    ref = molecules[0]
    refs = [single_conf(ref, cid) for cid in range(N_CONFS)]
    ref_features = [features(mol, factory) for mol in refs]
    ref_self = [overlap(f, f) for f in ref_features]
    ref_crippen = rdMolDescriptors._CalcCrippenContribs(ref)
    ranked = []
    for row, probe in zip(rows[1:], molecules[1:]):
        probe_crippen = rdMolDescriptors._CalcCrippenContribs(probe)
        best = (-1.0, 0.0, 0.0, -1, -1)
        for probe_cid in range(N_CONFS):
            for ref_cid, reference in enumerate(refs):
                aligned = single_conf(probe, probe_cid)
                o3a = rdMolAlign.GetCrippenO3A(aligned, reference, probe_crippen, ref_crippen)
                o3a.Align()
                shape = 1.0 - rdShapeHelpers.ShapeTanimotoDist(reference, aligned, ignoreHs=True)
                probe_features = features(aligned, factory)
                color = color_tanimoto(
                    ref_features[ref_cid], probe_features,
                    ref_self[ref_cid], overlap(probe_features, probe_features),
                )
                combined = (shape + color) / 2.0
                if combined > best[0]:
                    best = (combined, shape, color, probe_cid, ref_cid)
        ranked.append({
            "Compound_ID": row["Compound_ID"],
            "Drug_Name": row["Drug_Name"],
            "shape_score": best[1],
            "color_score": best[2],
            "combined_score": best[0],
            "probe_conformer": best[3],
            "aspirin_conformer": best[4],
        })
        print(f"Scored {row['Compound_ID']}: {best[0]:.4f}", flush=True)

    ranked.sort(key=lambda r: (-r["combined_score"], r["Compound_ID"]))
    with RESULTS.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["rank", "Compound_ID", "Drug_Name", "shape_score", "color_score", "combined_score", "probe_conformer", "aspirin_conformer"])
        for rank, row in enumerate(ranked, 1):
            writer.writerow([rank, row["Compound_ID"], row["Drug_Name"],
                             f"{row['shape_score']:.6f}", f"{row['color_score']:.6f}",
                             f"{row['combined_score']:.6f}", row["probe_conformer"], row["aspirin_conformer"]])
    METHOD.write_text(json.dumps({
        "input": INPUT.name,
        "reference": "DRUG-001",
        "conformers_per_compound": N_CONFS,
        "embedding": "RDKit ETKDGv3; relaxed distance geometry fallback where needed",
        "embedding_method": embedding_method,
        "random_seed": SEED,
        "geometry_optimization": "MMFF94 where available, otherwise UFF; max 1000 iterations",
        "alignment": "RDKit Crippen O3A; all 8 x 8 conformer pairs; retain pair with maximum combined score",
        "shape_score": "1 - RDKit ShapeTanimotoDist, heavy atoms, default grid parameters",
        "color_score": "Tanimoto of Gaussian overlap of matching RDKit BaseFeatures families (Donor, Acceptor, Aromatic, LumpedHydrophobe, PosIonizable, NegIonizable); sigma=1.0 A",
        "combined_score": "mean of shape_score and color_score",
        "sdf": SDF.name,
        "ranked_csv": RESULTS.name,
        "energy_kcal_mol": energies,
        "optimization_status": optimization_status,
    }, indent=2) + "\n")
    print(f"Wrote {len(molecules) * N_CONFS} conformers and {len(ranked)} rankings")


if __name__ == "__main__":
    main()
