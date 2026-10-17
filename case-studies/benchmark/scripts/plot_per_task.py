# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib>=3.8", "numpy"]
# ///
"""Per task: judge score, latency, cost and peak context of each mode, as dot plots.

One row per task; each marker is the mode's mean score (or median of the skewed metrics) over its
runs of that task, and the grey line spans the modes.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator

from common import (
    DOUBLE_COLUMN,
    GRID,
    METRICS,
    MODE_COLORS,
    MODE_MARKERS,
    MODE_ZORDER,
    cli,
    load_runs,
    metric_axis,
    mode_legend,
    modes,
    save,
    task_label,
)


def main() -> None:
    args = cli(__doc__.splitlines()[0])
    runs, _ = load_runs(args.package)
    mode_list = modes(runs)
    tasks = sorted({r["task"] for r in runs}, key=str.lower, reverse=True)  # A at the top
    height = 0.75 + 0.16 * len(tasks)
    fig, axes = plt.subplots(1, len(METRICS), figsize=(DOUBLE_COLUMN, height), sharey=True)
    for ax, (key, (title, _label, stat, _log, _)) in zip(axes, METRICS.items()):
        for y, task in enumerate(tasks):
            points = {}
            for mode in mode_list:
                values = [
                    r[key]
                    for r in runs
                    if r["task"] == task and r["mode"] == mode and r[key] is not None
                ]
                if values:
                    points[mode] = stat(values)
            if len(points) > 1:
                ax.plot(
                    [min(points.values()), max(points.values())],
                    [y, y],
                    color=GRID,
                    linewidth=1.6,
                    solid_capstyle="round",
                    zorder=1,
                )
            for mode, value in points.items():
                ax.plot(
                    value,
                    y,
                    marker=MODE_MARKERS[mode],
                    markersize=4.2,
                    color=MODE_COLORS[mode],
                    markeredgecolor="white",
                    markeredgewidth=0.5,
                    linestyle="",
                    zorder=2 + MODE_ZORDER[mode],
                )
        ax.set_title(title)
        metric_axis(ax, key, axis="x")
        if key == "cost_usd":
            # Keep currency labels apart in the narrow task panels.
            ax.xaxis.set_major_locator(FixedLocator([0.05, 0.2, 1.0]))
        ax.grid(axis="y", visible=False)
        ax.tick_params(axis="y", length=0)
        ax.set_ylim(-0.7, len(tasks) - 0.3)
    axes[0].set_yticks(range(len(tasks)), [task_label(t) for t in tasks])
    mode_legend(fig, mode_list, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(w_pad=1.0)
    save(fig, args.out, "per_task")


if __name__ == "__main__":
    main()
