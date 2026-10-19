#!/usr/bin/env python3
"""Rebuild KpThiL audit tables from the preserved exports, without service calls."""

import csv
import hashlib
import json
import sqlite3
from collections import Counter
from pathlib import Path

from audit_ranking_followup import audit_ranking_followup

ROOT = Path(__file__).resolve().parents[1]


def write_csv(name, rows):
    path = ROOT / "analysis" / name
    fields = list(dict.fromkeys(key for row in rows for key in row))
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def results(connection, run_id):
    return [
        (row["ligand_id"], json.loads(row["data"]))
        for row in connection.execute(
            "SELECT ligand_id, data FROM result WHERE run_id=? ORDER BY id", (run_id,)
        )
    ]


def by_ligand(connection, run_id):
    return dict(results(connection, run_id))


def main():
    provenance = json.loads((ROOT / "provenance.json").read_text())
    for entry in provenance["source_files"]:
        data = (ROOT / entry["path"]).read_bytes()
        assert len(data) == entry["bytes"], entry["path"]
        assert hashlib.sha256(data).hexdigest() == entry["sha256"], entry["path"]
    print(f"Verified {len(provenance['source_files'])} byte-identical source files")

    (ROOT / "analysis").mkdir(exist_ok=True)
    connections = {}
    turn_rows, run_rows = [], []
    summary = {}
    for session in ("initial", "continuation", "ranking_followup"):
        db = ROOT / "data" / session / "farmaco.db"
        connection = sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)
        connection.row_factory = sqlite3.Row
        connections[session] = connection
        assert connection.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        history = json.loads((ROOT / "log" / session / "history.json").read_text())
        assert history["has_more"] is False
        events = Counter()
        prompt_dir = ROOT / "input" / "prompts" / session
        prompt_dir.mkdir(parents=True, exist_ok=True)
        for number, turn in enumerate(history["turns"], 1):
            humans = [e["content"] for e in turn["events"] if e["event_type"] == "human"]
            assert len(humans) == 1, (session, number)
            (prompt_dir / f"{number:02}.md").write_bytes(humans[0].encode("utf-8"))
            counts = Counter(e["event_type"] for e in turn["events"])
            events.update(counts)
            turn_rows.append({
                "session": session, "turn": number, "turn_id": turn["turn_id"],
                "created_at": turn.get("created_at"), "status": turn["status"],
                "model_name": turn.get("model_name"), "tool_calls": counts["tool_call"],
                "prompt_file": f"input/prompts/{session}/{number:02}.md",
            })
        summary[session] = {
            "turns": len(history["turns"]), "event_counts": dict(events),
            "model_names": sorted({t["model_name"] for t in history["turns"] if t.get("model_name")}),
            "model_names_source": f"log/{session}/history.json:turns[].model_name",
        }
        for run in connection.execute("SELECT * FROM run ORDER BY id"):
            payloads = [payload for _, payload in results(connection, run["id"])]
            run_rows.append({
                "session": session, "run_id": run["id"], "tool": run["tool"],
                "parameters": run["parameters"], "results": len(payloads),
                "successful_results": sum(p.get("ok") is True for p in payloads),
                "failed_results": sum(p.get("ok") is False for p in payloads),
                "errors": json.dumps(sorted({p["error_message"] for p in payloads if p.get("error_message")})),
            })
        # Resolve persisted relative structure paths within the corresponding snapshot.
        for structure in connection.execute("SELECT * FROM structure"):
            assert (ROOT / "data" / session / structure["path"]).is_file(), structure["path"]

    initial = connections["initial"]
    hit_rows, lookup_rows = [], []
    phases = {1: "seed_enamine", 2: "seed_chemdiv", 5: "molmim_enamine", 6: "seed_exact"}
    for run_id, phase in phases.items():
        for ligand_id, payload in results(initial, run_id):
            hits = payload.get("hits", [])
            assert len(hits) == payload["hit_count"]
            lookup_rows.append({
                "run_id": run_id, "phase": phase, "source_ligand_id": ligand_id,
                "backend": payload["backend"], "query_smiles": payload["query_smiles"],
                "ok": payload["ok"], "hit_count": len(hits),
            })
            for hit in hits:
                hit_rows.append({"run_id": run_id, "phase": phase,
                                 "source_ligand_id": ligand_id, **hit})
    counts = {phase: sum(r["hit_count"] for r in lookup_rows if r["phase"] == phase) for phase in phases.values()}
    assert counts == {"seed_enamine": 185, "seed_chemdiv": 4, "molmim_enamine": 736, "seed_exact": 0}
    assert len(hit_rows) == 925
    generated = [dict(row) for row in initial.execute("SELECT * FROM ligand WHERE source_run_id=4 ORDER BY id")]
    assert len(generated) == sum(p["generated_count"] for _, p in results(initial, 4)) == 40
    assert all(p["score_type"] == "QED" for _, p in results(initial, 4))
    alerts, descriptors = by_ligand(initial, 8), by_ligand(initial, 11)
    with (ROOT / "data" / "initial" / "kpthil_proposed_50.csv").open(newline="") as stream:
        selected = list(csv.DictReader(stream))
    assert len(selected) == len({row["smiles"] for row in selected}) == 50
    assert sorted(int(row["rank_in_set"]) for row in selected) == list(range(1, 51))
    ranked_rows = []
    for row in selected:
        ligand = initial.execute("SELECT * FROM ligand WHERE smiles=?", (row["smiles"],)).fetchone()
        ligand_id = ligand["id"]
        alert, descriptor = alerts[ligand_id], descriptors[ligand_id]
        assert row["vendor"] == "enamine"
        assert alert["ok"] and alert["valid"] and alert["passed"] and not alert["any_match"]
        assert all(count == 0 for count in alert["counts"].values())
        assert descriptor["ok"] and descriptor["valid"]
        ranked_rows.append({**row, "ligand_id": ligand_id, "pains_passed": True,
                            "descriptors_valid": True, **descriptor["metrics"]})
    summary["initial"].update({
        "supplier_hits_by_phase": counts, "initial_seed_hits": 189, "all_raw_supplier_hits": len(hit_rows),
        "molmim_generated": len(generated), "selected_compounds": len(ranked_rows),
        "pains_passed": len(ranked_rows), "descriptor_valid": len(ranked_rows),
        "persisted_structures": initial.execute("SELECT COUNT(*) FROM structure").fetchone()[0],
    })

    continuation = connections["continuation"]
    alerts = by_ligand(continuation, 3)
    descriptors = by_ligand(continuation, 5)
    posebusters = by_ligand(continuation, 6)
    parents = []
    for ligand in continuation.execute("SELECT * FROM ligand WHERE source_run_id=2 ORDER BY id"):
        ligand_id = ligand["id"]
        alert, descriptor, geometry = alerts[ligand_id], descriptors[ligand_id], posebusters[ligand_id]
        structure = continuation.execute("SELECT * FROM structure WHERE ligand_id=?", (ligand_id,)).fetchone()
        assert alert["ok"] and alert["passed"] and not alert["any_match"]
        assert descriptor["ok"] and descriptor["valid"]
        assert geometry["ok"] and geometry["config"] == "mol" and geometry["pass_count"] == geometry["check_count"] == 12
        parents.append({
            "ligand_id": ligand_id, "name": ligand["name"], "smiles": ligand["smiles"],
            "structure_id": structure["id"], "sdf_path": "data/continuation/" + structure["path"],
            "pains_passed": alert["passed"], "posebusters_config": geometry["config"],
            "posebusters_pass_count": geometry["pass_count"], "posebusters_check_count": geometry["check_count"],
            **descriptor["metrics"],
        })
    prexsyn_rows = []
    prexsyn_results = results(continuation, 8)
    for ligand_id, payload in prexsyn_results:
        for hit in payload.get("hits", []):
            prexsyn_rows.append({"source_ligand_id": ligand_id, **hit})
    assert len(parents) == 10
    assert sum(p["ok"] is True for _, p in prexsyn_results) == 9
    assert len(prexsyn_rows) == 45
    diffdock = results(continuation, 7)
    assert len(diffdock) == 3 and all(p["ok"] is False for _, p in diffdock)
    summary["continuation"].update({
        "pocketxmol_generated": len(parents), "pains_passed": len(parents),
        "descriptor_valid": len(parents), "posebusters_mol_passed": len(parents),
        "posebusters_checks_per_conformer": 12, "prexsyn_successes": 9,
        "prexsyn_failures": 1, "prexsyn_analog_hits": len(prexsyn_rows), "diffdock_failed": len(diffdock),
    })
    for connection in connections.values():
        connection.close()
    write_csv("turns.csv", turn_rows)
    write_csv("run_outcomes.csv", run_rows)
    write_csv("supplier_lookups.csv", lookup_rows)
    write_csv("supplier_hits.csv", hit_rows)
    write_csv("molmim_generated.csv", generated)
    write_csv("prospective_50.csv", ranked_rows)
    write_csv("pocketxmol_parents.csv", parents)
    write_csv("prexsyn_analogs.csv", prexsyn_rows)
    # Lineage checks read the three source-candidate tables regenerated just above.
    summary["ranking_followup"].update(audit_ranking_followup(ROOT))
    (ROOT / "analysis" / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    print("All KpThiL count, provenance, database, and structure-file checks passed")


if __name__ == "__main__":
    main()
