# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib>=3.8", "numpy"]
# ///
"""All benchmark figures: overview, per_task, judge and tradeoff SVGs."""

from __future__ import annotations

import sys

import plot_judge
import plot_overview
import plot_per_task
import plot_tradeoff

if __name__ == "__main__":
    for module in (plot_overview, plot_per_task, plot_judge, plot_tradeoff):
        module.main()  # each parses the same sys.argv
    sys.exit(0)
