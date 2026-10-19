"""Audit the archived ranking, including its separate final REPL adjustment.

Uses NumPy and RDKit locally; never invokes scientific services. The preserved
agent script and its inspected final adjustment execute only in a temporary
directory containing copies of the archived inputs.
"""

import csv
import hashlib
import json
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from collections import Counter
from contextlib import closing
from pathlib import Path

import numpy as np
from rdkit import Chem


def read_csv(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def write_csv(path, rows):
    fields = list(dict.fromkeys(key for row in rows for key in row))
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def payloads(connection, run_id):
    rows = connection.execute(
        "SELECT ligand_id, data FROM result WHERE run_id=?", (run_id,)
    ).fetchall()
    assert len(rows) == len({row[0] for row in rows}) == 105, (
        f"Run {run_id}: expected 105 distinct ligand results, got {len(rows)} rows"
    )
    data = {ligand_id: json.loads(value) for ligand_id, value in rows}
    assert all(value["ok"] is True for value in data.values())
    return data


def assess_poses(workspace, paths, ranked):
    """Recompute geometry from named mmCIF fields, independently of rank_build.py."""
    ca, reference_residues, protein, tps = {}, {}, [], []
    for line in (workspace / "KpThiL_refine_011.pdb").read_text().splitlines():
        if line[:6].strip() not in ("ATOM", "HETATM") or line[76:78].strip() in (
            "H",
            "D",
        ):
            continue
        chain, number, atom, residue = (
            line[21],
            int(line[22:26]),
            line[12:16].strip(),
            line[17:20].strip(),
        )
        xyz = np.array([float(line[i : i + 8]) for i in (30, 38, 46)])
        if line.startswith("ATOM") and chain == "A" and atom == "CA":
            ca[number] = xyz
            reference_residues[number] = residue
        if line.startswith("ATOM") and chain in ("A", "B"):
            protein.append((chain, number, residue, xyz))
        if residue == "TPS" and chain == "A":
            tps.append(xyz)
    assert len(ca) == 315 and len(tps) == 22
    protein_xyz, tps_xyz = np.array([atom[3] for atom in protein]), np.array(tps)
    centroid = tps_xyz.mean(axis=0)
    rows = []
    for row in ranked:
        ligand_id = int(row["ligand_id"])
        headers, model_ca, model_residues, ligand = [], {}, {}, []
        for line in (workspace / paths[ligand_id]).read_text().splitlines():
            if line.startswith("_atom_site."):
                headers.append(line.strip())
            elif headers and line.startswith(("ATOM ", "HETATM ")):
                values = line.split()
                assert len(values) == len(headers)
                atom = dict(zip(headers, values))
                if atom["_atom_site.type_symbol"] in ("H", "D"):
                    continue
                xyz = np.array(
                    [float(atom[f"_atom_site.Cartn_{axis}"]) for axis in "xyz"]
                )
                if atom["_atom_site.group_PDB"] == "HETATM":
                    assert atom["_atom_site.label_comp_id"] == "LIG1"
                    ligand.append(xyz)
                else:
                    assert atom["_atom_site.label_asym_id"] == "A"
                    if atom["_atom_site.label_atom_id"] == "CA":
                        number = int(atom["_atom_site.label_seq_id"])
                        model_ca[number] = xyz
                        model_residues[number] = atom["_atom_site.label_comp_id"]
            elif headers and line.startswith("#") and ligand:
                break
        indices = sorted(set(ca) & set(model_ca))
        assert ligand, f"{row['name']}: predicted CIF contains no ligand heavy atoms"
        assert len(indices) == 315
        assert all(reference_residues[i] == model_residues[i] for i in indices), (
            f"{row['name']}: residue identities differ at matched C-alpha positions"
        )
        model, reference = (
            np.array([model_ca[i] for i in indices]),
            np.array([ca[i] for i in indices]),
        )
        p0, q0 = model.mean(axis=0), reference.mean(axis=0)
        u, _, vt = np.linalg.svd((model - p0).T @ (reference - q0))
        rotation = u @ np.diag([1, 1, np.linalg.det(u @ vt)]) @ vt
        aligned = (np.array(ligand) - p0) @ rotation + q0
        distances = np.linalg.norm(aligned[:, None] - protein_xyz[None, :], axis=2)
        tps_distances = np.linalg.norm(aligned[:, None] - tps_xyz[None, :], axis=2)
        contacts = {chain: set() for chain in ("A", "B")}
        for index in np.where((distances <= 4.2).any(axis=0))[0]:
            chain, number, residue, _ = protein[index]
            contacts[chain].add(f"{residue}{number}")
        center_distance = float(np.linalg.norm(aligned.mean(axis=0) - centroid))
        overlap = float(np.mean(tps_distances.min(axis=1) <= 5))
        within = float(np.mean(np.linalg.norm(aligned - centroid, axis=1) <= 10))
        rmsd = float(
            np.sqrt(
                np.mean(np.sum(((model - p0) @ rotation + q0 - reference) ** 2, axis=1))
            )
        )
        clash = int(np.sum(distances.min(axis=1) < 2))
        fit = center_distance < 9 and overlap >= 0.30 and len(contacts["A"]) >= 2
        # Compare to the archived CSV's display precision, allowing numerical noise
        # from different NumPy/BLAS implementations at rounding boundaries.
        for key, actual, tolerance in (
            ("tps_centroid_distance_A", center_distance, 0.005),
            ("tps_atom_overlap_fraction", overlap, 0.0005),
            ("fraction_within_10A_of_tps_centroid", within, 0.0005),
            ("receptor_ca_rmsd_A", rmsd, 0.005),
        ):
            assert abs(actual - float(row[key])) <= tolerance + 1e-6, (
                f"{row['name']}: {key} differs: recomputed={actual}, archived={row[key]}"
            )
        assert clash == int(row["clash_atoms_experimental_dimer"]), (
            f"{row['name']}: clash atoms differ: recomputed={clash}, "
            f"archived={row['clash_atoms_experimental_dimer']}"
        )
        assert str(fit) == row["pocket_fit"], (
            f"{row['name']}: pocket fit differs: recomputed={fit}, "
            f"archived={row['pocket_fit']}; distance={center_distance}, "
            f"overlap={overlap}, chain-A contacts={len(contacts['A'])}"
        )
        for chain in contacts:
            actual_contacts = ";".join(sorted(contacts[chain]))
            assert actual_contacts == row[f"chain{chain}_contacts"], (
                f"{row['name']}: chain-{chain} contacts differ: "
                f"recomputed={actual_contacts}, archived={row[f'chain{chain}_contacts']}"
            )
        rows.append(
            {
                "ligand_id": ligand_id,
                "name": row["name"],
                "rank": row["rank"],
                "aligned_ca_atoms": len(indices),
                "receptor_ca_rmsd_A": rmsd,
                "tps_centroid_distance_A": center_distance,
                "tps_atom_overlap_fraction": overlap,
                "fraction_within_10A_of_tps_centroid": within,
                "pocket_fit": fit,
                "ligand_atoms_within_2A_of_dimer": clash,
                "chainA_contacts": ";".join(sorted(contacts["A"])),
                "chainB_contacts": ";".join(sorted(contacts["B"])),
            }
        )
    return rows


def audit_ranking_followup(root):
    workspace, log = root / "data/ranking_followup", root / "log/ranking_followup"
    hashes = {
        entry["path"]: entry["sha256"]
        for entry in json.loads((root / "provenance.json").read_text())["source_files"]
    }
    required = {
        "data/ranking_followup/rank_build.py",
        "log/ranking_followup/history.json",
    }
    assert required <= hashes.keys(), "Replay sources missing from provenance"
    # Verify the entire follow-up snapshot even without the parent audit.
    for relative, expected in hashes.items():
        if relative.startswith(("data/ranking_followup/", "log/ranking_followup/")):
            assert (
                hashlib.sha256((root / relative).read_bytes()).hexdigest() == expected
            ), f"Archived replay input changed: {relative}"
    out = root / "analysis/ranking_followup"
    out.mkdir(parents=True, exist_ok=True)
    metadata = json.loads((log / "metadata.json").read_text())
    assert metadata["turn_status"] == "completed" and metadata["error"] is None
    assert metadata["history_error"] is None
    history = json.loads((log / "history.json").read_text())
    assert len(history["turns"]) == 1 and history["has_more"] is False
    with closing(
        sqlite3.connect((workspace / "farmaco.db").as_uri() + "?mode=ro", uri=True)
    ) as connection:
        connection.row_factory = sqlite3.Row
        assert connection.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        assert not connection.execute("PRAGMA foreign_key_check").fetchall()
        runs = dict(connection.execute("SELECT id,tool FROM run"))
        assert runs == {
            1: "csv_import",
            2: "rdkit_descriptors_calculate",
            3: "structural_alerts_screen",
            4: "admet_ai_predict",
            5: "boltz2_predict",
        }
        descriptors, alerts, admet, boltz = [
            payloads(connection, i) for i in range(2, 6)
        ]
        metric_rows = connection.execute(
            "SELECT ligand_id,value_float FROM metric "
            "WHERE run_id=5 AND metric_name='predicted_pic50'"
        ).fetchall()
        metric_pic50 = dict(metric_rows)
        assert len(metric_rows) == len(metric_pic50) == 105
        structure_rows = connection.execute(
            "SELECT ligand_id,path FROM structure WHERE source_run_id=5"
        ).fetchall()
        structure_paths = dict(structure_rows)
        assert len(structure_rows) == len(structure_paths) == 105
        ligands = {
            row["name"]: dict(row) for row in connection.execute("SELECT * FROM ligand")
        }
    inputs = read_csv(workspace / "candidates.csv")
    assert len(inputs) == len(ligands) == 105
    for filename in ("candidates.csv", "KpThiL_refine_011.pdb", "target.fasta"):
        assert (workspace / filename).read_bytes() == (
            log / "input_files" / filename
        ).read_bytes()
    assert (workspace / "KpThiL_refine_011.pdb").read_bytes() == (
        root / "data/initial/KpThiL_refine_011.pdb"
    ).read_bytes()
    sequence = "".join(
        line
        for line in (workspace / "target.fasta").read_text().splitlines()
        if not line.startswith(">")
    )
    assert len(sequence) == 323
    assert Counter(row["origin"] for row in inputs) == {
        "enamine_catalogue": 50,
        "pocketxmol": 10,
        "prexsyn": 45,
    }
    canonical_distinct = len(
        {
            Chem.MolToSmiles(Chem.MolFromSmiles(row["smiles"]), isomericSmiles=True)
            for row in inputs
        }
    )
    assert canonical_distinct == 105
    original_sources = {
        "enamine_catalogue": "analysis/prospective_50.csv",
        "pocketxmol": "analysis/pocketxmol_parents.csv",
        "prexsyn": "analysis/prexsyn_analogs.csv",
    }
    originals = {
        group: read_csv(root / path) for group, path in original_sources.items()
    }
    for group, rows in originals.items():
        assert Counter(row["smiles"] for row in rows) == Counter(
            row["smiles"] for row in inputs if row["origin"] == group
        )
    lineage, prediction_rows, admet_rows, alert_rows, paths = [], [], [], [], {}
    for row in inputs:
        ligand = ligands[row["name"]]
        assert ligand["smiles"] == row["smiles"]
        ligand_id = ligand["id"]
        matches = [
            (i, old)
            for i, old in enumerate(originals[row["origin"]], 1)
            if old["smiles"] == row["smiles"]
        ]
        assert len(matches) == 1
        number, source = matches[0]
        if row["origin"] == "enamine_catalogue":
            assert row["vendor_id"] == source["vendor_id"]
        lineage.append(
            {
                **row,
                "ligand_id": ligand_id,
                "source_file": original_sources[row["origin"]],
                "source_row": number,
                "source_ligand_id": source.get("ligand_id"),
                "source_parent_ligand_id": source.get("source_ligand_id"),
                "source_hit_rank": source.get("rank"),
            }
        )
        result = boltz[ligand_id]
        assert result["predicted_pic50"] == 6 - result["binding_affinity"]
        assert metric_pic50[ligand_id] == result["predicted_pic50"], (
            f"{row['name']}: metric and result pIC50 differ"
        )
        raw = json.loads((workspace / result["output_json_path"]).read_text())
        assert len(raw["payload"]["polymers"]) == len(raw["payload"]["ligands"]) == 1
        assert raw["payload"]["polymers"][0]["sequence"] == sequence
        assert raw["payload"]["ligands"][0]["smiles"] == row["smiles"]
        (affinity,) = raw["response"]["affinities"].values()
        assert affinity["affinity_pred_value"][0] == result["binding_affinity"]
        assert len(result["structure_paths"]) == 1
        paths[ligand_id] = result["structure_paths"][0]
        assert paths[ligand_id] == structure_paths[ligand_id], (
            f"{row['name']}: structure table and result paths differ"
        )
        assert (workspace / paths[ligand_id]).is_file()
        prediction_rows.append(
            {
                "ligand_id": ligand_id,
                "name": row["name"],
                **{k: v for k, v in result.items() if k != "structure_paths"},
                "structure_path": paths[ligand_id],
                "raw_nim_affinity_pic50": affinity["affinity_pic50"][0],
            }
        )
        admet_rows.append(
            {
                "ligand_id": ligand_id,
                "name": row["name"],
                **admet[ligand_id]["prediction"],
            }
        )
        alert_rows.append(
            {
                "ligand_id": ligand_id,
                "name": row["name"],
                "valid": descriptors[ligand_id]["valid"],
                **descriptors[ligand_id]["metrics"],
                "all_filters_passed": alerts[ligand_id]["passed"],
                **alerts[ligand_id]["counts"],
            }
        )

    adjustments = [
        json.loads(event["tool_args"])["code"]
        for turn in history["turns"]
        for event in turn["events"]
        if event.get("event_type") == "tool_call"
        and event.get("tool_name") == "repl_tool"
        and "fields += ['ranking_tier','known_TPS_reference']"
        in json.loads(event["tool_args"]).get("code", "")
    ]
    assert len(adjustments) == 1
    (out / "final_rerank.py").write_text(adjustments[0])
    # Reviewed, preserved analysis only. Never run a script against the source workspace.
    with tempfile.TemporaryDirectory(prefix="kpthil-ranking-") as folder:
        temp = Path(folder)
        shutil.copytree(
            workspace,
            temp,
            dirs_exist_ok=True,
            ignore=shutil.ignore_patterns("KpThiL_ranked_candidates.csv"),
        )
        (temp / "final_rerank.py").write_text(adjustments[0])
        for command in (
            [sys.executable, "-I", str(temp / "rank_build.py")],
            [sys.executable, "-I", str(temp / "final_rerank.py")],
        ):
            try:
                subprocess.run(
                    command,
                    cwd=temp,
                    check=True,
                    capture_output=True,
                    text=True,
                    timeout=180,
                )
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as error:
                stderr = error.stderr or ""
                if isinstance(stderr, bytes):
                    stderr = stderr.decode(errors="replace")
                raise RuntimeError(
                    f"Ranking replay failed ({error}): {command}\n{stderr}"
                ) from error
        replay = (temp / "KpThiL_ranked_candidates.csv").read_bytes()
        replay_identical = (
            replay == (workspace / "KpThiL_ranked_candidates.csv").read_bytes()
        )
        assert replay_identical, "Final ranking replay differs"
    ranked = read_csv(workspace / "KpThiL_ranked_candidates.csv")
    assert sorted(int(row["rank"]) for row in ranked) == list(range(1, 106))
    poses = assess_poses(workspace, paths, ranked)
    for filename, rows in [
        ("candidate_lineage.csv", lineage),
        ("boltz2_predictions.csv", prediction_rows),
        ("admet_predictions.csv", admet_rows),
        ("structural_alerts.csv", alert_rows),
        ("pose_assessment.csv", poses),
    ]:
        write_csv(out / filename, rows)
    cost_report = json.loads((log / "costs.json").read_text())["unified"]
    summary = {
        "cost_report_model_names": cost_report["models"],
        "candidates": len(inputs),
        "source_counts": dict(Counter(row["origin"] for row in inputs)),
        "canonical_distinct": canonical_distinct,
        "boltz2_successful": len(boltz),
        "admet_successful": len(admet),
        "descriptor_valid": sum(value["valid"] for value in descriptors.values()),
        "pains_flagged": sum(
            any(v["counts"][name] > 0 for name in ("PAINS_A", "PAINS_B", "PAINS_C"))
            for v in alerts.values()
        ),
        "broader_alert_flagged": sum(not value["passed"] for value in alerts.values()),
        "pocket_fit": sum(row["pocket_fit"] for row in poses),
        "pocket_fit_zero_dimer_clash_atoms": sum(
            row["pocket_fit"] and row["ligand_atoms_within_2A_of_dimer"] == 0
            for row in poses
        ),
        "ranking_tiers": dict(Counter(row["ranking_tier"] for row in ranked)),
        "median_receptor_ca_rmsd_A": float(
            np.median([row["receptor_ca_rmsd_A"] for row in poses])
        ),
        "predicted_pic50_range": [
            min(value["predicted_pic50"] for value in boltz.values()),
            max(value["predicted_pic50"] for value in boltz.values()),
        ],
        "final_ranking_byte_identical_replay": replay_identical,
        "latency_seconds": metadata["latency_seconds"],
        "llm_cost_report": cost_report,
        "abfe_runs": sum("abfe" in tool.lower() for tool in runs.values()),
    }
    assert summary["pocket_fit"] == 9 and summary["pains_flagged"] == 1
    assert summary["ranking_tiers"] == {
        "A_pocket_low_clash": 6,
        "B_pocket_dimer_clash": 3,
        "C_off_TPS_pocket": 96,
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary
