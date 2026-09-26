#!/usr/bin/env python3
"""Generate the PGK2 target--counter-target manuscript figure."""

from __future__ import annotations

import argparse
import csv
import json
import sqlite3
from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager


@dataclass(frozen=True)
class Stage2Score:
    """Paired Boltz-2 NIM outputs for one ligand."""

    ligand_id: int
    pgk2_score: float
    pgk1_score: float

    @property
    def delta_score(self) -> float:
        """Return the PGK2-minus-PGK1 model-output difference."""

        return self.pgk2_score - self.pgk1_score


def load_stage2_scores(db_path: Path) -> list[Stage2Score]:
    """Load successful, paired PGK2 and PGK1 Boltz-2 outputs from Farmaco.db."""

    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    try:
        records = connection.execute(
            """
            SELECT result.ligand_id, result.data, target.name AS target_name
            FROM result
            JOIN run ON run.id = result.run_id
            JOIN target ON target.id = result.target_id
            WHERE run.tool = 'boltz2_predict'
              AND result.ligand_id IS NOT NULL
            """
        ).fetchall()
    finally:
        connection.close()

    by_ligand: dict[int, dict[str, float]] = {}
    for record in records:
        data = json.loads(record["data"])
        if not data.get("ok", False) or data.get("predicted_pic50") is None:
            continue
        target_name = str(record["target_name"]).upper()
        target = "PGK2" if "PGK2" in target_name else "PGK1" if "PGK1" in target_name else None
        if target is None:
            continue
        by_ligand.setdefault(int(record["ligand_id"]), {})[target] = float(
            data["predicted_pic50"]
        )

    return [
        Stage2Score(
            ligand_id=ligand_id,
            pgk2_score=values["PGK2"],
            pgk1_score=values["PGK1"],
        )
        for ligand_id, values in sorted(by_ligand.items())
        if {"PGK2", "PGK1"}.issubset(values)
    ]


def load_stage_counts(csv_path: Path) -> tuple[int, int, int, int]:
    """Load the four successive workflow counts reconstructed from Farmaco.db."""

    with csv_path.open(newline="") as handle:
        counts = {row["stage"]: int(row["count"]) for row in csv.DictReader(handle)}
    stage_names = (
        "atlas_records",
        "property_and_alert_filters",
        "tyr242_interaction",
        "boltz2_nim_criterion",
    )
    missing = [name for name in stage_names if name not in counts]
    if missing:
        raise ValueError(f"Missing stage counts: {', '.join(missing)}")
    return tuple(counts[name] for name in stage_names)


def _configure_style() -> None:
    """Apply the manuscript figure typography and line styling."""

    arial = Path("/System/Library/Fonts/Supplemental/Arial.ttf")
    arial_bold = Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf")
    for font_path in (arial, arial_bold):
        if font_path.is_file():
            font_manager.fontManager.addfont(font_path)
    plt.rcParams.update(
        {
            "font.family": "Arial",
            "font.size": 7.0,
            "axes.labelsize": 7.0,
            "axes.titlesize": 7.5,
            "xtick.labelsize": 6.5,
            "ytick.labelsize": 6.5,
            "axes.linewidth": 0.6,
            "xtick.major.width": 0.6,
            "ytick.major.width": 0.6,
            "xtick.major.size": 2.5,
            "ytick.major.size": 2.5,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "svg.fonttype": "none",
        }
    )


def _selected_label_positions() -> dict[int, tuple[float, float, str]]:
    """Return non-overlapping label anchors above the selection boundary."""

    return {
        369: (6.75, 8.00, "right"),
        351: (7.00, 8.31, "right"),
        160: (7.91, 8.83, "right"),
        26: (7.28, 8.64, "right"),
        78: (6.75, 7.40, "right"),
    }


