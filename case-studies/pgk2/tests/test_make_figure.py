from __future__ import annotations

import csv
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from itertools import combinations
from math import hypot
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

from make_figure import (  # noqa: E402
    _selected_label_positions,
    load_stage2_scores,
    render_figure,
)


DB_PATH = ROOT / "data" / "farmaco.db"
FIGURE_SCRIPT = SCRIPTS / "make_figure.py"
STAGE_COUNTS = (369, 76, 58, 5)


class LoadStage2ScoresTest(unittest.TestCase):
    def test_returns_58_matched_target_pairs(self) -> None:
        rows = load_stage2_scores(DB_PATH)

        self.assertEqual(len(rows), 58)
        self.assertEqual(len({row.ligand_id for row in rows}), 58)
        self.assertTrue(
            all(row.pgk2_score is not None and row.pgk1_score is not None for row in rows)
        )

    def test_prespecified_threshold_selects_the_expected_five_ligands(self) -> None:
        rows = load_stage2_scores(DB_PATH)
        selected = {
            row.ligand_id: row.delta_score for row in rows if row.delta_score >= 0.477
        }
        expected = {
            26: 0.52615234375,
            78: 0.50084375,
            160: 0.6843310546875,
            351: 0.73128515625,
            369: 1.07628125,
        }

        self.assertEqual(set(selected), set(expected))
        for ligand_id, expected_delta in expected.items():
            self.assertAlmostEqual(selected[ligand_id], expected_delta, places=12)


