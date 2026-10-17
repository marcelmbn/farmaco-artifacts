# Benchmark figure caption notes

Explanatory text removed from the SVG canvases is collected below for use in
manuscript captions.

## Shared conventions

The three modes are **Fármaco** (A), **plain tool calls** (B), and **Codex** (C).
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
300-second model-call stalls removed, and measured latency for mode C. This is
the adjustment previously noted inside the overview as “stalls removed”.

## overview.svg

Dots: runs. Bar: 95% CI over tasks. Marker: mean (score) or median. Open marker:
measured latency.

Each panel compares one metric across modes. Filled summary markers show the
mean judge score or median latency, cost, or peak context. Open markers in the
latency panel show the median measured latency where it differs from the
adjusted median by more than one second.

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

## Regeneration

From the repository root, run:

```sh
uv run case-studies/benchmark/scripts/make_figures.py
```

Figure labels, task names, and palette are defined in
`case-studies/benchmark/scripts/common.py`. These caption notes are maintained
alongside the four SVGs.
