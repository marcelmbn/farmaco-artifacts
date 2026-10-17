# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib>=3.8", "numpy"]
# ///
"""Judge details: mean sub-scores per mode, and the share of judge verdicts per mode.

Sub-scores are each run's median over its judge sessions, averaged over runs, with a 95% CI from
resampling tasks. Verdict shares count every successful judge session.
"""

from __future__ import annotations

import matplotlib.pyplot as plt

from common import (
    DOUBLE_COLUMN,
    INK,
    INK_SECONDARY,
    MODE_COLORS,
    MODE_MARKERS,
    MODE_NAMES,
    SUBSCORES,
    VERDICT_COLORS,
    VERDICTS,
    cli,
    load_runs,
    mode_legend,
    modes,
    run_note,
    save,
    task_bootstrap_ci,
)


def main() -> None:
    args = cli(__doc__.splitlines()[0])
    runs, excluded = load_runs(args.package)
    mode_list = modes(runs)
    fig, (scores, shares) = plt.subplots(
        1, 2, figsize=(DOUBLE_COLUMN, 0.9 + 0.32 * len(SUBSCORES)), width_ratios=[1.15, 1]
    )

    rows = list(reversed(SUBSCORES))  # first sub-score at the top
    offset = {m: (len(mode_list) - 1) / 2 * 0.22 - i * 0.22 for i, m in enumerate(mode_list)}
    for y, key in enumerate(rows):
        for mode in mode_list:
            mode_runs = [r for r in runs if r["mode"] == mode]
            if all(r[key] is None for r in mode_runs):
                continue
            value, low, high = task_bootstrap_ci(mode_runs, key)
            scores.plot([low, high], [y + offset[mode]] * 2, color=INK, linewidth=0.9, zorder=2)
            scores.plot(
                value,
                y + offset[mode],
                marker=MODE_MARKERS[mode],
                markersize=4.5,
                color=MODE_COLORS[mode],
                markeredgecolor="white",
                markeredgewidth=0.5,
                zorder=3,
            )
    scores.set_yticks(range(len(rows)), [SUBSCORES[k] for k in rows])
    scores.tick_params(axis="y", length=0)
    scores.grid(axis="y", visible=False)
    scores.set_xlabel("Mean score (0–10)")
    scores.set_title("Judge sub-scores")

    for y, mode in enumerate(reversed(mode_list)):
        verdicts = [v for r in runs if r["mode"] == mode for v in r["verdicts"]]
        left = 0.0
        for verdict in VERDICTS:
            share = verdicts.count(verdict) / len(verdicts)
            if not share:
                continue
            shares.barh(
                y,
                share,
                left=left,
                height=0.62,
                color=VERDICT_COLORS[verdict],
                edgecolor="white",
                linewidth=1,  # surface gap between segments
            )
            if share >= 0.06:
                shares.text(
                    left + share / 2,
                    y,
                    f"{verdict}\n{share:.0%}",
                    ha="center",
                    va="center",
                    fontsize=6.5,
                    linespacing=1.0,
                    color="white" if verdict != "partial" else INK,
                )
            left += share
    shares.set_yticks(range(len(mode_list)), [MODE_NAMES[m] for m in reversed(mode_list)])
    shares.set_xlim(0, 1)
    shares.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _p: f"{v:.0%}"))
    shares.tick_params(axis="y", length=0)
    shares.grid(False)
    shares.spines["left"].set_visible(False)
    shares.set_xlabel("Share of judge sessions")
    shares.set_title("Judge verdicts")
    # Segments too narrow for an inline label still need one.
    shares.legend(
        handles=[plt.Rectangle((0, 0), 1, 1, color=VERDICT_COLORS[v], label=v) for v in VERDICTS],
        loc="lower right",
        bbox_to_anchor=(1.0, 1.0),
        ncol=len(VERDICTS),
        handlelength=1.0,
        handleheight=0.8,
        handletextpad=0.4,
        columnspacing=1.0,
        borderaxespad=0.2,
    )

    mode_legend(fig, mode_list, loc="lower left", bbox_to_anchor=(0.0, 1.0))
    fig.text(
        0.0,
        0.0,
        "Bars: 95% CI over tasks." + run_note(excluded),
        color=INK_SECONDARY,
        fontsize=6.5,
        va="top",
    )
    fig.tight_layout(w_pad=2.5)
    save(fig, args.out, "judge")


if __name__ == "__main__":
    main()