class RenderFigureTest(unittest.TestCase):
    def test_panel_a_uses_supplied_stage_counts(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmpdir_path = Path(tmpdir)
            stage_counts_path = tmpdir_path / "stage_counts.csv"
            with stage_counts_path.open("w", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(["stage", "count", "qualification"])
                writer.writerows(
                    [
                        ("atlas_records", 41, "fixture"),
                        ("property_and_alert_filters", 31, "fixture"),
                        ("tyr242_interaction", 58, "fixture"),
                        ("boltz2_nim_criterion", 5, "fixture"),
                    ]
                )
            output_stem = tmpdir_path / "pgk2_case_study"
            completed = subprocess.run(
                [
                    sys.executable,
                    str(FIGURE_SCRIPT),
                    "--db",
                    str(DB_PATH),
                    "--stage-counts",
                    str(stage_counts_path),
                    "--output",
                    str(output_stem),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            svg_path = output_stem.with_suffix(".svg")
            root = ET.parse(svg_path).getroot()
            labels = {
                "".join(element.itertext())
                for element in root.iter()
                if element.tag.endswith("text")
            }

        self.assertTrue({"41", "31", "58", "5"}.issubset(labels))
        self.assertNotIn("369", labels)
        self.assertNotIn("76", labels)

    def test_writes_png_svg_and_pdf_outputs(self) -> None:
        rows = load_stage2_scores(DB_PATH)

        with tempfile.TemporaryDirectory() as tmpdir:
            outputs = render_figure(rows, Path(tmpdir) / "pgk2_case_study", STAGE_COUNTS)

            self.assertEqual({path.suffix for path in outputs}, {".png", ".svg", ".pdf"})
            for path in outputs:
                self.assertTrue(path.is_file())
                self.assertGreater(path.stat().st_size, 1_000)

    def test_panel_a_omits_requested_molecule_note(self) -> None:
        rows = load_stage2_scores(DB_PATH)

        with tempfile.TemporaryDirectory() as tmpdir:
            outputs = render_figure(rows, Path(tmpdir) / "pgk2_case_study", STAGE_COUNTS)
            svg_path = next(path for path in outputs if path.suffix == ".svg")
            svg_text = svg_path.read_text(encoding="utf-8")

        self.assertNotIn("400 molecules requested", svg_text)

    def test_figure_omits_redundant_outer_title_and_note(self) -> None:
        rows = load_stage2_scores(DB_PATH)

        with tempfile.TemporaryDirectory() as tmpdir:
            outputs = render_figure(rows, Path(tmpdir) / "pgk2_case_study", STAGE_COUNTS)
            svg_path = next(path for path in outputs if path.suffix == ".svg")
            svg_text = svg_path.read_text(encoding="utf-8")

        self.assertNotIn(
            "Adaptive PGK2 ligand selection using PGK1 as a counter-target",
            svg_text,
        )
        self.assertNotIn(
            "Scores are Boltz-2 NIM model outputs; the threshold was prespecified in the workflow.",
            svg_text,
        )

    def test_panel_b_compares_pgk1_and_pgk2_scores_directly(self) -> None:
        rows = load_stage2_scores(DB_PATH)

        with tempfile.TemporaryDirectory() as tmpdir:
            outputs = render_figure(rows, Path(tmpdir) / "pgk2_case_study", STAGE_COUNTS)
            svg_path = next(path for path in outputs if path.suffix == ".svg")
            svg_text = svg_path.read_text(encoding="utf-8")

        self.assertIn("PGK1 Boltz-2 NIM pIC50 score", svg_text)
        self.assertIn("PGK2 Boltz-2 NIM pIC50 score", svg_text)
        self.assertIn("PGK2 = PGK1 + 0.477", svg_text)

    def test_panel_b_legend_is_inside_the_plot_area(self) -> None:
        rows = load_stage2_scores(DB_PATH)

        with tempfile.TemporaryDirectory() as tmpdir:
            outputs = render_figure(rows, Path(tmpdir) / "pgk2_case_study", STAGE_COUNTS)
            svg_path = next(path for path in outputs if path.suffix == ".svg")
            root = ET.parse(svg_path).getroot()
            legend_text = next(
                element
                for element in root.iter()
                if element.tag.endswith("text")
                and "".join(element.itertext()) == "Below threshold"
            )
            clip_rects = [
                element
                for element in root.iter()
                if element.tag.endswith("rect") and "width" in element.attrib
            ]
            panel_b_rect = max(clip_rects, key=lambda element: float(element.attrib["x"]))
            panel_b_right = float(panel_b_rect.attrib["x"]) + float(
                panel_b_rect.attrib["width"]
            )

        self.assertLess(float(legend_text.attrib["x"]), panel_b_right)

    def test_panel_b_legend_has_the_adjusted_pptx_frame(self) -> None:
        rows = load_stage2_scores(DB_PATH)

        with tempfile.TemporaryDirectory() as tmpdir:
            outputs = render_figure(rows, Path(tmpdir) / "pgk2_case_study", STAGE_COUNTS)
            svg_path = next(path for path in outputs if path.suffix == ".svg")
            root = ET.parse(svg_path).getroot()
            legend = next(
                element
                for element in root.iter()
                if element.attrib.get("id") == "legend_1"
            )
            frame_styles = [
                element.attrib.get("style", "")
                for element in legend.iter()
                if element.tag.endswith("path")
            ]

        self.assertTrue(
            any(
                "fill: #ffffff" in style and "stroke: #000000" in style
                for style in frame_styles
            ),
            "Panel B legend must retain the thin black frame from the adjusted PPTX",
        )

    def test_panel_b_omits_equal_score_line_label(self) -> None:
        rows = load_stage2_scores(DB_PATH)

        with tempfile.TemporaryDirectory() as tmpdir:
            outputs = render_figure(rows, Path(tmpdir) / "pgk2_case_study", STAGE_COUNTS)
            svg_path = next(path for path in outputs if path.suffix == ".svg")
            root = ET.parse(svg_path).getroot()
            labels = {
                "".join(element.itertext())
                for element in root.iter()
                if element.tag.endswith("text")
            }

        self.assertNotIn("PGK2 = PGK1", labels)

    def test_cycle_summary_has_an_opaque_white_background(self) -> None:
        rows = load_stage2_scores(DB_PATH)

        with tempfile.TemporaryDirectory() as tmpdir:
            outputs = render_figure(rows, Path(tmpdir) / "pgk2_case_study", STAGE_COUNTS)
            svg_path = next(path for path in outputs if path.suffix == ".svg")
            root = ET.parse(svg_path).getroot()
            background_styles: list[str] = []
            for parent in root.iter():
                children = list(parent)
                for index, child in enumerate(children):
                    if "Cycle 1: 181 → 3" not in "".join(child.itertext()) or index == 0:
                        continue
                    background_styles = [
                        element.attrib.get("style", "")
                        for element in children[index - 1].iter()
                    ]

        self.assertTrue(
            any("fill: #ffffff" in style for style in background_styles),
            "Cycle summary must have an opaque white rectangle behind it",
        )
        self.assertTrue(
            any("stroke: #000000" in style for style in background_styles),
            "Cycle summary must retain the thin black frame from the adjusted PPTX",
        )

    def test_reference_lines_and_threshold_label_match_adjusted_pptx(self) -> None:
        rows = load_stage2_scores(DB_PATH)

        with tempfile.TemporaryDirectory() as tmpdir:
            outputs = render_figure(rows, Path(tmpdir) / "pgk2_case_study", STAGE_COUNTS)
            svg_path = next(path for path in outputs if path.suffix == ".svg")
            root = ET.parse(svg_path).getroot()
            equality_styles = [
                element.attrib.get("style", "")
                for element in root.iter()
                if element.tag.endswith("path")
                and "stroke: #52606d" in element.attrib.get("style", "")
                and "stroke-width: 0.75" in element.attrib.get("style", "")
            ]
            threshold_label = next(
                element
                for element in root.iter()
                if element.tag.endswith("text")
                and "".join(element.itertext()) == "PGK2 = PGK1 + 0.477"
            )

        self.assertTrue(
            any("stroke-dasharray" in style for style in equality_styles),
            "The PGK1 = PGK2 reference line must be dashed",
        )
        self.assertNotIn("rotate(-0", threshold_label.attrib.get("transform", ""))

    def test_selected_label_positions_match_the_adjusted_pptx(self) -> None:
        positions = _selected_label_positions()
        expected = {
            369: (6.75, 8.00, "right"),
            351: (7.00, 8.31, "right"),
            160: (7.91, 8.83, "right"),
            26: (7.28, 8.64, "right"),
            78: (6.75, 7.40, "right"),
        }

        self.assertEqual(set(positions), set(expected))
        for ligand_id, (expected_x, expected_y, expected_alignment) in expected.items():
            x, y, alignment = positions[ligand_id]
            self.assertAlmostEqual(x, expected_x, places=2)
            self.assertAlmostEqual(y, expected_y, places=2)
            self.assertEqual(alignment, expected_alignment)

    def test_selected_labels_are_above_threshold_and_clear_of_markers(self) -> None:
        rows = load_stage2_scores(DB_PATH)
        positions = _selected_label_positions()

        for ligand_id, (x, y, horizontal_alignment) in positions.items():
            self.assertEqual(horizontal_alignment, "right")
            text_right = x if horizontal_alignment == "right" else x + 0.65
            self.assertGreater(
                y - 0.06,
                text_right + 0.477 + 0.08,
                f"Ligand {ligand_id} label must sit above the threshold line",
            )
            marker_distance = min(
                hypot(x - row.pgk1_score, y - row.pgk2_score) for row in rows
            )
            self.assertGreater(
                marker_distance,
                0.18,
                f"Ligand {ligand_id} label is too close to a marker",
            )

        for (first_id, first), (second_id, second) in combinations(positions.items(), 2):
            self.assertGreater(
                hypot(first[0] - second[0], first[1] - second[1]),
                0.35,
                f"Ligand {first_id} and Ligand {second_id} labels are too close",
            )

    def test_selected_label_leaders_use_the_requested_sides(self) -> None:
        rows_by_id = {
            row.ligand_id: row for row in load_stage2_scores(DB_PATH)
        }
        positions = _selected_label_positions()

        self.assertLessEqual(positions[351][0], 7.0)
        self.assertGreater(positions[160][0], rows_by_id[160].pgk1_score)
        self.assertLess(positions[26][0], rows_by_id[26].pgk1_score)


if __name__ == "__main__":
    unittest.main()
