# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib>=3.8", "numpy"]
# ///
"""Main-text overview: score versus search-adjusted cost and peak context.

Search-adjusted cost subtracts model-backed web-search charges from modes A and B.
Every task marker and mode summary uses the same adjustment; mode summaries use
median resource metrics and mean scores, with the shared task-bootstrap intervals.
"""

from common import DOUBLE_COLUMN, cli, load_runs, save
from plot_tradeoff import make_tradeoff


def main() -> None:
    args = cli(__doc__.splitlines()[0])
    runs, _ = load_runs(args.package)
    fig = make_tradeoff(
        runs, ["cost_excl_web_search_usd", "peak_context"],
        figsize=(DOUBLE_COLUMN, 2.7),
    )
    save(fig, args.out, "benchmark_summary")


if __name__ == "__main__":
    main()
