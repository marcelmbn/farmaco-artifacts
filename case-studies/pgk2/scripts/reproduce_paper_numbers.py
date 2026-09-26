#!/usr/bin/env python3
"""Reconstruct the PGK2 manuscript counts and Table 2 from Farmaco Atlas."""

from __future__ import annotations

import argparse
import csv
import json
import sqlite3
from dataclasses import dataclass
from pathlib import Path


THRESHOLD = 0.477
EXPECTED_SELECTED_IDS = {26, 78, 160, 351, 369}


@dataclass(frozen=True)
class Stage2Record:
    """Paired Boltz-2 NIM outputs for one Stage 1-passing ligand."""

    ligand_id: int
    pgk2_pic50: float
    pgk1_pic50: float

    @property
    def delta_pic50(self) -> float:
        """Return the PGK2-minus-PGK1 model-output difference."""

        return self.pgk2_pic50 - self.pgk1_pic50

    @property
    def selected(self) -> bool:
        """Return whether the prespecified NIM score criterion is met."""

        return self.delta_pic50 >= THRESHOLD


def tyr242_interaction(data: dict) -> str | None:
    """Return the manuscript interaction label for a PGK2 PLIP result."""

    interaction_types = {
        str(item.get("interaction_type", "")).lower()
        for item in data.get("interactions", [])
        if str(item.get("RESTYPE", "")).upper() == "TYR"
        and int(item.get("RESNR", -1)) == 242
    }
    if "hbond" in interaction_types:
        return "Hydrogen bond"
    if "hydrophobic" in interaction_types:
        return "Hydrophobic"
    return None


def load_stage1_evidence(
    connection: sqlite3.Connection,
) -> tuple[set[int], dict[int, str]]:
    """Load the 76 evaluated ligands and the 58 TYR242 gate passers."""

    rows = connection.execute(
        """
        SELECT result.ligand_id, result.data
        FROM result
        JOIN run ON run.id = result.run_id
        WHERE run.tool = 'plip_analyze_complex'
          AND result.ligand_id IS NOT NULL
        ORDER BY result.ligand_id
        """
    ).fetchall()

    evaluated: set[int] = set()
    interactions: dict[int, str] = {}
    for row in rows:
        ligand_id = int(row["ligand_id"])
        data = json.loads(row["data"])
        if not data.get("ok", False):
            continue
        evaluated.add(ligand_id)
        interaction = tyr242_interaction(data)
        if interaction is not None:
            interactions[ligand_id] = interaction
    return evaluated, interactions


def load_stage2_scores(
    connection: sqlite3.Connection, stage1_ids: set[int]
) -> list[Stage2Record]:
    """Load paired PGK2 and PGK1 Boltz-2 NIM outputs for Stage 1 passers."""

    rows = connection.execute(
        """
        SELECT result.ligand_id, result.data, target.name AS target_name
        FROM result
        JOIN run ON run.id = result.run_id
        JOIN target ON target.id = result.target_id
        WHERE run.tool = 'boltz2_predict'
          AND result.ligand_id IS NOT NULL
        ORDER BY result.ligand_id
        """
    ).fetchall()

    by_ligand: dict[int, dict[str, float]] = {}
    for row in rows:
        ligand_id = int(row["ligand_id"])
        if ligand_id not in stage1_ids:
            continue
        data = json.loads(row["data"])
        if not data.get("ok", False) or data.get("predicted_pic50") is None:
            continue
        target_name = str(row["target_name"]).upper()
        if "PGK2" in target_name:
            target_key = "PGK2"
        elif "PGK1" in target_name:
            target_key = "PGK1"
        else:
            continue
        by_ligand.setdefault(ligand_id, {})[target_key] = float(
            data["predicted_pic50"]
        )

    return [
        Stage2Record(
            ligand_id=ligand_id,
            pgk2_pic50=values["PGK2"],
            pgk1_pic50=values["PGK1"],
        )
        for ligand_id, values in sorted(by_ligand.items())
        if {"PGK2", "PGK1"}.issubset(values)
    ]


