#!/usr/bin/env python3
"""Rebuild the normalized STK17B analysis tables and re-derive every reported number.

Standard library only. Reads ../data/modeA/farmaco.db, ../data/modeB/*.json and the
two execution logs in ../log/, writes ../analysis/*.csv, and prints each recomputed
quantity next to the value the agent reported in ../log/mode{A,B}/final_response.md.
Any mismatch is printed as "MISMATCH".
"""

from __future__ import annotations

import collections
import csv
import json
import re
import sqlite3
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "modeA" / "farmaco.db"
MODEB_WORKSPACE = ROOT / "data" / "modeB"
LOG = ROOT / "log"
OUT = ROOT / "analysis"

# Run ids in data/modeA/farmaco.db, keyed by what they computed.
RUN_CSV_IMPORT, RUN_FASTA, RUN_PDB, RUN_BOLTZ2, RUN_CONVERT, RUN_PLIP = 1, 2, 3, 4, 5, 6

BOLTZ_METRICS = [
    "predicted_pic50",
    "binding_affinity",
    "binding_probability",
    "confidence",
    "ptm",
    "iptm",
    "ligand_iptm",
    "protein_iptm",
    "complex_plddt",
    "complex_iplddt",
    "complex_pde",
    "complex_ipde",
]
INTERACTION_FIELDS = [
    "mode",
    "pose_rank",
    "smiles",
    "interaction_type",
    "residue_number",
    "residue_type",
    "residue_chain",
    "sidechain",
    "distance",
    "donor_angle",
    "protein_is_donor",
]
failures: list[str] = []


def check(label: str, got, expected, tol: float = 1e-6) -> None:
    ok = abs(got - expected) <= tol if isinstance(expected, float) else got == expected
    shown = f"{got!r} (expected {expected!r})"
    print(f"{'ok      ' if ok else 'MISMATCH'} {label}: {shown if len(shown) < 200 else 'see analysis/'}")
    if not ok:
        failures.append(label)