def render_figure(
    rows: list[Stage2Score],
    output_stem: Path,
    stage_counts: tuple[int, int, int, int],
    threshold: float = 0.477,
) -> tuple[Path, Path, Path]:
    """Render the two-panel summary as PNG, SVG and PDF."""

    if len(rows) != 58:
        raise ValueError(f"Expected 58 paired Stage 2 ligands, found {len(rows)}")
    selected = [row for row in rows if row.delta_score >= threshold]
    if len(selected) != 5:
        raise ValueError(f"Expected five threshold passers, found {len(selected)}")
    if stage_counts[2:] != (len(rows), len(selected)):
        raise ValueError(
            "Stage-count table disagrees with the paired Boltz-2 data: "
            f"{stage_counts[2:]} != {(len(rows), len(selected))}"
        )

    _configure_style()
    ink = "#243b53"
    muted = "#829ab1"
    grid = "#d9e2ec"
    selected_color = "#27866f"

    fig, (ax0, ax1) = plt.subplots(
        1,
        2,
        figsize=(7.15, 3.35),
        gridspec_kw={"width_ratios": [0.82, 1.48]},
    )

    stages = [
        "Atlas\nrecords",
        "Property and\nalert filters",
        "TYR242\ninteraction",
        "Boltz-2 NIM\ncriterion",
    ]
    counts = list(stage_counts)
    colors = ["#334e68", "#486581", "#627d98", selected_color]
    bars = ax0.barh(stages[::-1], counts[::-1], color=colors[::-1], height=0.64)
    for bar, value in zip(bars, counts[::-1]):
        ax0.text(
            bar.get_width() + 7,
            bar.get_y() + bar.get_height() / 2,
            str(value),
            va="center",
            fontsize=7.2,
            color=ink,
        )
    ax0.set_xlim(0, 410)
    ax0.set_xlabel("Ligand records")
    ax0.set_title("a  Adaptive selection workflow", loc="left", fontweight="bold")
    ax0.spines[["top", "right", "left"]].set_visible(False)
    ax0.tick_params(axis="y", length=0)
    ax0.grid(axis="x", color=grid, linewidth=0.5)
    ax0.set_axisbelow(True)
    ax0.text(
        0.98,
        0.05,
        "Cycle 1: 181 → 3\nCycle 2: 188 → 2",
        transform=ax0.transAxes,
        ha="right",
        va="bottom",
        fontsize=6.5,
        color="#52606d",
        linespacing=1.35,
        bbox={
            "boxstyle": "square,pad=0.22",
            "facecolor": "white",
            "edgecolor": "black",
            "linewidth": 0.4,
            "alpha": 1.0,
        },
    )

    pass_mask = [row.delta_score >= threshold for row in rows]
    ax1.scatter(
        [row.pgk1_score for row, passed in zip(rows, pass_mask) if not passed],
        [row.pgk2_score for row, passed in zip(rows, pass_mask) if not passed],
        s=18,
        facecolor=muted,
        edgecolor="white",
        linewidth=0.35,
        alpha=0.78,
        zorder=2,
        label="Below threshold",
    )
    ax1.scatter(
        [row.pgk1_score for row, passed in zip(rows, pass_mask) if passed],
        [row.pgk2_score for row, passed in zip(rows, pass_mask) if passed],
        s=34,
        facecolor=selected_color,
        edgecolor=ink,
        linewidth=0.55,
        zorder=4,
        label="Selected",
    )

    lower = min(min(row.pgk1_score, row.pgk2_score) for row in rows) - 0.20
    upper = max(max(row.pgk1_score, row.pgk2_score) for row in rows) + 0.20
    ax1.plot(
        [lower, upper],
        [lower, upper],
        color="#52606d",
        linewidth=0.75,
        linestyle="--",
        zorder=1,
    )
    threshold_x_end = upper - threshold
    ax1.plot(
        [lower, threshold_x_end],
        [lower + threshold, upper],
        color="#d18b26",
        linewidth=1.0,
        linestyle="--",
        zorder=1,
    )
    ax1.text(
        7.58,
        8.22,
        "PGK2 = PGK1 + 0.477",
        rotation=45.5,
        rotation_mode="anchor",
        fontsize=5.9,
        color="#9c651c",
        ha="left",
        va="bottom",
    )

    label_positions = _selected_label_positions()
    for row in sorted(selected, key=lambda item: item.delta_score, reverse=True):
        label_x, label_y, horizontal_alignment = label_positions[row.ligand_id]
        ax1.annotate(
            f"Ligand {row.ligand_id}",
            xy=(row.pgk1_score, row.pgk2_score),
            xytext=(label_x, label_y),
            textcoords="data",
            va="center",
            ha=horizontal_alignment,
            fontsize=6.2,
            color=ink,
            arrowprops={
                "arrowstyle": "-",
                "color": "#627d98",
                "linewidth": 0.55,
                "shrinkA": 2,
                "shrinkB": 2,
            },
        )

    ax1.set_xlim(lower, upper)
    ax1.set_ylim(lower, upper)
    ax1.set_aspect("equal", adjustable="box")
    ax1.set_xlabel("PGK1 Boltz-2 NIM pIC50 score")
    ax1.set_ylabel("PGK2 Boltz-2 NIM pIC50 score")
    ax1.set_title("b  Target–counter-target comparison", loc="left", fontweight="bold")
    ax1.spines[["top", "right"]].set_visible(False)
    ax1.grid(color=grid, linewidth=0.5)
    ax1.set_axisbelow(True)
    ax1.legend(
        frameon=True,
        facecolor="white",
        edgecolor="black",
        framealpha=1.0,
        loc="lower right",
        fontsize=6.3,
        handletextpad=0.4,
    ).get_frame().set_linewidth(0.4)

    fig.subplots_adjust(left=0.12, right=0.985, top=0.82, bottom=0.22, wspace=0.42)

    output_stem.parent.mkdir(parents=True, exist_ok=True)
    outputs = tuple(output_stem.with_suffix(suffix) for suffix in (".png", ".svg", ".pdf"))
    for output in outputs:
        save_options = {"bbox_inches": "tight"}
        if output.suffix == ".png":
            save_options["dpi"] = 300
        fig.savefig(output, **save_options)
    plt.close(fig)
    return outputs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, required=True, help="Released Farmaco SQLite database")
    parser.add_argument(
        "--stage-counts",
        type=Path,
        required=True,
        help="stage_counts.csv generated by reproduce_paper_numbers.py",
    )
    parser.add_argument("--output", type=Path, required=True, help="Output stem without extension")
    args = parser.parse_args()

    rows = load_stage2_scores(args.db)
    stage_counts = load_stage_counts(args.stage_counts)
    for output in render_figure(rows, args.output, stage_counts):
        print(output)


if __name__ == "__main__":
    main()
