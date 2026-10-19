"""Shared data loading and style for the benchmark figures.

All data comes from ``analysis/runs.csv`` in this package: one row per agent run with its judge
score (median of the run's judge sessions), the sessions' verdicts, the median sub-scores, latency
(measured, and with ~300 s model-call stalls removed for modes A and B), cost, tokens and peak
context.
"""

from __future__ import annotations

import argparse
import csv
from collections.abc import Callable, Sequence
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FixedLocator, FuncFormatter, LogLocator, NullFormatter

# Mode letters as written by the runners; names as they should appear in the paper.
MODE_NAMES = {"A": "Fármaco", "B": "plain tool calls", "C": "Codex"}
# Fixed per mode (colour follows the entity, never its rank), so a figure with fewer modes keeps
# the same colours. Teal and amber match the manuscript's AmpC/PGK2 figures;
# purple matches its TBXT figure. Distinct hues and marker shapes separate the modes.
MODE_COLORS = {"A": "#27866f", "B": "#d18b26", "C": "#7b5aa6"}
MODE_MARKERS = {"A": "o", "B": "s", "C": "^"}
# Within each visual layer, draw Fármaco above plain tool calls above Codex.
MODE_ZORDER = {"A": 0.2, "B": 0.1, "C": 0.0}
SUBSCORES = {
    "task_completion": "task completion",
    "scientific_correctness": "scientific correctness",
    "evidence_consistency": "evidence consistency",
    "overall": "overall",
}
VERDICTS = ["pass", "partial", "fail"]
# Verdict colours, always shown with their verdict label.
VERDICT_COLORS = {"pass": "#27866f", "partial": "#d18b26", "fail": "#a54b4b"}

INK = "#243b53"
INK_SECONDARY = "#52606d"
GRID = "#d9e2ec"

# Scientific task names, checked against prompts/easy/<task>/prompt.md.
# Keep proper names, target symbols and scientific abbreviations in their standard case.
TASK_NAMES = {
    "STK17B_Boltz-2_48": "STK17B binding prediction (48 ligands)",
    "STK17B_sequence_alignment": "STK17B kinase-domain conservation",
    "STK17B_structure_sequence": "STK17B structure and sequence",
    "ampc_admet_comparison": "AmpC hit ADMET comparison",
    "ampc_docking_validation": "AmpC docking and pose assessment",
    "ampc_hit_triage": "AmpC hit triage",
    "ampc_pocket_detection": "AmpC binding-pocket detection",
    "ampc_screening_analysis": "AmpC screening analysis",
    "ampc_staged_followup": "AmpC reference binding-mode comparison",
    "ampc_staged_screening": "AmpC staged hit prioritization",
    "ampc_synthesis_analogues": "synthesis-supported AmpC analogues",
    "building_blocks_filter_for_reaction": "amidation building-block selection",
    "kpthil_sequence_structure": "KpThiL structure prediction",
    "kpthil_substrate_interactions": "KpThiL substrate recognition",
    "ligand_cartesian_geometry": "ligand conformer ensembles",
    "molecular_shape_feature_compare": "3D shape and pharmacophore comparison",
    "pgk2_pocket_generation": "PGK2 pocket-conditioned generation",
    "pgk2_property_screen": "PGK2 candidate property screening",
    "tbxt_complex_prediction": "TBXT co-folding poses",
    "tbxt_scaffold_elaboration": "TBXT scaffold elaboration",
    "tyk2_reference_comparison": "TYK2 reference-ligand comparison",
    "tyk2_template_pose": "TYK2 analogue binding-mode hypotheses",
}
# Journal column widths in inches.
SINGLE_COLUMN = 3.5
DOUBLE_COLUMN = 7.2

mpl.rcParams.update({
    "font.family": "Roboto Condensed",
    "font.size": 7.5,
    "axes.titlesize": 8,
    "axes.titleweight": "medium",
    "axes.titlelocation": "left",
    "axes.labelsize": 7.5,
    "axes.labelcolor": INK,
    "axes.edgecolor": INK_SECONDARY,
    "axes.linewidth": 0.6,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.axisbelow": True,
    "grid.color": GRID,
    "grid.linewidth": 0.5,
    "xtick.color": INK_SECONDARY,
    "ytick.color": INK_SECONDARY,
    "xtick.labelcolor": INK,
    "ytick.labelcolor": INK,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "xtick.minor.size": 1.5,
    "ytick.minor.size": 1.5,
    "legend.fontsize": 7,
    "legend.frameon": False,
    "text.color": INK,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02,
    # ponytail: glyphs as paths, so the SVG shows Roboto Condensed without the font installed;
    # set "none" for editable text (then the reader needs the font).
    "svg.fonttype": "path",
    "svg.hashsalt": "farmaco-figures",  # stable element ids, so reruns diff cleanly
})


