"""Reproduce the worked shape-task example from the current benchmark runs.

Reads the archived run accounting and delivered rankings, and compares the latter
with the independent conformer-sampled reference released in case-studies/shape.
Writes analysis/shape_task_runs.csv and analysis/shape_task_summary.csv.
The latency_s output follows analysis/runs.csv's latency_adjusted_s field.
Standard library only; no molecular calculations or external services are run.
"""

from __future__ import annotations

from collections import Counter
import csv
import json
from pathlib import Path
import re
import statistics

ROOT = Path(__file__).resolve().parents[1]
TASK = "molecular_shape_feature_compare"
REFERENCE = ROOT.parent / "shape"
METRICS = (
    "latency_s", "llm_calls", "input_tokens", "cached_input_tokens",
    "cached_input_share", "output_tokens", "total_tokens", "cost_usd",
    "peak_context", "overall_score", "spearman_vs_reference", "top10_overlap",
)


def ranking(path: Path, library: dict) -> tuple[dict[str, float], str]:
    """Validate and read the 49-row ranking in an archived final response."""
    records = []
    for line in path.read_text().splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) == 6 and re.fullmatch(r"DRUG-\d{3}", cells[1]):
            rank, cid, name, shape, color, combined = cells
            assert name == library[cid]["Drug_Name"], (path, cid, name)
            records.append((int(rank), cid, float(shape), float(color), float(combined)))
    assert len(records) == 49, (path, "incomplete ranking")
    assert [r[0] for r in records] == list(range(1, 50)), path
    scores = {r[1]: r[4] for r in records}
    assert set(scores) == set(library) - {"DRUG-001"}, path
    assert list(scores.values()) == sorted(scores.values(), reverse=True), path
    if all(abs(shape + color - combined) <= 2e-4 for _, _, shape, color, combined in records):
        definition = "sum"
    elif all(abs((shape + color) / 2 - combined) <= 2e-4 for _, _, shape, color, combined in records):
        definition = "mean"
    else:
        raise ValueError(f"Inconsistent component and combined scores: {path}")
    return scores, definition


def write_csv(name: str, rows: list[dict]) -> None:
    with (ROOT / "analysis" / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    inputs = ROOT / "tasks" / TASK
    for name in ("prompt.md", "ligand_library_sample.csv"):
        assert (inputs / name).read_bytes() == (REFERENCE / "input" / name).read_bytes(), name
    with (inputs / "ligand_library_sample.csv").open() as stream:
        library = {r["Compound_ID"]: r for r in csv.DictReader(stream)}
    with (REFERENCE / "analysis" / "reference_ranking.csv").open() as stream:
        reference_ranks = {r["Compound_ID"]: int(r["rank"]) for r in csv.DictReader(stream)}
    assert set(reference_ranks) == set(library) - {"DRUG-001"}
    reference_top10 = {cid for cid, rank in reference_ranks.items() if rank <= 10}
    with (ROOT / "analysis" / "runs.csv").open() as stream:
        selected = [r for r in csv.DictReader(stream) if r["task"] == TASK]
    assert Counter(r["mode"] for r in selected) == {"A": 3, "B": 3, "C": 3}

    results = []
    for row in selected:
        run = ROOT / "runs" / TASK / row["mode"] / f"run{row['run']}"
        costs = json.loads((run / "costs.json").read_text())["unified"]
        judgments = json.loads((run / "judgment.json").read_text())["sessions"]
        assert len(judgments) == 3 and all(not j["error"] for j in judgments), run
        scores, definition = ranking(run / "final_response.md", library)
        delivered_ranks = {cid: rank for rank, cid in enumerate(scores, 1)}
        n = len(scores)
        rho = 1 - 6 * sum(
            (delivered_ranks[cid] - reference_ranks[cid]) ** 2 for cid in scores
        ) / (n * (n * n - 1))
        verdicts = Counter(j["judgment"]["verdict"] for j in judgments)
        overall = statistics.median(j["judgment"]["overall"] for j in judgments)
        assert overall == float(row["score"]), run
        results.append({
            "mode": row["mode"], "run": int(row["run"]),
            "latency_s": float(row["latency_adjusted_s"]),
            "llm_calls": costs["llm_call_count"],
            "input_tokens": costs["input_tokens"],
            "cached_input_tokens": costs["cache_read_tokens"],
            "cached_input_share": costs["cache_read_tokens"] / costs["input_tokens"],
            "output_tokens": costs["output_tokens"],
            "total_tokens": costs["total_tokens"],
            "cost_usd": float(row["cost_usd"]),
            "peak_context": float(row["peak_context"]),
            "overall_score": overall, "compounds_ranked": n,
            "combined_definition": definition,
            "spearman_vs_reference": rho,
            "top10_overlap": len(set(list(scores)[:10]) & reference_top10),
            "top_ranked": next(iter(scores)),
            "top1_matches_reference": int(reference_ranks[next(iter(scores))] == 1),
            "pass": verdicts["pass"], "partial": verdicts["partial"], "fail": verdicts["fail"],
        })
    summary = []
    for mode in "ABC":
        group = [r for r in results if r["mode"] == mode]
        out = {"mode": mode, "runs": len(group)}
        for metric in METRICS:
            values = [r[metric] for r in group]
            out[f"{metric}_mean"] = round(statistics.mean(values), 6)
            out[f"{metric}_sd"] = round(statistics.stdev(values), 6)
        for verdict in ("pass", "partial", "fail"):
            out[verdict] = sum(r[verdict] for r in group)
        out["top1_matches_reference"] = sum(r["top1_matches_reference"] for r in group)
        summary.append(out)
    write_csv("shape_task_runs.csv", results)
    write_csv("shape_task_summary.csv", summary)
    for row in summary:
        print(json.dumps(row))


if __name__ == "__main__":
    main()
