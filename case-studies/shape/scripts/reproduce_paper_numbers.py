"""Re-derive every number reported for the aspirin shape/color comparison. Standard library only.

Reads log/ and data/ for the three runs plus analysis/reference_ranking.csv (written by
reference_overlay.py), rewrites analysis/mode_comparison.csv and analysis/rankings.csv, and prints
MISMATCH on any disagreement between a delivered answer and the run's persisted results.
"""

import csv
import json
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = {"modeA": "Fármaco database", "modeB": "Plain tool calls", "codex": "Standalone Codex"}
# USD per million tokens for gpt-6-sol (input, cached input, output), from the Codex launcher's
# pricing snapshot.
PRICE = {"input": 2.0, "cache_read": 0.2, "output": 10.0}


def usage(costs):
    """Calls, token counts, and cost over every LLM call of a run.

    Codex runs have one record. Fármaco runs merge LangSmith (the LangChain agent) and Logfire;
    in mode A, Logfire holds the pydantic-ai agents inside db_run_workflow (workflow
    parameterization and subset selection). Logfire's price table has no gpt-6-sol entry and
    records their cost as 0, so they are priced here at the API rates above.
    """
    if "codex" in costs:
        u = costs["codex"]
        return {k: u[k] for k in ("models", "llm_call_count", "input_tokens", "cache_read_tokens",
                                  "output_tokens", "total_tokens")} | {"cost": u["total_cost_usd"]}
    u = costs["unified"]
    cost = u["total_cost_usd"]
    logfire = costs.get("logfire") or {}
    if logfire.get("llm_call_count") and not logfire.get("total_cost_usd"):
        cached = logfire.get("cache_read_tokens", 0)
        cost += (
            (logfire["input_tokens"] - cached) * PRICE["input"]
            + cached * PRICE["cache_read"]
            + logfire["output_tokens"] * PRICE["output"]
        ) / 1e6
    return {k: u[k] for k in ("models", "llm_call_count", "input_tokens", "cache_read_tokens",
                              "output_tokens", "total_tokens")} | {"cost": cost}


def answer_table(run):
    """Rows of the markdown table in the delivered answer: {Compound_ID: (name, shape, color, combined)}."""
    rows = {}
    for line in (ROOT / f"log/{run}/final_response.md").read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 6 and re.fullmatch(r"DRUG-\d{3}", cells[1]):
            rows[cells[1]] = (cells[2], *map(float, cells[3:]))
    return rows


def persisted(run):
    """{Compound_ID: combined score} from what the run stored, not from what it said."""
    if run == "modeA":
        db = sqlite3.connect(ROOT / "data/modeA/farmaco.db")
        return dict(
            db.execute(
                "SELECT cid.value_str, MAX(m.value_float) FROM metric m "
                "JOIN metric cid ON cid.ligand_id = m.ligand_id AND cid.metric_name = 'Compound_ID' "
                "WHERE m.metric_name = 'shape_feature_compare_combo_score' GROUP BY cid.value_str"
            )
        )
    if run == "modeB":
        # The raw tool results as returned to the model; the run's CSV was written afterwards by
        # re-typing these scores into a Python call, so it is checked against them separately.
        events = json.loads((ROOT / "log/modeB/history.json").read_text())["turns"][0]["events"]
        probes = {
            e["tool_call_id"]: json.loads(e["tool_args"])["probe_sdf_path"]
            for e in events
            if e.get("event_type") == "tool_call" and e["tool_name"] == "raw_shape_feature_compare"
        }
        scores = {}
        for e in events:
            if e.get("event_type") == "tool_result" and e.get("tool_call_id") in probes:
                match = re.search(r"DRUG-\d{3}", probes[e["tool_call_id"]])
                scores[match.group() if match else "DRUG-023"] = json.loads(e["content"])["combo_score"]  # codeine's raw conformer path has no ID
        written = csv.DictReader(open(ROOT / "data/modeB/aspirin_shape_pharmacophore_ranked.csv"))
        for r in written:
            if abs(float(r["combined_score"]) - scores[r["Compound_ID"]]) > 1e-9:
                print(f"MISMATCH modeB: CSV {r['Compound_ID']} {r['combined_score']} vs tool result {scores[r['Compound_ID']]}")
        return scores
    return {r["Compound_ID"]: float(r["combined score"]) for r in csv.DictReader(open(ROOT / "data/codex/aspirin_shape_color_ranked.csv"))}


