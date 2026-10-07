"""Summarize the three repeated runs per architecture in repeats/. Standard library only.

For every run under repeats/rep<N>/<run>/ this reads the delivered ranking table, the cost
record, and the blinded judge verdict, checks the table (complete, correctly named, combined =
shape + color or, as some Codex runs defined it, their mean; sorted), and scores it against analysis/reference_ranking.csv. It writes
analysis/repeated_runs.csv (one row per run) and analysis/repeated_runs_summary.csv (mean, sample
standard deviation, and coefficient of variation per architecture), and prints MISMATCH on any
table problem.

Token and cost totals cover every LLM call of a run, priced as in reproduce_paper_numbers.usage.
"""

import csv
import json
import re
import statistics
from pathlib import Path

from reproduce_paper_numbers import RUNS, kendall, spearman, top, usage

ROOT = Path(__file__).resolve().parents[1]
METRICS = [
    "wall_clock_s",
    "total_tokens",
    "cached_input_share",
    "llm_cost_usd",
    "spearman_vs_reference",
    "kendall_vs_reference",
    "top10_overlap_vs_reference",
    "judge_overall",
]


def answer_table(path):
    """{Compound_ID: (name, shape, color, combined)} from the delivered markdown table."""
    rows = {}
    for line in path.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 6 and re.fullmatch(r"DRUG-\d{3}", cells[1]):
            rows[cells[1]] = (cells[2], *map(float, cells[3:]))
    return rows


def main():
    library = {
        r["Compound_ID"]: r["Drug_Name"]
        for r in csv.DictReader(open(ROOT / "input/ligand_library_sample.csv"))
    }
    expected = set(library) - {"DRUG-001"}
    ref = {
        r["Compound_ID"]: float(r["combined_score"])
        for r in csv.DictReader(open(ROOT / "analysis/reference_ranking.csv"))
    }

    rows = []
    for rep in sorted((ROOT / "repeats").glob("rep*")):
        for run, label in RUNS.items():
            log = rep / run / "log"
            answer = answer_table(log / "final_response.md")
            combined = {cid: row[3] for cid, row in answer.items()}
            problems = []
            if set(answer) != expected:
                problems.append(f"table covers {len(answer)} compounds")
            problems += [f"{c} named {r[0]!r}" for c, r in answer.items() if r[0] != library[c]]
            # The prompt leaves the combination open; sum and mean give the same ranking.
            definition = (
                "sum"
                if all(abs(r[1] + r[2] - r[3]) <= 2e-4 for r in answer.values())
                else "mean"
                if all(abs((r[1] + r[2]) / 2 - r[3]) <= 2e-4 for r in answer.values())
                else None
            )
            if definition is None:
                problems.append("combined is neither shape + color nor their mean")
            if list(answer) != sorted(answer, key=lambda c: -combined[c]):
                problems.append("table not sorted by combined score")
            for p in problems:
                print(f"MISMATCH {rep.name}/{run}: {p}")

            totals = usage(json.loads((log / "costs.json").read_text()))
            judgment = json.loads((log / "judgment.json").read_text())
            verdict = judgment["attempts"][0]["judgment"] or {}
            rows.append({
                "repeat": rep.name,
                "configuration": label,
                "run": run,
                "wall_clock_s": json.loads((log / "summary.json").read_text())["latency_seconds"],
                "llm_calls": totals["llm_call_count"],
                "input_tokens": totals["input_tokens"],
                "cached_input_tokens": totals["cache_read_tokens"],
                "cached_input_share": round(totals["cache_read_tokens"] / totals["input_tokens"], 3),
                "total_tokens": totals["total_tokens"],
                "llm_cost_usd": round(totals["cost"], 4),
                "compounds_ranked": len(answer),
                "combined_definition": definition,
                "top_ranked": answer[next(iter(answer))][0],
                "fidelity_issues": len(problems),
                "spearman_vs_reference": round(spearman(combined, ref), 3),
                "kendall_vs_reference": round(kendall(combined, ref), 3),
                "top10_overlap_vs_reference": len(top(combined, 10) & top(ref, 10)),
                "top1_matches_reference": top(combined, 1) == top(ref, 1),
                "judge_overall": judgment["overall_median"],
                "judge_verdict": verdict.get("verdict"),
            })

    summary = []
    for run, label in RUNS.items():
        group = [r for r in rows if r["run"] == run]
        entry = {"configuration": label, "run": run, "runs": len(group)}
        for metric in METRICS:
            values = [r[metric] for r in group]
            mean, sd = statistics.fmean(values), statistics.stdev(values)
            entry[f"{metric}_mean"] = round(mean, 4)
            entry[f"{metric}_sd"] = round(sd, 4)
            entry[f"{metric}_cv"] = round(sd / mean, 3) if mean else None
        entry["judge_verdicts"] = "/".join(r["judge_verdict"] for r in group)
        entry["top1_matches_reference"] = sum(r["top1_matches_reference"] for r in group)
        summary.append(entry)

    for name, table in (("repeated_runs", rows), ("repeated_runs_summary", summary)):
        with open(ROOT / f"analysis/{name}.csv", "w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(table[0]))
            writer.writeheader()
            writer.writerows(table)
    for entry in summary:
        print(json.dumps(entry, ensure_ascii=False))


if __name__ == "__main__":
    main()
