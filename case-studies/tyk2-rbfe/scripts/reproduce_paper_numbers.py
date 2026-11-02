"""Rebuild analysis/ and re-derive every number reported for the TYK2 RBFE case study.

Standard library only. Run from anywhere:

    python3 case-studies/tyk2-rbfe/scripts/reproduce_paper_numbers.py

Reads data/{pair,network}/farmaco.db, log/{pair,network}/*.json and
input/reference/*.yml, rewrites analysis/*.csv, and prints MISMATCH for any
reported value that the raw records do not reproduce.
"""

from __future__ import annotations

import csv
import json
import math
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANALYSIS = ROOT / "analysis"
RT = 1.98720425864083e-3 * 298.15  # kcal/mol at 298.15 K
FAILURES: list[str] = []


def check(label: str, value: float, reported: float, tol: float = 0.005) -> None:
    status = "ok" if abs(value - reported) <= tol else "MISMATCH"
    if status != "ok":
        FAILURES.append(label)
    print(f"{status:8s} {label}: {value:.3f} (reported {reported})")


def write_csv(name: str, rows: list[dict]) -> None:
    ANALYSIS.mkdir(exist_ok=True)
    with open(ANALYSIS / name, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


# Experimental Ki from the benchmark metadata (not shown to the agent). ponytail: regex
# parser for this one file's fixed layout; switch to PyYAML if the layout changes.
def load_experimental() -> dict[str, dict]:
    text = (ROOT / "input/reference/tyk2_ligands.yml").read_text()
    out = {}
    for block in re.split(r"\n(?=lig_)", text):
        name = block.split(":", 1)[0].strip()
        field = lambda k: re.search(rf"\n\s+{k}: (.+)", block).group(1).strip()  # noqa: E731
        scale = {"uM": 1e-6, "nM": 1e-9}[field("unit")]
        out[name] = {
            "ki_M": float(field("value")) * scale,
            "ki_err_M": float(field("error")) * scale,
            "doi": field("doi"),
        }
    return out


def exp_ddg(exp: dict, a: str, b: str) -> tuple[float, float]:
    """ΔΔG(A→B) = RT ln(Ki_B / Ki_A); errors propagated from the reported Ki errors."""
    ea, eb = exp[a], exp[b]
    ddg = RT * math.log(eb["ki_M"] / ea["ki_M"])
    err = RT * math.hypot(ea["ki_err_M"] / ea["ki_M"], eb["ki_err_M"] / eb["ki_M"])
    return ddg, err


def rbfe_rows(db: Path, exp: dict) -> list[dict]:
    con = sqlite3.connect(db)
    names = dict(con.execute("SELECT id, name FROM ligand"))
    rows = []
    for job_id, remote, status, err, ctx, eff, result_id in con.execute(
        "SELECT id, remote_job_id, status, error_message, input_context, effective_input, "
        "result_id FROM opaljob ORDER BY id"
    ):
        ctx, eff = json.loads(ctx), json.loads(eff)
        a, b = names[ctx["reference_ligand_id"]], names[ctx["candidate_ligand_id"]]
        data = {}
        if status == "completed":
            (raw,) = con.execute("SELECT data FROM result WHERE id = ?", (result_id,)).fetchone()
            data = json.loads(raw)
        e, e_err = exp_ddg(exp, a, b)
        calc = data.get("ddg_binding")
        rows.append(
            {
                "opal_job_id": job_id,
                "remote_job_id": remote,
                "ligand_a": a,
                "ligand_b": b,
                "status": status,
                "equil_length_ns": eff["equil_length"],
                "prod_length_ns": eff["prod_length"],
                "protocol_repeats": eff["protocol_repeats"],
                "ph": eff["ph"],
                "ddg_calc_kcal_mol": "" if calc is None else round(calc, 3),
                "ddg_calc_uncertainty_kcal_mol": ""
                if data.get("uncertainty") is None
                else round(data["uncertainty"], 3),
                "ddg_exp_kcal_mol": round(e, 3),
                "ddg_exp_err_kcal_mol": round(e_err, 3),
                "signed_error_kcal_mol": "" if calc is None else round(calc - e, 3),
                "sign_agrees": "" if calc is None else (calc > 0) == (e > 0),
                "error_message": err or "",
            }
        )
    return rows


exp = load_experimental()

# --- Pair: lig_jmc_23 -> lig_jmc_27 plus DiffDock and Boltz-2 follow-up -------------
pair = rbfe_rows(ROOT / "data/pair/farmaco.db", exp)
write_csv("pair_rbfe.csv", pair)
(p,) = pair
check("pair RBFE ddG jmc_23->jmc_27 (kcal/mol)", p["ddg_calc_kcal_mol"], -0.278)
check("pair experimental ddG jmc_23->jmc_27 (kcal/mol)", p["ddg_exp_kcal_mol"], 0.42, 0.01)

con = sqlite3.connect(ROOT / "data/pair/farmaco.db")
metrics = {
    (lig, name): val
    for lig, name, val in con.execute(
        "SELECT l.name, m.metric_name, m.value_float FROM metric m "
        "JOIN ligand l ON l.id = m.ligand_id"
    )
}
# The archived predicted_pic50 metric copies the NIM affinity_pic50 score,
# which is 1.364 * pIC50. Derive conventional pIC50 from the raw prediction;
# keep the archived database and service responses unchanged.
pic50 = {
    lig: 6.0 - metrics[(lig, "binding_affinity")]
    for lig in ("lig_jmc_23", "lig_jmc_27")
}
comparison = []
for method, metric, higher_is_better in [
    ("DiffDock", "best_position_confidence", True),
    ("Boltz-2", "predicted_pic50", True),
    ("Boltz-2", "binding_probability", True),
    ("Boltz-2", "binding_affinity", False),
]:
    v23, v27 = (
        pic50[lig] if metric == "predicted_pic50" else metrics[(lig, metric)]
        for lig in ("lig_jmc_23", "lig_jmc_27")
    )
    favors = "lig_jmc_27" if (v27 > v23) == higher_is_better else "lig_jmc_23"
    comparison.append(
        {"method": method, "metric": metric, "lig_jmc_23": v23, "lig_jmc_27": v27, "favors": favors}
    )
comparison.append(
    {
        "method": "RBFE (Opal)",
        "metric": "ddg_binding_kcal_mol (27 - 23)",
        "lig_jmc_23": 0.0,
        "lig_jmc_27": p["ddg_calc_kcal_mol"],
        "favors": "lig_jmc_27" if p["ddg_calc_kcal_mol"] < 0 else "lig_jmc_23",
    }
)
comparison.append(
    {
        "method": "Experiment (Ki)",
        "metric": "Ki_nM",
        "lig_jmc_23": exp["lig_jmc_23"]["ki_M"] * 1e9,
        "lig_jmc_27": exp["lig_jmc_27"]["ki_M"] * 1e9,
        "favors": "lig_jmc_23",
    }
)
write_csv("pair_method_comparison.csv", comparison)
check("DiffDock confidence jmc_23", metrics[("lig_jmc_23", "best_position_confidence")], 0.305)
check("DiffDock confidence jmc_27", metrics[("lig_jmc_27", "best_position_confidence")], 0.492)
check("Boltz-2 pIC50 jmc_23", pic50["lig_jmc_23"], 6.797)
check("Boltz-2 pIC50 jmc_27", pic50["lig_jmc_27"], 6.613)
d_pic50 = pic50["lig_jmc_23"] - pic50["lig_jmc_27"]
check("Boltz-2 energy-equivalent ddG 23->27 (kcal/mol)", RT * math.log(10) * d_pic50, 0.25, 0.01)

# --- Network: six-edge star around lig_ejm_42 ---------------------------------------
star = rbfe_rows(ROOT / "data/network/farmaco.db", exp)
write_csv("network_star_rbfe_vs_experiment.csv", star)
done = [r for r in star if r["status"] == "completed"]
errs = [r["signed_error_kcal_mol"] for r in done]
mue = sum(abs(x) for x in errs) / len(errs)
rmse = math.sqrt(sum(x * x for x in errs) / len(errs))
print(f"         star: {len(done)}/{len(star)} completed; failed: "
      + ", ".join(f"{r['ligand_a']}->{r['ligand_b']}" for r in star if r["status"] != "completed"))
check("star MUE vs experiment (kcal/mol)", mue, 1.12, 0.01)
check("star RMSE vs experiment (kcal/mol)", rmse, 1.39, 0.01)
check("star edges with correct sign", sum(r["sign_agrees"] for r in done), 4, 0)
within = sum(
    abs(r["signed_error_kcal_mol"]) <= 2 * r["ddg_calc_uncertainty_kcal_mol"] for r in done
)
check("star edges within 2x reported uncertainty of experiment", within, 4, 0)

# Agent-proposed network (turn 1 of the network chat) against the reference LOMAP
# network shipped with the benchmark, which was withheld from the agent.
history = json.loads((ROOT / "log/network/history.json").read_text())
proposal_text = next(
    e["content"]
    for e in history["turns"][0]["events"]
    if e["event_type"] == "tool_result" and "INITIAL\n" in str(e["content"])
)
proposed: dict[frozenset, str] = {}
stage = None
for line in proposal_text.splitlines():
    if line in ("INITIAL", "ADD"):
        stage = {"INITIAL": "initial", "ADD": "optional"}[line]
    elif stage and line.startswith("lig_"):
        a, b = line.split()[:2]
        proposed[frozenset((a, b))] = stage
ref_text = (ROOT / "input/reference/tyk2_rbfe_edges.yml").read_text()
reference = {
    frozenset(m)
    for m in re.findall(r"ligand_a: (\S+)\s+ligand_b: (\S+)", ref_text)
}
edge_rows = [
    {
        "ligand_a": sorted(k)[0],
        "ligand_b": sorted(k)[1],
        "agent_stage": proposed.get(k, ""),
        "in_reference_lomap_network": k in reference,
        "submitted_in_star": any({r["ligand_a"], r["ligand_b"]} == set(k) for r in star),
    }
    for k in sorted(set(proposed) | reference, key=lambda s: sorted(s))
]
write_csv("network_edges_agent_vs_reference.csv", edge_rows)
n_init = sum(v == "initial" for v in proposed.values())
n_opt = sum(v == "optional" for v in proposed.values())
check("agent initial edges", n_init, 12, 0)
check("agent optional edges", n_opt, 7, 0)
check("reference LOMAP edges", len(reference), 18, 0)
shared_init = sum(proposed.get(k) == "initial" for k in reference)
shared_opt = sum(proposed.get(k) == "optional" for k in reference)
check("initial agent edges also in reference", shared_init, 6, 0)
check("optional agent edges also in reference", shared_opt, 3, 0)

# --- LLM accounting per turn --------------------------------------------------------
cost_rows = []
for chat in ("pair", "network"):
    costs = json.loads((ROOT / f"log/{chat}/costs_all_turns.json").read_text())
    turns = json.loads((ROOT / f"log/{chat}/history.json").read_text())["turns"]
    prompts = [next(e["content"] for e in t["events"] if e["event_type"] == "human") for t in turns]
    for t, prompt in zip(costs["turns"], prompts):
        u = t["unified"]
        cost_rows.append(
            {
                "chat": chat,
                "turn": t["turn_index"] + 1,
                "prompt": prompt.splitlines()[0][:80],
                "tool_calls": t["tool_calls"],
                "llm_calls": u["llm_call_count"],
                "input_tokens": u["input_tokens"],
                "cached_input_tokens": u["cache_read_tokens"],
                "output_tokens": u["output_tokens"],
                "total_tokens": u["total_tokens"],
                "llm_cost_usd": round(u["total_cost_usd"], 4),
                "models": ";".join(u["models"]),
            }
        )
    tot = costs["total"]
    print(f"         {chat}: {len(costs['turns'])} turns, {tot['tool_calls']} tool calls, "
          f"{tot['llm_call_count']} LLM calls, {tot['total_tokens']:,} tokens, "
          f"${tot['total_cost_usd']:.2f}")
write_csv("llm_costs_per_turn.csv", cost_rows)

print("\nall reported numbers reproduced" if not FAILURES else f"\n{len(FAILURES)} MISMATCH(ES)")
raise SystemExit(bool(FAILURES))
