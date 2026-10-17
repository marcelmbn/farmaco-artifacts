# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib>=3.8", "numpy"]
# ///
"""Per-mode summary of analysis/runs.csv: writes analysis/summary.csv and prints it.

One row per mode and metric: mean and median over runs, each with a 95% CI from 5,000 bootstrap
resamples of tasks (the runs of one task are not independent), plus pass/partial/fail counts over
judge sessions. Same statistics as the figures (common.task_bootstrap_ci).
"""

from __future__ import annotations

import csv
import sys
from collections import Counter

import numpy as np

from common import cli, load_runs, modes, task_bootstrap_ci

METRICS = [
    "score",
    "task_completion",
    "scientific_correctness",
    "evidence_consistency",
    "latency_s",
    "latency_adjusted_s",
    "cost_usd",
    "cost_excl_web_search_usd",
    "tokens",
    "peak_context",
]

if __name__ == "__main__":
    args = cli(__doc__.splitlines()[0])
    with (args.package / "analysis" / "runs.csv").open() as stream:
        rows = [
            {k: (float(v) if k in METRICS and v != "" else v) for k, v in r.items()}
            for r in csv.DictReader(stream)
        ]
    runs, _ = load_runs(args.package)
    out = []
    for mode in modes(runs):
        mode_rows = [r for r in rows if r["mode"] == mode]
        verdicts = Counter(v for r in mode_rows for v in r["verdicts"].split("/") if v)
        for metric in METRICS:
            values = [{"task": r["task"], metric: r[metric] if r[metric] != "" else None} for r in mode_rows]
            mean, mean_lo, mean_hi = task_bootstrap_ci(values, metric, np.mean)
            median, median_lo, median_hi = task_bootstrap_ci(values, metric, np.median)
            out.append({
                "mode": mode,
                "metric": metric,
                "runs": sum(v[metric] is not None for v in values),
                "mean": round(mean, 4),
                "mean_ci_low": round(mean_lo, 4),
                "mean_ci_high": round(mean_hi, 4),
                "median": round(median, 4),
                "median_ci_low": round(median_lo, 4),
                "median_ci_high": round(median_hi, 4),
                "pass": verdicts["pass"],
                "partial": verdicts["partial"],
                "fail": verdicts["fail"],
            })  # fmt: skip
    with (args.package / "analysis" / "summary.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(out[0]))
        writer.writeheader()
        writer.writerows(out)
    writer = csv.DictWriter(sys.stdout, fieldnames=list(out[0]))
    writer.writeheader()
    writer.writerows(out)