def ts(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def events(mode: str) -> list[dict]:
    history = json.loads((LOG / mode / "history.json").read_text())
    return history["turns"][0]["events"]


# --------------------------------------------------------------------------
# Mode A: everything is in the database the run left behind.
# --------------------------------------------------------------------------
def mode_a_ranking(db: sqlite3.Connection) -> list[dict]:
    rows: dict[int, dict] = {}
    for ligand_id, smiles in db.execute("SELECT id, smiles FROM ligand"):
        rows[ligand_id] = {"ligand_id": ligand_id, "smiles": smiles}
    for ligand_id, name, value in db.execute(
        "SELECT ligand_id, metric_name, value_float FROM metric WHERE run_id = ?",
        (RUN_BOLTZ2,),
    ):
        rows[ligand_id][name] = value
    ranked = sorted(rows.values(), key=lambda r: -r["predicted_pic50"])
    for rank, row in enumerate(ranked, 1):
        row["rank"] = rank
    return ranked


def mode_a_interactions(db: sqlite3.Connection, ranked: list[dict]) -> list[dict]:
    # Structure -> ligand, through the mmCIF pose the PLIP input was converted from.
    ligand_of = dict(db.execute("SELECT id, ligand_id FROM structure WHERE source_run_id = ?", (RUN_BOLTZ2,)))
    for sid, parent in db.execute(
        "SELECT id, parent_structure_id FROM structure WHERE source_run_id = ?", (RUN_CONVERT,)
    ):
        ligand_of[sid] = ligand_of[parent]
    rank_of = {row["ligand_id"]: row["rank"] for row in ranked}
    smiles_of = {row["ligand_id"]: row["smiles"] for row in ranked}

    out = []
    for (payload,) in db.execute("SELECT data FROM result WHERE run_id = ?", (RUN_PLIP,)):
        result = json.loads(payload)
        ligand_id = ligand_of[result["source_structure_id"]]
        for interaction in result["interactions"]:
            out.append({
                "mode": "A",
                "pose_rank": rank_of[ligand_id],
                "smiles": smiles_of[ligand_id],
                "interaction_type": interaction["interaction_type"],
                "residue_number": interaction["RESNR"],
                "residue_type": interaction["RESTYPE"],
                "residue_chain": interaction["RESCHAIN"],
                "sidechain": interaction.get("SIDECHAIN", ""),
                "distance": interaction.get("DIST_D-A") or interaction.get("DIST", ""),
                "donor_angle": interaction.get("DON_ANGLE", ""),
                "protein_is_donor": interaction.get("PROTISDON", ""),
            })
    return sorted(out, key=lambda r: (r["pose_rank"], r["interaction_type"], r["residue_number"]))


# --------------------------------------------------------------------------
# Mode B: no database, so the per-call JSON payloads in the log are the record.
# --------------------------------------------------------------------------
def mode_b_attempts() -> list[dict]:
    calls = {
        c["tool_call_id"]: c["tool_args"] for c in json.loads((LOG / "modeB" / "tool_calls.json").read_text())
    }
    attempts = []
    for event in events("modeB"):
        if event.get("event_type") != "tool_result" or event.get("tool_name") != "raw_boltz2_predict":
            continue
        payload = json.loads(event["content"])
        args = calls.get(event.get("tool_call_id"), {})
        row = {
            "call_completed_at": event["created_at"],
            "smiles": payload.get("ligand_smiles") or args.get("ligand_smiles", ""),
            "ok": payload["ok"],
            "error_message": payload.get("error_message") or "",
            "output_json": payload.get("output_json_path", ""),
            "structure": (payload.get("structure_paths") or [""])[0],
        }
        row.update({m: payload.get(m, "") for m in BOLTZ_METRICS})
        attempts.append(row)
    # The successful calls carry no SMILES in their payload; recover it from the
    # workspace JSON the tool wrote next to the pose.
    for row in attempts:
        if row["ok"] and not row["smiles"] and row["output_json"]:
            row["smiles"] = json.loads((MODEB_WORKSPACE / row["output_json"]).read_text())["payload"][
                "ligands"
            ][0]["smiles"]
    ranked = sorted([r for r in attempts if r["ok"]], key=lambda r: -r["predicted_pic50"])
    for rank, row in enumerate(ranked, 1):
        row["rank"] = rank
    for row in attempts:
        row.setdefault("rank", "")
    return attempts


def mode_b_interactions(attempts: list[dict]) -> list[dict]:
    pose_of = {row["structure"]: (row["rank"], row["smiles"]) for row in attempts if row["ok"]}
    # PLIP ran on PDB files that beem_convert wrote from those mmCIF poses, under
    # unrelated names; the conversion results carry the only mapping between them.
    for event in events("modeB"):
        if event.get("event_type") != "tool_result" or event.get("tool_name") != "raw_beem_convert":
            continue
        result = json.loads(event["content"])
        if result["ok"]:
            for pdb_path in result["pdb_structure_paths"]:
                pose_of[pdb_path] = pose_of[result["mmcif_path"]]

    out = []
    for event in events("modeB"):
        if event.get("event_type") != "tool_result" or event.get("tool_name") != "raw_plip_analyze":
            continue
        result = json.loads(event["content"])
        if not result["ok"]:
            continue
        rank, smiles = pose_of[result["pdb_path"]]
        for interaction in result["interactions"]:
            out.append({
                "mode": "B",
                "pose_rank": rank,
                "smiles": smiles,
                "interaction_type": interaction["interaction_type"],
                "residue_number": interaction["RESNR"],
                "residue_type": interaction["RESTYPE"],
                "residue_chain": interaction["RESCHAIN"],
                "sidechain": interaction.get("SIDECHAIN", ""),
                "distance": interaction.get("DIST_D-A") or interaction.get("DIST", ""),
                "donor_angle": interaction.get("DON_ANGLE", ""),
                "protein_is_donor": interaction.get("PROTISDON", ""),
            })
    return out


# --------------------------------------------------------------------------
def boltz2_step_seconds(mode: str, matches) -> float:
    """Wall clock from the agent issuing the Boltz-2 tool call to its result arriving."""
    ev = events(mode)
    call = next(e for e in ev if e.get("event_type") == "tool_call" and matches(e))
    result = next(
        e for e in ev if e.get("event_type") == "tool_result" and ts(e["created_at"]) > ts(call["created_at"])
    )
    return (ts(result["created_at"]) - ts(call["created_at"])).total_seconds()


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {path.relative_to(ROOT)} ({len(rows)} rows)")


def main() -> int:
    OUT.mkdir(exist_ok=True)
    db = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)

    ranked = mode_a_ranking(db)
    write_csv(OUT / "boltz2_ranking_modeA.csv", ["rank", "ligand_id", "smiles", *BOLTZ_METRICS], ranked)
    interactions_a = mode_a_interactions(db, ranked)
    write_csv(OUT / "plip_interactions_modeA.csv", INTERACTION_FIELDS, interactions_a)

    attempts = mode_b_attempts()
    write_csv(
        OUT / "boltz2_attempts_modeB.csv",
        ["rank", "call_completed_at", "smiles", "ok", "error_message", *BOLTZ_METRICS, "structure"],
        attempts,
    )
    interactions_b = mode_b_interactions(attempts)
    write_csv(OUT / "plip_interactions_modeB.csv", INTERACTION_FIELDS, interactions_b)

    # --- head-to-head summary -------------------------------------------------
    summary = {}
    for mode in ("modeA", "modeB"):
        s = json.loads((LOG / mode / "summary.json").read_text())
        tool_calls = json.loads((LOG / mode / "tool_calls.json").read_text())
        summary[mode] = {
            "mode": s["mode"],
            "run_started": s.get("run_dir", "").split("/")[-2:],
            "latency_seconds": s["latency_seconds"],
            "total_cost_usd": s["total_cost_usd"],
            "total_tokens": s["total_tokens"],
            "llm_calls": json.loads((LOG / mode / "costs.json").read_text())["unified"]["llm_call_count"],
            "tool_calls": len(tool_calls),
        }
    boltz_ok_a = sum(1 for _ in ranked)
    boltz_ok_b = sum(1 for row in attempts if row["ok"])
    rate_limited_b = sum(1 for row in attempts if "429" in row["error_message"])
    boltz_seconds_a = boltz2_step_seconds(
        "modeA",
        lambda e: (
            e.get("tool_name") == "db_run_workflow"
            and json.loads(e["tool_args"]).get("tool_name") == "boltz2_predict"
        ),
    )

    rows = [
        {
            "quantity": "ligands requested",
            "modeA": 256,
            "modeB": 256,
        },
        {"quantity": "Boltz-2 predictions completed", "modeA": boltz_ok_a, "modeB": boltz_ok_b},
        {"quantity": "Boltz-2 calls rate-limited (HTTP 429)", "modeA": 0, "modeB": rate_limited_b},
        {"quantity": "MSA searches issued", "modeA": 1, "modeB": len(attempts)},
        {
            "quantity": "Boltz-2 step wall clock (s)",
            "modeA": round(boltz_seconds_a, 1),
            "modeB": "n/a (aborted)",
        },
        {
            "quantity": "seconds per completed prediction",
            "modeA": round(boltz_seconds_a / boltz_ok_a, 1),
            "modeB": "n/a",
        },
        {
            "quantity": "turn wall clock (s)",
            "modeA": summary["modeA"]["latency_seconds"],
            "modeB": summary["modeB"]["latency_seconds"],
        },
        {
            "quantity": "LLM calls",
            "modeA": summary["modeA"]["llm_calls"],
            "modeB": summary["modeB"]["llm_calls"],
        },
        {
            "quantity": "tool calls",
            "modeA": summary["modeA"]["tool_calls"],
            "modeB": summary["modeB"]["tool_calls"],
        },
        {
            "quantity": "tokens",
            "modeA": summary["modeA"]["total_tokens"],
            "modeB": summary["modeB"]["total_tokens"],
        },
        {
            "quantity": "cost (USD)",
            "modeA": summary["modeA"]["total_cost_usd"],
            "modeB": summary["modeB"]["total_cost_usd"],
        },
        {"quantity": "ligands in delivered ranking", "modeA": len(ranked), "modeB": boltz_ok_b},
        {
            "quantity": "poses interaction-profiled",
            "modeA": len({r["pose_rank"] for r in interactions_a}),
            "modeB": len({r["pose_rank"] for r in interactions_b}),
        },
    ]
    write_csv(OUT / "mode_comparison.csv", ["quantity", "modeA", "modeB"], rows)

    # --- checks against what the agent reported ------------------------------
    print()
    check("mode A predictions completed", boltz_ok_a, 256)
    check("mode A ligands imported", db.execute("SELECT COUNT(*) FROM ligand").fetchone()[0], 256)
    check("mode A unique MSA alignments cached", db.execute("SELECT COUNT(*) FROM msacache").fetchone()[0], 1)
    check(
        "mode A results reporting an MSA hit",
        sum(
            json.loads(d)["msa_status"] == "hit"
            for (d,) in db.execute("SELECT data FROM result WHERE run_id = ?", (RUN_BOLTZ2,))
        ),
        256,
    )
    reported_a = re.findall(
        r"^(\d+),(\S+),([\d.]+),(-?[\d.]+),([\d.]+)$",
        (LOG / "modeA" / "final_response.md").read_text(),
        re.MULTILINE,
    )
    check("mode A reported table rows", len(reported_a), 256)
    # Ranks are compared tie-tolerantly: 156 of the 256 predicted pIC50 values are
    # shared by at least one other ligand, so the order within a tie is arbitrary.
    pic50_of = {row["smiles"]: row["predicted_pic50"] for row in ranked}
    check(
        "mode A reported pIC50 sequence is the sorted database sequence",
        [float(r[2]) for r in reported_a],
        [round(row["predicted_pic50"], 3) for row in ranked],
    )
    # Two of the 256 SMILES strings were mis-transcribed when the model rendered the
    # table into its answer; both have mismatched ring-closure digits and parse to
    # nothing. Their metrics are correct, and data/modeA/farmaco.db is authoritative.
    unknown = [r[1] for r in reported_a if r[1] not in pic50_of]
    check(
        "mode A reported SMILES that are not in the database",
        unknown,
        [
            "COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1ccc3nc(N)sc3c1",
            "Nc1nc2ccc(CNc3ccc3[nH]c(CO)nc3c2)cc2s1",
        ],
    )
    check(
        "mode A reported pIC50 values that disagree with the database",
        [r[1] for r in reported_a if r[1] in pic50_of and abs(pic50_of[r[1]] - float(r[2])) > 5e-4],
        [],
    )

    check("mode B predictions completed", boltz_ok_b, 6)
    check("mode B calls rate-limited", rate_limited_b, 6)
    check("mode B poses profiled with PLIP", len({r["pose_rank"] for r in interactions_b}), 5)
    top_b = [row["smiles"] for row in sorted((r for r in attempts if r["ok"]), key=lambda r: r["rank"])]
    check("mode B top-ranked ligand", top_b[0], "COc1cc(N2CCN(C(C)=O)CC2)ccc1NCc1c[nH]nc1-c1ccccc1")
    check(
        "mode B best ligand is mode A rank 58",
        next(r["rank"] for r in ranked if r["smiles"] == top_b[0]),
        58,
    )
    hinge = collections.Counter(
        r["pose_rank"]
        for r in interactions_a
        if r["interaction_type"] == "hbond" and r["residue_number"] in (109, 111)
    )
    check("mode A top-five poses with a hinge backbone H-bond", len(hinge), 5)

    print()
    print("FAILURES:", ", ".join(failures) if failures else "none")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
