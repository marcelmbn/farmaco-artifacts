#!/usr/bin/env python3
"""Rebuild TYK2 tables from the archived database and complete conversation.

Standard library only; no scientific services, API credentials, or paid jobs.
Run from any directory. Original evidence is opened read-only and hash-checked.
"""

from __future__ import annotations

import collections
import csv
import hashlib
import json
import math
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "analysis"


def write_csv(name: str, rows: list[dict]) -> None:
    """Write a stable normalized table with explicit column names."""
    with (OUT / name).open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    manifest = json.loads((ROOT / "manifest.json").read_text())
    for item in manifest["files"]:
        path = ROOT / item["path"]
        assert path.stat().st_size == item["bytes"], path
        assert hashlib.sha256(path.read_bytes()).hexdigest() == item["sha256"], path

    history = json.loads((ROOT / "log/history.json").read_text())
    costs = json.loads((ROOT / "log/costs_all_turns.json").read_text())
    calls = json.loads((ROOT / "log/tool_calls_all_turns.json").read_text())
    assert history["has_more"] is False and history["next_cursor"] is None
    turns = history["turns"]
    assert len(turns) == costs["totals"]["turn_count"] == 28
    assert len({t["turn_id"] for t in turns}) == len(turns)
    cost_by_turn = {t["turn_id"]: t for t in costs["turns"]}
    turn_rows = []
    for index, turn in enumerate(turns, 1):
        events = turn["events"]
        cost = cost_by_turn[turn["turn_id"]]
        unified = cost["unified"]
        recorded_calls = [e for e in events if e["event_type"] == "tool_call"]
        exported_calls = [c for c in calls if c["turn_id"] == turn["turn_id"]]
        assert len(recorded_calls) == len(exported_calls) == cost["tool_call_count"]
        assert {e["tool_call_id"] for e in recorded_calls} == {
            c["tool_call_id"] for c in exported_calls
        }
        for kind, directory in [("human", "input/prompts"), ("action", "log/responses")]:
            expected = "\n\n".join(e["content"] for e in events if e["event_type"] == kind)
            assert (ROOT / directory / f"{index:02d}.md").read_bytes() == (expected + "\n").encode()
        turn_rows.append(
            dict(
                turn=index,
                turn_id=turn["turn_id"],
                created_at=turn["created_at"],
                status=turn["status"],
                tool_call_count=len(recorded_calls),
                **{
                    k: unified[k]
                    for k in [
                        "llm_call_count",
                        "input_tokens",
                        "output_tokens",
                        "cache_read_tokens",
                        "reasoning_tokens",
                        "total_tokens",
                        "total_cost_usd",
                    ]
                },
                langsmith_trace_id=cost["traces"]["langsmith"]["trace_id"],
                langsmith_url=cost["traces"]["langsmith"]["url"],
                logfire_trace_ids=";".join(t["trace_id"] for t in cost["traces"]["logfire"]),
            )
        )
    for key in [
        "tool_call_count",
        "llm_call_count",
        "input_tokens",
        "output_tokens",
        "cache_read_tokens",
        "reasoning_tokens",
        "total_tokens",
        "total_cost_usd",
    ]:
        assert math.isclose(sum(r[key] for r in turn_rows), costs["totals"][key]), key
    assert costs["totals"]["models"] == ["gpt-6-sol"]
    write_csv("turns.csv", turn_rows)

    with sqlite3.connect(f"file:{DATA / 'farmaco.db'}?mode=ro", uri=True) as conn:
        conn.row_factory = sqlite3.Row
        assert conn.execute("pragma integrity_check").fetchone()[0] == "ok"
        assert not conn.execute("pragma foreign_key_check").fetchall()
        for table in ["structure", "artifact"]:
            for row in conn.execute(f"select id, path from {table}"):
                assert not Path(row["path"]).is_absolute(), dict(row)
                assert (DATA / row["path"]).is_file(), dict(row)
        ligands = {r["id"]: dict(r) for r in conn.execute("select * from ligand")}
        structures = {r["id"]: dict(r) for r in conn.execute("select * from structure")}
        results = {r["id"]: dict(r) for r in conn.execute("select * from result")}
        for result in results.values():
            result["data"] = json.loads(result["data"])
        runs = [dict(r) for r in conn.execute("select * from run order by id")]
        write_csv("runs.csv", runs)
        write_csv("ligands.csv", list(ligands.values()))
        write_csv("structures.csv", list(structures.values()))

        candidate_ids = [
            r[0]
            for r in conn.execute(
                "select m.ligand_id from subset s join ligandsubsetmember m on m.subset_id=s.id "
                "where s.subset_uid='sub_3d3371ad' order by m.position"
            )
        ]
        followup_ids = [
            r[0]
            for r in conn.execute(
                "select m.ligand_id from subset s join ligandsubsetmember m on m.subset_id=s.id "
                "where s.subset_uid='sub_9435635d' order by m.position"
            )
        ]
        assert len(candidate_ids) == len(set(candidate_ids)) == 11
        assert len({ligands[i]["smiles"] for i in candidate_ids}) == 11
        assert followup_ids == [2, 5, 15, 24, 63]
        metrics = {}
        for row in conn.execute("select * from metric order by run_id, id"):
            metrics[(row["ligand_id"], row["metric_name"])] = row["value_float"]
        candidate_rows = []
        for ligand_id in [1, *candidate_ids]:
            ligand = ligands[ligand_id]
            boltz = [
                r
                for r in results.values()
                if r["ligand_id"] == ligand_id and r["run_id"] in [58, 59, 60]
            ]
            assert len(boltz) == 1 and boltz[0]["data"]["ok"]
            candidate_rows.append(
                dict(
                    ligand_id=ligand_id,
                    role="seed" if ligand_id == 1 else "candidate",
                    name=ligand["name"],
                    smiles=ligand["smiles"],
                    source_run_id=ligand["source_run_id"],
                    parent_ligand_id=ligand["parent_ligand_id"],
                    pose_supported_followup=ligand_id in followup_ids,
                    boltz_run_id=boltz[0]["run_id"],
                    boltz_result_id=boltz[0]["id"],
                    **{
                        key: metrics[(ligand_id, key)]
                        for key in [
                            "predicted_pic50",
                            "binding_affinity",
                            "binding_probability",
                            "MolWt",
                            "MolLogP",
                        ]
                    },
                )
            )
            scores = candidate_rows[-1]
            raw_response = json.loads((DATA / boltz[0]["data"]["output_json_path"]).read_text())[
                "response"
            ]["affinities"]["B1"]
            assert raw_response["affinity_pred_value"][0] == scores["binding_affinity"]
            assert raw_response["affinity_pic50"][0] == scores["predicted_pic50"]
            assert raw_response["affinity_probability_binary"][0] == scores["binding_probability"]
            assert math.isclose(scores["predicted_pic50"], 1.364 * (6 - scores["binding_affinity"]))
            scores["normalized_pic50"] = 6 - scores["binding_affinity"]
        write_csv("candidates.csv", candidate_rows)
        seed = candidate_rows[0]
        assert [
            r["ligand_id"]
            for r in candidate_rows[1:]
            if r["predicted_pic50"] > seed["predicted_pic50"]
            and r["binding_probability"] > seed["binding_probability"]
        ] == [15]

        rbfe_rows = []
        for job in conn.execute("select * from opaljob order by id"):
            context = json.loads(job["input_context"])
            effective = json.loads(job["effective_input"])
            result = results[job["result_id"]]
            payload = result["data"]
            ligand_id = context["candidate_ligand_id"]
            pose_id = context["candidate_ligand_structure_id"]
            assert job["status"] == "completed" and payload["ok"]
            assert payload["reference_ligand_id"] == context["reference_ligand_id"] == 1
            assert payload["candidate_ligand_id"] == structures[pose_id]["ligand_id"] == ligand_id
            assert effective["smiles_b"] == ligands[ligand_id]["smiles"]
            assert effective["smiles_a"] == ligands[1]["smiles"]
            for field, structure_id in [
                ("pdb_file", context["protein_structure_id"]),
                ("ligand_file_a", context["reference_ligand_structure_id"]),
                ("ligand_file_b", pose_id),
            ]:
                assert effective[field] == structures[structure_id]["path"]
            assert context["protein_structure_id"] == 101
            assert context["reference_ligand_structure_id"] == 3
            assert (
                effective["equil_length"],
                effective["prod_length"],
                effective["protocol_repeats"],
            ) == (0.5, 5.0, 3)
            assert effective["assign_protonation_states"] is False
            assert effective["keep_dirs"] is True and effective["ph"] == 7.4
            assert payload["ddg_binding"] == payload["raw_results"]["ddg_binding"]
            metric = conn.execute(
                "select value_float from metric where result_id=? and metric_name='ddg_binding'",
                (result["id"],),
            ).fetchone()
            assert metric is not None and metric[0] == payload["ddg_binding"]
            checks = [
                r["data"]
                for r in results.values()
                if r["run_id"] in [55, 63] and r["data"].get("source_structure_id") == pose_id
            ]
            assert len(checks) == 1
            assert checks[0]["pass_count"] == checks[0]["check_count"] == 22
            assert checks[0]["conditioning_structure_id"] == 101
            bundle = payload["raw_results"]["results_file"]
            assert bundle["truncated"] is True and len(bundle["omitted_files"]) == 2
            boltz_scores = next(r for r in candidate_rows if r["ligand_id"] == ligand_id)
            rbfe_rows.append(
                dict(
                    opal_job_id=job["id"],
                    remote_job_id=job["remote_job_id"],
                    result_id=result["id"],
                    reference_ligand_id=1,
                    candidate_ligand_id=ligand_id,
                    candidate_pose_id=pose_id,
                    candidate_smiles=ligands[ligand_id]["smiles"],
                    ddg_binding_kcal_mol=payload["ddg_binding"],
                    uncertainty_kcal_mol=payload["uncertainty"],
                    boltz_predicted_pic50=boltz_scores["predicted_pic50"],
                    boltz_binding_affinity=boltz_scores["binding_affinity"],
                    boltz_normalized_pic50=boltz_scores["normalized_pic50"],
                    boltz_binding_probability=boltz_scores["binding_probability"],
                    equil_length_ns=effective["equil_length"],
                    prod_length_ns=effective["prod_length"],
                    protocol_repeats=effective["protocol_repeats"],
                    protein_structure_id=101,
                    reference_pose_id=3,
                    omitted_bulk_files=len(bundle["omitted_files"]),
                    archive_bytes=bundle["archive_bytes"],
                    full_archive_bytes=bundle["full_archive_bytes"],
                )
            )
        assert [r["candidate_ligand_id"] for r in rbfe_rows] == [2, 5, 15]
        write_csv("rbfe_results.csv", rbfe_rows)

        preparations = []
        for result in results.values():
            if result["run_id"] in [53, 54]:
                payload = result["data"]
                preparations.append(
                    dict(
                        run_id=result["run_id"],
                        result_id=result["id"],
                        status=payload["status"],
                        source_structure_id=payload["source_structure_id"],
                        workflow_uuid=payload["workflow_uuid"],
                        credits_charged=payload["credits_charged"],
                        **{
                            k: payload["settings"][k]
                            for k in [
                                "add_missing_method",
                                "cap_residues",
                                "pH",
                            ]
                        },
                        report_path=payload["report_path"],
                        logfile_path=payload["logfile_path"],
                    )
                )
        write_csv("preparation.csv", preparations)
        generation = {}
        for run_id, label in [(16, "MolMIM"), (17, "GenMol"), (30, "PocketXMol")]:
            outputs = [r["data"] for r in results.values() if r["run_id"] == run_id]
            generation[label] = sum(
                r.get("generated_count", r.get("summary", {}).get("succ", 0)) for r in outputs
            )
        summary = dict(
            chat_uuid=costs["chat_uuid"],
            first_turn_at=turns[0]["created_at"],
            last_turn_at=turns[-1]["created_at"],
            conversation=costs["totals"],
            database_counts={
                table: conn.execute(f"select count(*) from {table}").fetchone()[0]
                for table in ["ligand", "structure", "run", "result", "metric", "opaljob"]
            },
            consolidated_candidate_ids=candidate_ids,
            pose_supported_followup_ids=followup_ids,
            generation_records=generation,
            rbfe_direction="Delta G(candidate) - Delta G(seed)",
            rbfe_results=rbfe_rows,
            preparation=preparations,
            workspace_file_count=sum(p.is_file() for p in DATA.rglob("*")),
        )
        (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        write_csv(
            "tool_calls_by_name.csv",
            [
                dict(tool_name=k, count=v)
                for k, v in sorted(collections.Counter(c["tool_name"] for c in calls).items())
            ],
        )

    print(f"Verified {len(manifest['files'])} evidence hashes and all database file references.")
    print(
        f"28 turns, 264 tool calls, 467 model calls; {costs['totals']['total_tokens']:,} tokens; "
        f"USD {costs['totals']['total_cost_usd']:.6f} (LLM only)."
    )
    print(f"11 candidates; 5 pose-supported follow-ups; generation records: {generation}.")
    print(
        f"Seed Boltz-2 reported score={seed['predicted_pic50']:.3f}, "
        f"normalized pIC50={seed['normalized_pic50']:.3f}, probability={seed['binding_probability']:.3f}."
    )
    for row in rbfe_rows:
        print(
            f"Seed -> {row['candidate_ligand_id']}: "
            f"{row['ddg_binding_kcal_mol']:+.6f} +/- {row['uncertainty_kcal_mol']:.6f} kcal/mol; "
            f"Boltz-2 reported score={row['boltz_predicted_pic50']:.3f}, "
            f"normalized pIC50={row['boltz_normalized_pic50']:.3f}, "
            f"probability={row['boltz_binding_probability']:.3f}."
        )


if __name__ == "__main__":
    main()
