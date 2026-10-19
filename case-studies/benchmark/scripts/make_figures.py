# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib>=3.8", "numpy"]
# ///
"""Benchmark SVGs: four appendix figures and the focused main-text summary."""

from __future__ import annotations

import sys

import plot_benchmark_summary
import plot_judge
import plot_overview
import plot_per_task
import plot_tradeoff

if __name__ == "__main__":
    for module in (plot_overview, plot_per_task, plot_judge, plot_tradeoff, plot_benchmark_summary):
        module.main()  # each parses the same sys.argv
    sys.exit(0)
