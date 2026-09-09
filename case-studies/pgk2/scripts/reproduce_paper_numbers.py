#!/usr/bin/env python3
"""Reconstruct the normalized PGK2 case-study tables and headline counts."""

from __future__ import annotations

import csv
import json
import sqlite3
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ANALYSIS = ROOT / "analysis"

TRIAGE = {
    1: "rescue",
    3: "drop",
    4: "drop",
    6: "advance",
    7: "drop",
    8: "rescue",
    13: "drop",
    14: "rescue",
    15: "rescue",
    19: "advance",
    20: "advance",
    23: "drop",
    24: "rescue",
}


def load_json(name: str):
    with (DATA / name).open() as handle:
        return json.load(handle)


def interaction_types(payload: dict, ligand_id: int) -> list[str]:
    record = payload.get(str(ligand_id), {})
    return sorted(
        {
            item["type"]
            for item in record.get("interactions", [])
            if item.get("resnr") == 242 and item.get("restype") == "TYR"
        }
    )


def main() -> None:
    ANALYSIS.mkdir(exist_ok=True)
    stage1 = load_json("full_interaction_detail.json")
    stage2 = load_json("stage2_full_data.json")
    diffdock = load_json("diffdock_scores.json")
    admet = load_json("admet_compact.json")
    sa_scores = load_json("sa_scores.json")
    pose_rmsd = load_json("ligand_pose_rmsd.json")

    connection = sqlite3.connect(DATA / "farmaco.db")
    connection.row_factory = sqlite3.Row
    ligand_rows = connection.execute(
        """
        SELECT l.id, l.name, l.smiles,
          MAX(CASE WHEN m.metric_name='MolWt' THEN m.value_float END) AS mw,
          MAX(CASE WHEN m.metric_name='MolLogP' THEN m.value_float END) AS clogp,
          MAX(CASE WHEN m.metric_name='TPSA' THEN m.value_float END) AS tpsa,
          MAX(CASE WHEN m.metric_name='NumHDonors' THEN m.value_float END) AS hbd,
          MAX(CASE WHEN m.metric_name='NumHAcceptors' THEN m.value_float END) AS hba,
          MAX(CASE WHEN m.metric_name='NumRotatableBonds' THEN m.value_float END) AS rotb,
          MAX(CASE WHEN m.metric_name='FormalCharge' THEN m.value_float END) AS charge,
          MAX(CASE WHEN m.metric_name='QED' THEN m.value_float END) AS qed,
          MAX(CASE WHEN m.metric_name='structural_alert_pass' THEN m.value_bool END) AS alert_pass
        FROM ligand AS l
        LEFT JOIN metric AS m ON m.ligand_id=l.id
        GROUP BY l.id, l.name, l.smiles
        ORDER BY l.id
        """
    ).fetchall()
    recorded_filter = {
        row[0]
        for row in connection.execute(
            "SELECT ligand_id FROM ligandsubsetmember WHERE subset_id=3"
        )
    }
    stage2_set = {
        row[0]
        for row in connection.execute(
            "SELECT ligand_id FROM ligandsubsetmember WHERE subset_id=7"
        )
    }
    connection.close()

    rows = []
    strict_filter = set()
    for ligand in ligand_rows:
        ligand_id = ligand["id"]
        literal = bool(
            ligand["alert_pass"]
            and 250 <= ligand["mw"] <= 450
            and 1 <= ligand["clogp"] <= 5.5
            and 40 <= ligand["tpsa"] <= 120
            and ligand["hbd"] < 3
            and ligand["hba"] < 8
            and ligand["rotb"] < 8
            and abs(ligand["charge"]) < 1
        )
        if literal:
            strict_filter.add(ligand_id)

        stage1_types = interaction_types(stage1, ligand_id)
        stage1_gate_as_prompted = bool(
            ligand_id != 7
            and set(stage1_types).intersection({"hbond", "hydrophobic"})
        )
        pgk2 = stage2.get("boltz_pgk2", {}).get(str(ligand_id), {})
        pgk1 = stage2.get("boltz_pgk1", {}).get(str(ligand_id), {})
        retained = stage2.get("tyr_retention", {}).get(str(ligand_id), [])
        delta = (
            pgk2.get("pic50") - pgk1.get("pic50")
            if pgk2 and pgk1
            else None
        )
        admet_row = admet.get(str(ligand_id), {})
        rows.append(
            {
                "ligand_id": ligand_id,
                "name": ligand["name"],
                "smiles": ligand["smiles"],
                "persisted_from_generation": True,
                "in_recorded_filter_subset": ligand_id in recorded_filter,
                "passes_prompt_literal_filters": literal,
                "mw": ligand["mw"],
                "clogp": ligand["clogp"],
                "tpsa": ligand["tpsa"],
                "hbd": ligand["hbd"],
                "hba": ligand["hba"],
                "rotatable_bonds": ligand["rotb"],
                "formal_charge": ligand["charge"],
                "qed": ligand["qed"],
                "sa_score": sa_scores.get(str(ligand_id)),
                "structural_alert_pass": bool(ligand["alert_pass"]),
                "diffdock_confidence": diffdock.get(str(ligand_id), {}).get(
                    "rank1_confidence"
                ),
                "stage1_tyr242_types": "+".join(stage1_types),
                "stage1_gate_after_manual_review": stage1_gate_as_prompted,
                "included_in_stage2": ligand_id in stage2_set,
                "pgk2_confidence": pgk2.get("confidence"),
                "pgk2_plddt": pgk2.get("plddt"),
                "pgk2_predicted_pic50": pgk2.get("pic50"),
                "pgk1_confidence": pgk1.get("confidence"),
                "pgk1_plddt": pgk1.get("plddt"),
                "pgk1_predicted_pic50": pgk1.get("pic50"),
                "delta_predicted_pic50_pgk2_minus_pgk1": delta,
                "stage2_pgk2_tyr242_types": "+".join(retained),
                "stage2_pgk2_tyr242_retained": bool(retained),
                "ligand_pose_rmsd_angstrom": pose_rmsd.get(str(ligand_id)),
                "triage_label_from_supplied_report": TRIAGE.get(ligand_id),
                "admet_solubility_aqsol_db": admet_row.get("Solubility_AqSolDB"),
                "admet_hia_hou": admet_row.get("HIA_Hou"),
                "admet_pgp_broccatelli": admet_row.get("Pgp_Broccatelli"),
                "admet_herg": admet_row.get("hERG"),
                "admet_ames": admet_row.get("AMES"),
                "admet_dili": admet_row.get("DILI"),
                "admet_clintox": admet_row.get("ClinTox"),
            }
        )

    with (ANALYSIS / "pgk2_candidates.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    stage2_literal = stage2_set & strict_filter
    retained = {
        ligand_id
        for ligand_id in stage2_set
        if stage2["tyr_retention"].get(str(ligand_id))
    }
    counts = [
        ("generation_requested", 25, "Prompt requested exactly 25 samples"),
        ("generation_persisted", len(ligand_rows), "One of 25 was not persisted"),
        ("recorded_filter_subset", len(recorded_filter), "Inclusive boundary implementation"),
        ("prompt_literal_filter", len(strict_filter), "Strict HBD/HBA/RotB/charge cutoffs"),
        ("reported_stage1_gate", len(stage2_set), "Set manually supplied to Stage 2"),
        ("stage2_set_meeting_literal_filter", len(stage2_literal), "Intersection of preceding two sets"),
        ("stage2_tyr242_retained", len(retained), "Any reported Stage-2 TYR242 interaction"),
    ]
    with (ANALYSIS / "stage_counts.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["stage", "count", "qualification"])
        writer.writerows(counts)

    print("PGK2 case-study reconstruction")
    for stage, count, qualification in counts:
        print(f"{stage}: {count} ({qualification})")
    print("recorded filter ligand IDs:", sorted(recorded_filter))
    print("prompt-literal filter ligand IDs:", sorted(strict_filter))
    print("reported Stage-2 ligand IDs:", sorted(stage2_set))
    print("Stage-2 IDs meeting literal filter:", sorted(stage2_literal))
    print("Stage-2 TYR242 retained IDs:", sorted(retained))
    print("manual structural override: ligand 7 Stage-1 H-bond invalid")
    print("Stage-1 ligand 20 TYR242 types:", interaction_types(stage1, 20))


if __name__ == "__main__":
    main()