def load_runs(package: Path) -> tuple[list[dict], list[dict]]:
    """(runs, excluded): one dict per agent run from analysis/runs.csv; nothing is excluded here.

    Numbers are floats or None. ``latency_s`` is the stall-adjusted latency (mode C is measured
    only), ``raw_latency_s`` the measured one.
    """

    def number(value: str | None) -> float | None:
        return float(value) if value not in (None, "") else None

    runs = []
    with (package / "analysis" / "runs.csv").open() as stream:
        for row in csv.DictReader(stream):
            run = {
                "task": row["task"],
                "mode": row["mode"],
                "raw_latency_s": number(row["latency_s"]),
                "latency_s": number(row["latency_adjusted_s"]),
                "cost_usd": number(row["cost_usd"]),
                "cost_excl_web_search_usd": number(row["cost_excl_web_search_usd"]),
                "tokens": number(row["tokens"]),
                "peak_context": number(row["peak_context"]),
                "overall": number(row["score"]),
                "verdicts": [v for v in row["verdicts"].split("/") if v],
                "error": "",
            }
            for key in SUBSCORES:
                if key != "overall":
                    run[key] = number(row[key])
            runs.append(run)
    if not runs:
        raise SystemExit(f"No runs in {package / 'analysis' / 'runs.csv'}")
    return runs, []


def modes(runs: list[dict]) -> list[str]:
    return [m for m in MODE_NAMES if any(r["mode"] == m for r in runs)]


def task_bootstrap_ci(
    runs: list[dict],
    key: str,
    stat: Callable[[np.ndarray], float] = np.mean,
    reps: int = 5000,
) -> tuple[float, float, float]:
    """``stat`` over all runs, with a 95% CI from resampling whole tasks (runs within a task are
    not independent). Returns (value, low, high); runs without a value are skipped."""
    by_task: dict[str, list[float]] = {}
    for r in runs:
        if r[key] is not None:
            by_task.setdefault(r["task"], []).append(r[key])
    groups = [np.array(v) for v in by_task.values()]
    value = float(stat(np.concatenate(groups)))
    rng = np.random.default_rng(0)
    draws = [
        stat(np.concatenate([groups[i] for i in rng.integers(len(groups), size=len(groups))]))
        for _ in range(reps)
    ]
    low, high = np.percentile(draws, [2.5, 97.5])
    return value, float(low), float(high)


def _tokens(value: float) -> str:
    return f"{value / 1000:g}k" if value >= 1000 else f"{value:g}"


# key: (title, axis label, statistic, log axis, tick label). Score shows the mean; the skewed
# metrics show the median on a log axis.
METRICS: dict[str, tuple[str, str, Callable, bool, Callable[[float], str]]] = {
    "overall": ("judge score", "score (0–10)", np.mean, False, lambda v: f"{v:g}"),
    "latency_s": ("latency", "seconds per run", np.median, True, lambda v: f"{v:,.0f}"),
    "cost_usd": ("cost", "USD per run", np.median, True, lambda v: f"${v:g}"),
    "peak_context": ("peak context", "input tokens", np.median, True, _tokens),
}

# Additional metrics for focused comparisons; the four-panel summaries use METRICS.
EXTRA_METRICS: dict[str, tuple[str, str, Callable, bool, Callable[[float], str]]] = {
    "cost_excl_web_search_usd": (
        "search-adjusted cost", "search-adjusted cost (USD per run)",
        np.median, True, lambda v: f"${v:g}",
    ),
}


def metric_axis(ax: plt.Axes, key: str, axis: str = "y") -> None:
    """Scale, ticks and tick labels of one metric on the x or y axis."""
    _, _, _, log, label = METRICS[key] if key in METRICS else EXTRA_METRICS[key]
    target = ax.yaxis if axis == "y" else ax.xaxis
    if log:
        (ax.set_yscale if axis == "y" else ax.set_xscale)("log")
        target.set_major_locator(LogLocator(subs=(1, 2, 5)))
        target.set_minor_formatter(NullFormatter())
    else:
        (ax.set_ylim if axis == "y" else ax.set_xlim)(-0.3, 10.5)
        target.set_major_locator(FixedLocator(range(0, 11, 2)))
    target.set_major_formatter(FuncFormatter(lambda v, _pos: label(v)))


def task_label(task: str) -> str:
    return TASK_NAMES[task]


def mode_legend(fig: plt.Figure, mode_list: Sequence[str], **kwargs) -> None:
    handles = [
        plt.Line2D(
            [],
            [],
            linestyle="",
            marker=MODE_MARKERS[m],
            markersize=5,
            markerfacecolor=MODE_COLORS[m],
            markeredgecolor="white",
            markeredgewidth=0.6,
            label=MODE_NAMES[m],
        )
        for m in mode_list
    ]
    fig.legend(handles=handles, ncol=len(handles), handletextpad=0.3, columnspacing=1.2, **kwargs)


def save(fig: plt.Figure, out: Path, name: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{name}.svg"
    fig.savefig(path, metadata={"Date": None})
    # Matplotlib leaves spaces at the end of SVG path lines.
    path.write_text("\n".join(line.rstrip() for line in path.read_text().splitlines()) + "\n")
    plt.close(fig)
    print(out / f"{name}.svg")


def cli(description: str) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument(
        "package",
        type=Path,
        nargs="?",
        default=Path(__file__).resolve().parents[1],
        help="Benchmark package folder (default: the one holding this script)",
    )
    parser.add_argument("--out", type=Path, help="Output folder (default: <package>/figures)")
    args = parser.parse_args()
    args.out = args.out or args.package / "figures"
    return args