def ranks(scores):
    order = sorted(scores, key=lambda k: -scores[k])
    return {k: i + 1 for i, k in enumerate(order)}


def spearman(a, b):
    ra, rb, n = ranks(a), ranks(b), len(a)
    return 1 - 6 * sum((ra[k] - rb[k]) ** 2 for k in a) / (n * (n * n - 1))


def kendall(a, b):
    keys = sorted(a)
    s = sum(
        (1 if (a[i] - a[j]) * (b[i] - b[j]) > 0 else -1)
        for x, i in enumerate(keys)
        for j in keys[x + 1 :]
    )
    return s / (len(keys) * (len(keys) - 1) / 2)


def top(scores, k):
    return set(sorted(scores, key=lambda c: -scores[c])[:k])


def main():
    library = {r["Compound_ID"]: r["Drug_Name"] for r in csv.DictReader(open(ROOT / "input/ligand_library_sample.csv"))}
    expected = set(library) - {"DRUG-001"}
    ref = {r["Compound_ID"]: float(r["combined_score"]) for r in csv.DictReader(open(ROOT / "analysis/reference_ranking.csv"))}
    assert set(ref) == expected

    table, wide = [], {cid: {"Compound_ID": cid, "Drug_Name": library[cid], "reference": ref[cid]} for cid in expected}
    for run, label in RUNS.items():
        meta = json.loads((ROOT / f"log/{run}/metadata.json").read_text())
        costs = json.loads((ROOT / f"log/{run}/costs.json").read_text())
        totals = usage(costs)
        calls = json.loads((ROOT / f"log/{run}/tool_calls.json").read_text())
        answer, stored = answer_table(run), persisted(run)
        combined = {cid: row[3] for cid, row in answer.items()}

        # Fidelity: the delivered table is complete, correctly labelled, internally consistent and
        # identical (to its 4-decimal rounding) to the persisted results.
        problems = []
        if set(answer) != expected:
            problems.append(f"table covers {len(answer)} compounds, missing {sorted(expected - set(answer))}")
        problems += [f"{c} named {r[0]!r}" for c, r in answer.items() if r[0] != library[c]]
        problems += [f"{c} shape+color != combined" for c, r in answer.items() if abs(r[1] + r[2] - r[3]) > 2e-4]
        problems += [f"{c} answer {combined[c]} vs stored {stored[c]:.4f}" for c in answer if abs(combined[c] - stored[c]) > 6e-5]
        if list(answer) != sorted(answer, key=lambda c: -combined[c]):
            problems.append("table not sorted by combined score")
        for p in problems:
            print(f"MISMATCH {run}: {p}")

        deficit = [ref[c] - combined[c] for c in expected]
        table.append({
            "configuration": label,
            "run": run,
            "model": ",".join(totals["models"]),
            "user_turns": 1,
            "wall_clock_s": meta["latency_seconds"],
            "llm_calls": totals["llm_call_count"],
            "tool_calls": len(calls),
            "input_tokens": totals["input_tokens"],
            "cached_input_tokens": totals["cache_read_tokens"],
            "output_tokens": totals["output_tokens"],
            "total_tokens": totals["total_tokens"],
            "llm_cost_usd": round(totals["cost"], 4),
            "compounds_ranked": len(answer),
            "fidelity_issues": len(problems),
            "spearman_vs_reference": round(spearman(combined, ref), 3),
            "kendall_vs_reference": round(kendall(combined, ref), 3),
            "top10_overlap_vs_reference": len(top(combined, 10) & top(ref, 10)),
            "top1_matches_reference": top(combined, 1) == top(ref, 1),
            "mean_combined_deficit_vs_reference": round(sum(deficit) / len(deficit), 4),
        })
        for cid in expected:
            wide[cid][run] = combined[cid]

    with open(ROOT / "analysis/mode_comparison.csv", "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(table[0]))
        writer.writeheader()
        writer.writerows(table)
    with open(ROOT / "analysis/rankings.csv", "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["Compound_ID", "Drug_Name", "reference", *RUNS])
        writer.writeheader()
        writer.writerows(sorted(wide.values(), key=lambda r: (-r["reference"], r["Compound_ID"])))
    for row in table:
        print(json.dumps(row, ensure_ascii=False))


if __name__ == "__main__":
    main()
