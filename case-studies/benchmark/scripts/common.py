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
MODE_NAMES = {"A": "ElAgente + database", "B": "ElAgente", "C": "Codex"}
# Fixed per mode (colour follows the entity, never its rank), so a figure with fewer modes keeps
# the same colours. The first three slots of the validated reference palette; the aqua slot is
# below 3:1 on white, so every mode also has its own marker shape and a legend entry.
MODE_COLORS = {"A": "#2a78d6", "B": "#eb6834", "C": "#1baf7a"}
MODE_MARKERS = {"A": "o", "B": "s", "C": "^"}
SUBSCORES = {
    "task_completion": "Task completion",
    "scientific_correctness": "Scientific correctness",
    "evidence_consistency": "Evidence consistency",
    "overall": "Overall",
}
VERDICTS = ["pass", "partial", "fail"]
# Status colours (reserved for verdicts), always shown with their verdict label.
VERDICT_COLORS = {"pass": "#0ca30c", "partial": "#fab219", "fail": "#d03b3b"}

INK = "#0b0b0b"
INK_SECONDARY = "#52514e"
GRID = "#e1e0d9"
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
    "overall": ("Judge score", "Score (0–10)", np.mean, False, lambda v: f"{v:g}"),
    "latency_s": ("Latency", "Seconds per run", np.median, True, lambda v: f"{v:,.0f}"),
    "cost_usd": ("Cost", "USD per run", np.median, True, lambda v: f"${v:g}"),
    "peak_context": ("Peak context", "Input tokens", np.median, True, _tokens),
}


def metric_axis(ax: plt.Axes, key: str, axis: str = "y") -> None:
    """Scale, ticks and tick labels of one metric on the x or y axis."""
    _, _, _, log, label = METRICS[key]
    target = ax.yaxis if axis == "y" else ax.xaxis
    if log:
        (ax.set_yscale if axis == "y" else ax.set_xscale)("log")
        target.set_major_locator(LogLocator(subs=(1, 2, 5)))
        target.set_minor_formatter(NullFormatter())
    else:
        (ax.set_ylim if axis == "y" else ax.set_xlim)(-0.3, 10.5)
        target.set_major_locator(FixedLocator(range(0, 11, 2)))
    target.set_major_formatter(FuncFormatter(lambda v, _pos: label(v)))


def run_note(excluded: list[dict]) -> str:
    if not excluded:
        return ""
    return f" {len(excluded)} run(s) ending in a runner error excluded."


def task_label(task: str) -> str:
    return task.replace("_", " ")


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
    fig.savefig(out / f"{name}.svg", metadata={"Date": None})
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
