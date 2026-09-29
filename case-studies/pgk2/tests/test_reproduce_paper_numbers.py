from __future__ import annotations

import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "reproduce_paper_numbers.py"
DB_PATH = ROOT / "data" / "farmaco.db"


class ReproducePaperNumbersTest(unittest.TestCase):
    def run_reconstruction(self, output_dir: Path) -> None:
        completed = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "--db",
                str(DB_PATH),
                "--output-dir",
                str(output_dir),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)

    def test_reconstructs_the_four_manuscript_stage_counts(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            output_dir = Path(tmpdir)
            self.run_reconstruction(output_dir)
            with (output_dir / "stage_counts.csv").open(newline="") as handle:
                rows = list(csv.DictReader(handle))

        self.assertEqual(
            [(row["stage"], int(row["count"])) for row in rows],
            [
                ("atlas_records", 369),
                ("property_and_alert_filters", 76),
                ("tyr242_interaction", 58),
                ("boltz2_nim_criterion", 5),
            ],
        )

    def test_reconstructs_all_58_paired_stage2_scores(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            output_dir = Path(tmpdir)
            self.run_reconstruction(output_dir)
            with (output_dir / "stage2_scores.csv").open(newline="") as handle:
                rows = list(csv.DictReader(handle))

        self.assertEqual(len(rows), 58)
        selected = {
            int(row["ligand_id"]): float(row["delta_pic50"])
            for row in rows
            if row["selected"] == "True"
        }
        self.assertEqual(set(selected), {26, 78, 160, 351, 369})
        self.assertAlmostEqual(selected[26], 0.52615234375, places=12)
        self.assertAlmostEqual(selected[78], 0.50084375, places=12)
        self.assertAlmostEqual(selected[160], 0.6843310546875, places=12)
        self.assertAlmostEqual(selected[351], 0.73128515625, places=12)
        self.assertAlmostEqual(selected[369], 1.07628125, places=12)

    def test_reconstructs_table2_values_and_tyr242_interactions(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            output_dir = Path(tmpdir)
            self.run_reconstruction(output_dir)
            with (output_dir / "table2_candidates.csv").open(newline="") as handle:
                rows = list(csv.DictReader(handle))

        observed = [
            (
                int(row["ligand_id"]),
                row["tyr242_interaction"],
                row["pgk2_pic50"],
                row["pgk1_pic50"],
                row["delta_pic50"],
            )
            for row in rows
        ]
        self.assertEqual(
            observed,
            [
                (26, "Hydrophobic", "7.943", "7.417", "0.526"),
                (78, "Hydrogen bond", "7.140", "6.639", "0.501"),
                (160, "Hydrogen bond", "8.138", "7.454", "0.684"),
                (351, "Hydrophobic", "7.914", "7.182", "0.731"),
                (369, "Hydrogen bond", "7.779", "6.703", "1.076"),
            ],
        )


if __name__ == "__main__":
    unittest.main()