def write_stage_counts(
    output_dir: Path,
    atlas_records: int,
    property_passers: int,
    stage1_passers: int,
    selected_count: int,
) -> None:
    """Write the four successive counts reported in Fig. 4a."""

    rows = [
        ("atlas_records", atlas_records, "Registered ligand records"),
        (
            "property_and_alert_filters",
            property_passers,
            "Ligands submitted to PGK2 PLIP analysis after recorded hard filters",
        ),
        (
            "tyr242_interaction",
            stage1_passers,
            "PGK2 TYR242 hydrogen-bond or hydrophobic interaction",
        ),
        (
            "boltz2_nim_criterion",
            selected_count,
            "PGK2 minus PGK1 predicted_pic50 at least 0.477",
        ),
    ]
    with (output_dir / "stage_counts.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["stage", "count", "qualification"])
        writer.writerows(rows)


def write_stage2_scores(output_dir: Path, rows: list[Stage2Record]) -> None:
    """Write all paired target--counter-target scores used in Fig. 4b."""

    with (output_dir / "stage2_scores.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "ligand_id",
                "pgk2_pic50",
                "pgk1_pic50",
                "delta_pic50",
                "selected",
            ],
        )
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    "ligand_id": row.ligand_id,
                    "pgk2_pic50": row.pgk2_pic50,
                    "pgk1_pic50": row.pgk1_pic50,
                    "delta_pic50": row.delta_pic50,
                    "selected": row.selected,
                }
            )


def write_table2(
    output_dir: Path,
    rows: list[Stage2Record],
    interactions: dict[int, str],
) -> None:
    """Write the five rows and rounded values reported in manuscript Table 2."""

    with (output_dir / "table2_candidates.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "ligand_id",
                "tyr242_interaction",
                "pgk2_pic50",
                "pgk1_pic50",
                "delta_pic50",
            ],
        )
        writer.writeheader()
        for row in rows:
            if not row.selected:
                continue
            writer.writerow(
                {
                    "ligand_id": row.ligand_id,
                    "tyr242_interaction": interactions[row.ligand_id],
                    "pgk2_pic50": f"{row.pgk2_pic50:.3f}",
                    "pgk1_pic50": f"{row.pgk1_pic50:.3f}",
                    "delta_pic50": f"{row.delta_pic50:.3f}",
                }
            )


def reconstruct(db_path: Path, output_dir: Path) -> None:
    """Reconstruct and validate the released manuscript tables."""

    output_dir.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    try:
        atlas_records = int(
            connection.execute("SELECT COUNT(*) FROM ligand").fetchone()[0]
        )
        property_ids, interactions = load_stage1_evidence(connection)
        stage2_rows = load_stage2_scores(connection, set(interactions))
    finally:
        connection.close()

    selected_ids = {row.ligand_id for row in stage2_rows if row.selected}
    observed_counts = (
        atlas_records,
        len(property_ids),
        len(interactions),
        len(selected_ids),
    )
    if observed_counts != (369, 76, 58, 5):
        raise ValueError(
            "Released database does not reproduce the manuscript counts: "
            f"observed {observed_counts}, expected (369, 76, 58, 5)"
        )
    if len(stage2_rows) != 58:
        raise ValueError(f"Expected 58 paired Stage 2 scores, found {len(stage2_rows)}")
    if selected_ids != EXPECTED_SELECTED_IDS:
        raise ValueError(
            f"Selected ligand IDs differ: {sorted(selected_ids)} != "
            f"{sorted(EXPECTED_SELECTED_IDS)}"
        )

    write_stage_counts(output_dir, *observed_counts)
    write_stage2_scores(output_dir, stage2_rows)
    write_table2(output_dir, stage2_rows, interactions)

    print("Reconstructed PGK2 manuscript outputs")
    print("stage counts:", " -> ".join(str(value) for value in observed_counts))
    print("selected ligand IDs:", ", ".join(map(str, sorted(selected_ids))))
    print("output directory:", output_dir)


def main() -> None:
    """Parse command-line arguments and run the reconstruction."""

    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--db",
        type=Path,
        default=root / "data" / "farmaco.db",
        help="Released Farmaco Atlas SQLite database",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=root / "analysis",
        help="Directory for reconstructed CSV tables",
    )
    args = parser.parse_args()
    reconstruct(args.db, args.output_dir)


if __name__ == "__main__":
    main()
