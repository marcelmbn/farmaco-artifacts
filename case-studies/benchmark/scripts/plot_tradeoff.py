# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib>=3.8", "numpy"]
# ///
"""Trade-offs: judge score against latency, cost and peak context.

Small markers are tasks (mean score and median metric over the task's runs of that mode); the
large marker is the mode overall, with lines for the 95% CIs from resampling tasks on both axes.
"""

from __future__ import annotations

import matplotlib.pyplot as plt

from common import (
    DOUBLE_COLUMN,
    EXTRA_METRICS,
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
    task_bootstrap_ci,
)


def make_tradeoff(
    runs: list[dict], keys: list[str], figsize: tuple[float, float] = (DOUBLE_COLUMN, 2.5)
) -> plt.Figure:
    """Draw selected score--resource comparisons using the shared summary statistics."""
    mode_list = modes(runs)
    score_stat = METRICS["overall"][2]
    fig, axes = plt.subplots(1, len(keys), figsize=figsize, sharey=True)
    for ax, key in zip(axes, keys):
        title, label, stat, _, _ = METRICS[key] if key in METRICS else EXTRA_METRICS[key]
        for mode in mode_list:
            mode_runs = [r for r in runs if r["mode"] == mode]
            tasks = sorted({r["task"] for r in mode_runs})  # fixed draw order
            for task in tasks:
                task_runs = [r for r in mode_runs if r["task"] == task]
                xs = [r[key] for r in task_runs if r[key] is not None]
                ys = [r["overall"] for r in task_runs if r["overall"] is not None]
                if xs and ys:
                    ax.plot(
                        stat(xs),
                        score_stat(ys),
                        marker=MODE_MARKERS[mode],
                        markersize=3.2,
                        color=MODE_COLORS[mode],
                        alpha=0.45,
                        markeredgewidth=0,
                        zorder=2 + MODE_ZORDER[mode],
                    )
            x, x_low, x_high = task_bootstrap_ci(mode_runs, key, stat)
            y, y_low, y_high = task_bootstrap_ci(mode_runs, "overall", score_stat)
            ax.plot([x_low, x_high], [y, y], color=MODE_COLORS[mode], linewidth=1.1,
                    zorder=3 + MODE_ZORDER[mode])
            ax.plot([x, x], [y_low, y_high], color=MODE_COLORS[mode], linewidth=1.1,
                    zorder=3 + MODE_ZORDER[mode])
            ax.plot(
                x,
                y,
                marker=MODE_MARKERS[mode],
                markersize=6.5,
                color=MODE_COLORS[mode],
                markeredgecolor="white",
                markeredgewidth=0.8,
                zorder=4 + MODE_ZORDER[mode],
            )
        metric_axis(ax, key, axis="x")
        ax.set_xlabel(label)
        ax.set_title(f"score vs {title}")
    metric_axis(axes[0], "overall")
    # Task means span only part of 0-10; start below the lowest instead of at 0.
    lowest = min(line.get_ydata()[0] for line in axes[0].lines)
    axes[0].set_ylim(max(0.0, int(lowest) - 0.5), 10.4)
    axes[0].yaxis.set_major_locator(plt.MultipleLocator(1))
    axes[0].set_ylabel(METRICS["overall"][1])
    mode_legend(fig, mode_list, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(w_pad=1.2)
    return fig


def main() -> None:
    args = cli(__doc__.splitlines()[0])
    runs, _ = load_runs(args.package)
    fig = make_tradeoff(runs, [k for k in METRICS if k != "overall"])
    save(fig, args.out, "tradeoff")


if __name__ == "__main__":
    main()
