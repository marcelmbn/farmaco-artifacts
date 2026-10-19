# Benchmark figure caption notes

Explanatory text removed from the SVG canvases is collected below for use in
manuscript captions.

## Shared conventions

The three modes are **Fármaco** (A), **plain tool calls** (B), and **Codex** (C).
The dataset contains 22 tasks with three runs per task and mode: 66 runs per mode,
198 runs overall, and 594 judge sessions (three per run; 198 per mode).
Circles, squares, and triangles identify the modes, respectively. The palette
uses the manuscript's AmpC/PGK2 teal (`#27866f`) and amber (`#d18b26`),
and TBXT purple (`#7b5aa6`) to give the modes distinct hues. Verdicts use teal for
pass, PGK2 amber (`#d18b26`) for partial, and AmpC muted red (`#a54b4b`) for fail.
Where markers overlap, Fármaco appears in front of plain tool calls, which
appears in front of Codex.

Scores are on a 0–10 scale. Confidence intervals are 95% intervals from 5,000
bootstrap resamples of whole tasks, keeping the runs within each sampled task
together. Latency, cost, and peak-context axes use logarithmic scales.

Latency uses the stall-adjusted measurements for modes A and B, with approximately
300-second model-call stalls removed, and black-box service latency for mode C. This is
the adjustment previously noted inside the overview as “stalls removed”.

## overview.svg

Dots: runs. Bar: 95% CI over tasks. Marker: mean (score) or median.

Each panel compares one metric across modes. Filled summary markers show the
mean judge score or median latency, cost, or peak context. The latency panel
shows only the timings used in the analysis, without the unadjusted overlays.

## per_task.svg

Mean score or median per task over its runs.

Each row is a scientific task; markers show each mode's mean judge score or
median latency, cost, or peak context across that task's runs. Grey lines span
the modes' values for that task. The task names are based on the scientific
questions in the original `ElAgenteFarmaco/prompts/easy/<task>/prompt.md` files.
Proper names, target symbols, and scientific abbreviations retain their standard
capitalization (AmpC, KpThiL, PGK2, STK17B, TBXT, TYK2, ADMET, and 3D).

## judge.svg

Bars: 95% CI over tasks.

The left panel shows mean sub-scores across runs, using each run's median
sub-score over its judge sessions. The right panel shows pass, partial, and fail
shares across all successful judge sessions; percentages are rounded.

## tradeoff.svg

Small: tasks. Large: mode mean score and median metric; lines: 95% CI over tasks.

Small markers show the mean judge score and median latency, cost, or peak context
across the runs of one task and mode. Large markers show the mode-wide mean
score and median metric; horizontal and vertical lines show their respective
confidence intervals over tasks.

## benchmark_summary.svg

Main-text comparison of score versus search-adjusted cost and peak context.
Small markers show each task's mean score and median resource use across three
runs. Large markers show the mode-wide mean score and median resource use across
66 runs, with 95% task-bootstrap confidence intervals on both axes.

Search-adjusted cost subtracts the model-call charges of the web-search tool from
modes A and B. Mode C's recorded cost is used directly. This definition is applied
to every task marker, mode summary, and cost confidence interval. Median costs
are $0.1488315, $0.142322, and $0.296348 for Fármaco, plain tool calls, and Codex,
respectively. The cost axis is explicitly labelled as search-adjusted.

Peak context is the largest input-token count of a model call, including cached
input; the resource axes are logarithmic. Colors, marker shapes, and overlap
order match the appendix figures.

## Regeneration

From the repository root, run:

```sh
uv run case-studies/benchmark/scripts/make_figures.py
```

Figure labels, task names, and palette are defined in
`case-studies/benchmark/scripts/common.py`. These caption notes are maintained
alongside the five SVGs.
