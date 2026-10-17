# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib>=3.8", "numpy"]
# ///
"""Overview: judge score, latency, cost and peak context per mode, one panel each.

Dots are single runs; the black bar is the 95% CI from resampling tasks. Score shows the mean,
the skewed metrics the median on a log axis. Latency is stall-adjusted when available; the open
marker is then the median of the measured latency.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from common import (
    DOUBLE_COLUMN,
    INK,
    INK_SECONDARY,
    METRICS,
    MODE_COLORS,
    MODE_MARKERS,
    MODE_NAMES,
    cli,
    load_runs,
    metric_axis,
    modes,
    run_note,
    save,
    task_bootstrap_ci,
)


def strip(ax, x: float, values: list[float], color: str, marker: str, discrete: bool) -> None:
    """Runs as dots left of x. Equal discrete values are spread evenly instead of randomly."""
    if discrete:
        xs, ys = [], []
        for value in sorted(set(values)):
            n = values.count(value)
            width = min(0.36, 0.009 * (n - 1))  # wider row = more runs with this score
            xs += list(x - 0.12 + np.linspace(-width / 2, width / 2, n))
            ys += [value] * n
    else:
        rng = np.random.default_rng(0)
        xs, ys = x - 0.12 + rng.uniform(-0.1, 0.1, len(values)), values
    ax.scatter(xs, ys, s=5, marker=marker, color=color, alpha=0.45, linewidths=0, zorder=2)


def main() -> None:
    args = cli(__doc__.splitlines()[0])
    runs, excluded = load_runs(args.package)
    mode_list = modes(runs)
    adjusted = any(r["latency_s"] != r["raw_latency_s"] for r in runs)
    fig, axes = plt.subplots(1, len(METRICS), figsize=(DOUBLE_COLUMN, 2.35))
    for ax, (key, (title, label, stat, log, _)) in zip(axes, METRICS.items()):
        for x, mode in enumerate(mode_list):
            mode_runs = [r for r in runs if r["mode"] == mode]
            values = [r[key] for r in mode_runs if r[key] is not None]
            strip(ax, x, values, MODE_COLORS[mode], MODE_MARKERS[mode], discrete=not log)
            value, low, high = task_bootstrap_ci(mode_runs, key, stat)
            ax.plot([x + 0.2] * 2, [low, high], color=INK, linewidth=1, zorder=3)
            ax.plot(
                x + 0.2,
                value,
                marker=MODE_MARKERS[mode],
                markersize=5.5,
                color=MODE_COLORS[mode],
                markeredgecolor="white",
                markeredgewidth=0.7,
                zorder=4,
            )
            raw = np.median([r["raw_latency_s"] for r in mode_runs])
            if key == "latency_s" and abs(raw - value) > 1:
                ax.plot(
                    x + 0.34,
                    raw,
                    marker=MODE_MARKERS[mode],
                    markersize=4.5,
                    markerfacecolor="white",
                    markeredgecolor=INK_SECONDARY,
                    markeredgewidth=0.7,
                    zorder=3,
                )
        ax.set_title(title + (" (stalls removed)" if key == "latency_s" and adjusted else ""))
        ax.set_ylabel(label)
        metric_axis(ax, key)
        ax.set_xticks(
            range(len(mode_list)), [MODE_NAMES[m].replace(" + ", "\n+ ") for m in mode_list]
        )
        ax.set_xlim(-0.5, len(mode_list) - 0.5)
        ax.tick_params(axis="x", length=0)
        ax.grid(axis="x", visible=False)
    note = "Dots: runs. Bar: 95% CI over tasks. Marker: mean (score) or median."
    if adjusted:
        note += " Open marker: measured latency."
    fig.text(0.0, -0.02, note + run_note(excluded), color=INK_SECONDARY, fontsize=6.5, va="top")
    fig.tight_layout(w_pad=1.5)
    save(fig, args.out, "overview")


if __name__ == "__main__":
    main()
