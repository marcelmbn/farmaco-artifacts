#!/usr/bin/env python3
"""Rebuild the normalized AmpC analysis tables and re-derive every manuscript number.

Standard library only. Reads ../data/farmaco.db and ../input/ampc_beta-lactamase.csv,
writes ../analysis/*.csv, and prints each recomputed quantity next to the value the
agent reported in ../log/responses/. Any mismatch is printed as "MISMATCH".

The Boltz-2 affinity re-run has its own database, ../data/boltz2_rerun/farmaco.db.

Pose RMSDs are not reproduced here; they need RDKit. See recompute_pose_rmsd.py.
"""

from __future__ import annotations

import collections
import csv
import json
import sqlite3
import statistics
import sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "farmaco.db"
RERUN = ROOT / "data" / "boltz2_rerun"
NODB = ROOT / "analysis" / "nodb_cost_comparison.csv"
CSV = ROOT / "input" / "ampc_beta-lactamase.csv"
OUT = ROOT / "analysis"

# Run ids in data/farmaco.db, keyed by what they computed.
RUN_CSV_IMPORT = 1
RUN_DIFFDOCK_TOP50 = 5
RUN_DIFFDOCK_COCRYSTAL = 8
RUN_POSEBUSTERS = 9
RUN_PLIP_CRYSTAL = 10
RUN_PLIP_DOCKED = 12
RUN_ADMET_HITS, RUN_RDKIT_HITS, RUN_ALERTS_HITS, RUN_ENAMINE_HITS = 13, 14, 15, 17
GENERATED = {
    # label: (ligand subset id, admet run, rdkit run, alerts run, enamine run or None)
    "MolMIM": (14, 19, 21, 20, None),
    "GenMol": (15, 25, 24, 26, None),
    "PrexSyn": (17, 30, 29, 31, 39),
    "PocketXMol": (18, 32, 34, 33, 38),
}
# Catalog id -> cocrystal PDB, from the p7 turn.
COCRYSTAL = {
    "Z6615017509": "9C6P",
    "Z6615020275": "9C84",
    "Z6615017782": "9DHL",
    "Z4462773688": "9C81",
}

failures = 0


def check(label, got, expected, fmt="{}"):
    """Print a recomputed value beside the value the agent reported."""
    global failures
    ok = got == expected
    failures += not ok
    print(f"  {'ok      ' if ok else 'MISMATCH'} {label}: {fmt.format(got)} (reported {fmt.format(expected)})")


def ki_class(raw):
    if raw == "NH":
        return "NH"
    if raw == "HB":
        return "HB"
    try:
        float(raw)
    except (TypeError, ValueError):
        return "missing"
    return "numeric"


def ki_value(raw):
    try:
        return float(raw)
    except (TypeError, ValueError):
        return None


def load_tested(conn):
    """One row per CSV compound, as imported by csv_import run 1."""
    rows = conn.execute(
        """
        SELECT l.id, l.name,
               MAX(CASE WHEN m.metric_name='catalog_id' THEN m.value_str END),
               MAX(CASE WHEN m.metric_name='dock_score_kcal_mol' THEN m.value_float END),
               MAX(CASE WHEN m.metric_name='global_rank' THEN m.value_float END),
               MAX(CASE WHEN m.metric_name='ki_um' THEN m.value_str END),
               MAX(CASE WHEN m.metric_name='tc' THEN m.value_float END),
               MAX(CASE WHEN m.metric_name='selection_strategy' THEN m.value_str END),
               l.smiles
        FROM ligand l JOIN metric m ON m.ligand_id = l.id AND m.run_id = ?
        GROUP BY l.id
        """,
        (RUN_CSV_IMPORT,),
    ).fetchall()
    out = []
    for lid, name, catalog, score, rank, ki, tc, strategy, smiles in rows:
        out.append(
            dict(
                ligand_id=lid,
                zinc_id=name,
                catalog_id=catalog,
                dock_score_kcal_mol=score,
                global_rank=int(rank),
                ki_raw=ki,
                ki_um=ki_value(ki),
                outcome=ki_class(ki),
                tc=tc,
                selection_strategy=strategy or "",
                smiles=smiles,
                cocrystal_pdb=COCRYSTAL.get(catalog, ""),
            )
        )
    return sorted(out, key=lambda r: r["global_rank"])


def metrics_for(conn, run_ids):
    """{ligand_id: {metric_name: value}} for the given runs."""
    out = collections.defaultdict(dict)
    placeholders = ",".join("?" * len(run_ids))
    q = f"""SELECT ligand_id, metric_name, value_float, value_bool, value_str
            FROM metric WHERE run_id IN ({placeholders}) AND ligand_id IS NOT NULL"""
    for lid, name, vf, vb, vs in conn.execute(q, run_ids):
        out[lid][name] = vf if vf is not None else (vb if vb is not None else vs)
    return out


def predictions_for(conn, run_id):
    """ADMET-AI's full prediction payload, which is richer than the persisted metrics."""
    out = {}
    for lid, data in conn.execute(
        "SELECT ligand_id, data FROM result WHERE run_id = ? AND ligand_id IS NOT NULL", (run_id,)
    ):
        out[lid] = json.loads(data).get("prediction", {}) or {}
    return out


def subset_members(conn, subset_id):
    return [
        r[0]
        for r in conn.execute(
            "SELECT ligand_id FROM ligandsubsetmember WHERE subset_id = ? ORDER BY position", (subset_id,)
        )
    ]


def write_csv(name, rows, fields):
    path = OUT / name
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"  wrote {path.relative_to(ROOT)} ({len(rows)} rows)")


# --------------------------------------------------------------------------- p1

def stage_ingestion(conn, tested):
    print("\np1 dataset ingestion")
    with CSV.open(newline="", encoding="utf-8-sig") as fh:
        csv_rows = list(csv.DictReader(fh))
    check("compounds in CSV", len(csv_rows), 1521)
    check("ligands imported", len(tested), 1521)
    check(
        "metrics stored by csv_import",
        conn.execute("SELECT COUNT(*) FROM metric WHERE run_id = ?", (RUN_CSV_IMPORT,)).fetchone()[0],
        9115,
    )
    counts = collections.Counter(r["outcome"] for r in tested)
    check("NH", counts["NH"], 1149)
    check("HB", counts["HB"], 74)
    check("numeric Ki", counts["numeric"], 298)
    check("selection_strategy labels", sum(1 for r in tested if r["selection_strategy"]), 1510)
    write_csv(
        "ampc_tested_compounds.csv",
        tested,
        [
            "ligand_id", "zinc_id", "catalog_id", "smiles", "dock_score_kcal_mol", "global_rank",
            "tc", "selection_strategy", "ki_raw", "ki_um", "outcome", "cocrystal_pdb",
        ],
    )
    return counts


# ------------------------------------------------------------------------ p2/p3

SCORE_BANDS = [("<= -90", -1e9, -90.0), ("-90 to -85", -90.0, -85.0), ("-85 to -80", -85.0, -80.0),
               ("-80 to -70", -80.0, -70.0), ("> -70", -70.0, 1e9)]
RANK_BANDS = [("<= 1k", 0, 1e3), ("1k-10k", 1e3, 1e4), ("10k-100k", 1e4, 1e5), ("100k-1M", 1e5, 1e6),
              ("1M-10M", 1e6, 1e7), ("10M-100M", 1e7, 1e8), ("> 100M", 1e8, 1e12)]


def band_rows(tested, bands, key, band_type):
    """Upper-inclusive bands, matching the agent's SQL."""
    rows = []
    for label, lo, hi in bands:
        sel = [r for r in tested if lo < r[key] <= hi]
        c = collections.Counter(r["outcome"] for r in sel)
        rows.append(
            dict(band_type=band_type, band=label, tested=len(sel), numeric_ki_hits=c["numeric"],
                 hb=c["HB"], nh=c["NH"],
                 numeric_hit_rate=round(c["numeric"] / len(sel), 4) if sel else "")
        )
    return rows


def stage_enrichment(conn, tested):
    print("\np2 docking rank versus activity")
    score = band_rows(tested, SCORE_BANDS, "dock_score_kcal_mol", "dock_score")
    rank = band_rows(tested, RANK_BANDS, "global_rank", "global_rank")
    for row, expected in zip(score, [(55, 29), (417, 149), (553, 102), (191, 11), (305, 7)]):
        check(f"score {row['band']}", (row["tested"], row["numeric_ki_hits"]), expected)
    for row, expected in zip(rank, [(75, 37), (375, 139), (628, 110), (66, 4), (143, 4), (154, 3), (80, 1)]):
        check(f"rank {row['band']}", (row["tested"], row["numeric_ki_hits"]), expected)

    total_hits = sum(1 for r in tested if r["outcome"] == "numeric")
    cumulative = []
    for label, cutoff in (("<= 1k", 1e3), ("<= 10k", 1e4), ("<= 100k", 1e5), ("<= 1M", 1e6)):
        sel = [r for r in tested if r["global_rank"] <= cutoff]
        hits = sum(1 for r in sel if r["outcome"] == "numeric")
        cumulative.append(
            dict(band_type="cumulative_global_rank", band=label, tested=len(sel), numeric_ki_hits=hits, hb="", nh="",
                 numeric_hit_rate=round(hits / len(sel), 4),
                 fraction_of_all_numeric_hits=round(hits / total_hits, 4))
        )
    check("top 10k recovers of all numeric hits", round(cumulative[1]["fraction_of_all_numeric_hits"], 3), 0.591)
    check("top 100k recovers of all numeric hits", round(cumulative[2]["fraction_of_all_numeric_hits"], 3), 0.960)
    write_csv("docking_enrichment.csv", score + rank + cumulative,
              ["band_type", "band", "tested", "numeric_ki_hits", "hb", "nh", "numeric_hit_rate",
               "fraction_of_all_numeric_hits"])


def stage_strategy(tested):
    print("\np3 selection strategy")
    rows = []
    for strategy in ("auto", "auto/manual", "manual"):
        sel = [r for r in tested if r["selection_strategy"] == strategy]
        c = collections.Counter(r["outcome"] for r in sel)
        kis = sorted(r["ki_um"] for r in sel if r["outcome"] == "numeric")
        ranks = sorted(r["global_rank"] for r in sel)
        scores = sorted(r["dock_score_kcal_mol"] for r in sel)
        rows.append(
            dict(selection_strategy=strategy, tested=len(sel), numeric_ki_hits=c["numeric"], hb=c["HB"], nh=c["NH"],
                 numeric_hit_rate=round(c["numeric"] / len(sel), 4),
                 non_nh_rate=round((c["numeric"] + c["HB"]) / len(sel), 4),
                 best_ki_um=kis[0], median_ki_um=round(statistics.median(kis), 2),
                 mean_ki_um=round(statistics.mean(kis), 2),
                 hits_le_10um=sum(1 for k in kis if k <= 10), hits_le_50um=sum(1 for k in kis if k <= 50),
                 median_dock_score=round(statistics.median(scores), 2),
                 median_global_rank=int(statistics.median(ranks)))
        )
    for row, expected in zip(rows, [(776, 149, 3), (560, 104, 3), (174, 45, 10)]):
        check(f"{row['selection_strategy']}", (row["tested"], row["numeric_ki_hits"], row["hits_le_10um"]), expected)
    check("manual median Ki (uM)", rows[2]["median_ki_um"], 61.01)
    write_csv("selection_strategy.csv", rows, list(rows[0].keys()))


# --------------------------------------------------------------------------- p5

def stage_blinded_top50(conn, tested):
    print("\np5 blinded top-50 follow-up selection")
    persisted = subset_members(conn, 2)  # sub_11dc41bb
    top50 = tested[:50]
    check("subset sub_11dc41bb size", len(persisted), 50)
    check("subset matches top-50 by global rank", set(persisted) == {r["ligand_id"] for r in top50}, True)
    c = collections.Counter(r["outcome"] for r in top50)
    check("numeric Ki hits", c["numeric"], 26)
    check("HB", c["HB"], 2)
    check("NH", c["NH"], 22)
    kis = sorted(r["ki_um"] for r in top50 if r["outcome"] == "numeric")
    check("best Ki (uM)", kis[0], 0.98)
    check("median Ki (uM)", round(statistics.median(kis), 2), 92.09)
    check("hits <= 10 uM", sum(1 for k in kis if k <= 10), 3)
    check("hits <= 50 uM", sum(1 for k in kis if k <= 50), 7)
    check("global rank range", (top50[0]["global_rank"], top50[-1]["global_rank"]), (36, 658))

    conf = {
        lid: v
        for lid, v in conn.execute(
            "SELECT ligand_id, value_float FROM metric WHERE run_id = ? AND metric_name='best_position_confidence'",
            (RUN_DIFFDOCK_TOP50,),
        )
    }
    poses = conn.execute("SELECT COUNT(*) FROM structure WHERE source_run_id = ?", (RUN_DIFFDOCK_TOP50,)).fetchone()[0]
    check("DiffDock poses generated", poses, 250)
    check("ligands docked", len(conf), 50)
    check("best-position confidence range",
          (round(min(conf.values()), 2), round(max(conf.values()), 2)), (-1.10, 0.48))
    rows = [dict(r, diffdock_best_position_confidence=conf.get(r["ligand_id"], "")) for r in top50]
    write_csv("blinded_top50.csv", rows,
              ["ligand_id", "zinc_id", "catalog_id", "smiles", "dock_score_kcal_mol", "global_rank", "tc",
               "selection_strategy", "ki_raw", "ki_um", "outcome", "diffdock_best_position_confidence"])


# --------------------------------------------------------------------------- p7

def interaction_fingerprints(conn, run_id, structures):
    """{key: {(residue, interaction_type)}} for one PLIP run."""
    out = collections.defaultdict(set)
    for (data,) in conn.execute("SELECT data FROM result WHERE run_id = ?", (run_id,)):
        d = json.loads(data)
        key = structures[d["source_structure_id"]]
        out[key].update((i["RESTYPE"] + str(i["RESNR"]), i["interaction_type"]) for i in d["interactions"])
    return out


def stage_pose_recovery(conn, tested):
    print("\np7 interaction profiles and pose recovery")
    struct = {r[0]: (r[1], r[2]) for r in conn.execute("SELECT id, target_id, ligand_id FROM structure")}
    target_pdb = {r[0]: r[1] for r in conn.execute("SELECT id, pdb FROM target")}
    lig_to_pdb = {r["ligand_id"]: r["cocrystal_pdb"] for r in tested if r["cocrystal_pdb"]}
    crystal_key = {sid: target_pdb[t] for sid, (t, _) in struct.items() if t in target_pdb}
    docked_key = {sid: lig_to_pdb.get(l, "") for sid, (_, l) in struct.items()}

    crystal = interaction_fingerprints(conn, RUN_PLIP_CRYSTAL, crystal_key)
    docked = interaction_fingerprints(conn, RUN_PLIP_DOCKED, docked_key)

    recurrence = collections.Counter()
    for fp in crystal.values():
        recurrence.update({res for res, _ in fp})
    for residue, expected in (("ALA318", 4), ("ASN152", 4), ("SER64", 3), ("LYS67", 3), ("THR316", 3),
                              ("GLY320", 3), ("TYR221", 3), ("LEU119", 3), ("TYR150", 2), ("LEU293", 2)):
        check(f"crystal {residue} seen in n/4", recurrence[residue], expected)

    rows = []
    for pdb, reported in (("9C84", (0.56, 0.56)), ("9C6P", (0.42, 0.50)),
                          ("9DHL", (0.36, 0.64)), ("9C81", (0.21, 0.23))):
        cry, doc = crystal[pdb], docked[pdb]
        cry_res, doc_res = {r for r, _ in cry}, {r for r, _ in doc}
        j_type = len(cry & doc) / len(cry | doc)
        j_res = len(cry_res & doc_res) / len(cry_res | doc_res)
        check(f"{pdb} Jaccard (type, residue)", (round(j_type, 2), round(j_res, 2)), reported)
        hit = next(r for r in tested if r["cocrystal_pdb"] == pdb)
        rows.append(
            dict(cocrystal_pdb=pdb, catalog_id=hit["catalog_id"], zinc_id=hit["zinc_id"], ki_um=hit["ki_um"],
                 global_rank=hit["global_rank"], dock_score_kcal_mol=hit["dock_score_kcal_mol"],
                 interaction_type_jaccard=round(j_type, 4), residue_only_jaccard=round(j_res, 4),
                 crystal_residues=" ".join(sorted(cry_res)), docked_rank1_residues=" ".join(sorted(doc_res)))
        )

    pb = collections.defaultdict(list)
    for (data,) in conn.execute("SELECT data FROM result WHERE run_id = ?", (RUN_POSEBUSTERS,)):
        d = json.loads(data)
        sid = d["source_structure_id"]
        pb[lig_to_pdb[struct[sid][1]]].append((sid, d["pass_fraction"]))
    for row in rows:
        fracs = [f for _, f in sorted(pb[row["cocrystal_pdb"]])]
        row["posebusters_poses"] = len(fracs)
        row["posebusters_rank1_pass_fraction"] = round(fracs[0], 3)
        row["posebusters_mean_pass_fraction"] = round(statistics.mean(fracs), 3)
    check("PoseBusters poses checked", sum(r["posebusters_poses"] for r in rows), 40)
    check("PoseBusters rank-1 pass fraction (all four)",
          {r["posebusters_rank1_pass_fraction"] for r in rows}, {0.833})
    write_csv("interaction_fingerprints.csv", rows, list(rows[0].keys()))


# --------------------------------------------------------------------------- p8

def stage_admet_triage(conn, tested):
    print("\np8 ADMET triage of the active hit set")
    active = subset_members(conn, 12)  # sub_7ecdd8bb
    by_id = {r["ligand_id"]: r for r in tested}
    check("active numeric-Ki hit set", len(active), 298)
    check("Ki <= 1 uM", sum(1 for l in active if by_id[l]["ki_um"] <= 1), 6)
    check("Ki <= 10 uM", sum(1 for l in active if by_id[l]["ki_um"] <= 10), 16)
    check("Ki <= 50 uM", sum(1 for l in active if by_id[l]["ki_um"] <= 50), 57)

    met = metrics_for(conn, (RUN_ADMET_HITS, RUN_RDKIT_HITS, RUN_ALERTS_HITS, RUN_ENAMINE_HITS))
    pred = predictions_for(conn, RUN_ADMET_HITS)

    def count(fn):
        return sum(1 for l in active if fn(met[l], pred[l]))

    check("clean structural-alert profile", count(lambda m, p: m.get("structural_alert_pass") == 1), 215)
    check("Enamine exact available", count(lambda m, p: m.get("enamine_exact_available") == 1), 71)
    check("logS >= -3", count(lambda m, p: m["Solubility_AqSolDB"] >= -3), 84)
    check("logS >= -4", count(lambda m, p: m["Solubility_AqSolDB"] >= -4), 208)
    check("Caco2 >= -5", count(lambda m, p: m["Caco2_Wang"] >= -5), 147)
    check("hERG < 0.3", count(lambda m, p: m["hERG"] < 0.3), 173)
    check("Ames < 0.5", count(lambda m, p: p["AMES"] < 0.5), 289)
    check("ClinTox < 0.25", count(lambda m, p: p["ClinTox"] < 0.25), 285)
    check("DILI < 0.5", count(lambda m, p: m["DILI"] < 0.5), 4)
    check("DILI >= 0.8", count(lambda m, p: m["DILI"] >= 0.8), 241)
    check("failed PAINS/BRENK", 298 - count(lambda m, p: m.get("structural_alert_pass") == 1), 83)

    practical = [
        l for l in active
        if by_id[l]["ki_um"] <= 50 and met[l].get("structural_alert_pass") == 1
        and met[l].get("enamine_exact_available") == 1
    ]
    check("potent + clean + exact-available", len(practical), 9)
    check("of those, low predicted DILI (< 0.5)", sum(1 for l in practical if met[l]["DILI"] < 0.5), 0)

    rows = []
    for lid in active:
        m, p, t = met[lid], pred[lid], by_id[lid]
        rows.append(
            dict(t, logS=round(m["Solubility_AqSolDB"], 3), caco2=round(m["Caco2_Wang"], 3),
                 hERG=round(m["hERG"], 3), DILI=round(m["DILI"], 3), AMES=round(p["AMES"], 3),
                 ClinTox=round(p["ClinTox"], 3), QED=round(m["QED"], 3), MolWt=round(m["MolWt"], 2),
                 MolLogP=round(m["MolLogP"], 3), TPSA=round(m["TPSA"], 2),
                 structural_alert_pass=int(m.get("structural_alert_pass") or 0),
                 enamine_exact_available=int(m.get("enamine_exact_available") or 0),
                 practical_followup=int(lid in practical))
        )
    rows.sort(key=lambda r: r["ki_um"])
    write_csv("admet_triage_active_hits.csv", rows,
              ["ligand_id", "zinc_id", "catalog_id", "smiles", "ki_um", "global_rank", "dock_score_kcal_mol",
               "cocrystal_pdb", "logS", "caco2", "hERG", "DILI", "AMES", "ClinTox", "QED", "MolWt", "MolLogP",
               "TPSA", "structural_alert_pass", "enamine_exact_available", "practical_followup"])


# ------------------------------------------------------------------------ p9/f2

def stage_generated(conn):
    print("\np9 and f2 generated follow-up candidates")
    reported = {
        # label: (n, alert-clean, property window, logS >= -4, hERG < 0.5, DILI < 0.75, Ames < 0.5, Enamine exact)
        "MolMIM": (80, 39, 58, 61, 69, 56, 49, None),
        "GenMol": (25, 19, 0, 21, 25, 24, 21, None),
        "PocketXMol": (87, 36, 54, 45, 61, 23, 68, 1),
        "PrexSyn": (20, 9, 8, 4, 14, 0, 20, 2),
    }
    rows, summary = [], []
    for label, (subset, admet_run, rdkit_run, alert_run, enamine_run) in GENERATED.items():
        ids = subset_members(conn, subset)
        met = metrics_for(conn, (rdkit_run, alert_run) + ((enamine_run,) if enamine_run else ()))
        pred = predictions_for(conn, admet_run)
        names = {r[0]: r[1] for r in conn.execute("SELECT id, name FROM ligand")}
        smiles = {r[0]: r[1] for r in conn.execute("SELECT id, smiles FROM ligand")}

        def prop(lid, *keys):
            for k in keys:
                for src in (met[lid], pred.get(lid, {})):
                    if src.get(k) is not None:
                        return src[k]
            return None

        clean = window = logs = herg = dili = ames = enamine = 0
        for lid in ids:
            mw, logp, tpsa = prop(lid, "MolWt", "molecular_weight"), prop(lid, "MolLogP", "logP"), prop(lid, "TPSA", "tpsa")
            in_window = 250 <= mw <= 450 and 0 <= logp <= 4 and 50 <= tpsa <= 140
            p = pred.get(lid, {})
            clean += met[lid].get("structural_alert_pass") == 1
            window += in_window
            logs += p["Solubility_AqSolDB"] >= -4
            herg += p["hERG"] < 0.5
            dili += p["DILI"] < 0.75
            ames += p["AMES"] < 0.5
            enamine += met[lid].get("enamine_exact_available") == 1
            rows.append(
                dict(generator=label, ligand_id=lid, name=names[lid] or "", smiles=smiles[lid],
                     MolWt=round(mw, 2), MolLogP=round(logp, 3), TPSA=round(tpsa, 2),
                     logS=round(p["Solubility_AqSolDB"], 3), hERG=round(p["hERG"], 3), DILI=round(p["DILI"], 3),
                     AMES=round(p["AMES"], 3), ClinTox=round(p["ClinTox"], 3),
                     QED=round(prop(lid, "QED"), 3),
                     structural_alert_pass=int(met[lid].get("structural_alert_pass") or 0),
                     enamine_exact_available=int(met[lid].get("enamine_exact_available") or 0),
                     in_property_window=int(in_window))
            )
        got = (len(ids), clean, window, logs, herg, dili, ames, enamine if enamine_run else None)
        check(label, got, reported[label])
        summary.append(dict(generator=label, generated=len(ids), alert_clean=clean, property_window=window,
                            logS_ge_minus4=logs, hERG_lt_0p5=herg, DILI_lt_0p75=dili, AMES_lt_0p5=ames,
                            enamine_exact=enamine if enamine_run else ""))

    shortlist = set(subset_members(conn, 21))  # sub_cb4151d8, the Boltz-2 follow-up shortlist
    for r in rows:
        r["boltz2_shortlist"] = int(r["ligand_id"] in shortlist)
    check("Boltz-2 shortlist size", len(shortlist), 10)
    write_csv("generated_candidates.csv", rows, list(rows[0].keys()))
    write_csv("generation_summary.csv", summary, list(summary[0].keys()))


# --------------------------------------------------------------- known caveats

def stage_caveats(conn):
    """Facts the reported summaries understate; see the README's discrepancies section."""
    print("\nrecorded caveats")
    pxm = json.loads(conn.execute("SELECT data FROM result WHERE run_id = 27").fetchone()[0])
    check("PocketXMol samples requested", pxm["molecule_count"], 100)
    check("PocketXMol succ/incomp/bad", (pxm["summary"]["succ"], pxm["summary"]["incomp"], pxm["summary"]["bad"]),
          (85, 2, 13))
    check("PocketXMol ligands persisted (succ + incomp)", len(subset_members(conn, 18)), 87)

    g22 = json.loads(conn.execute("SELECT data FROM result WHERE run_id = 22").fetchone()[0])
    check("GenMol run 22 succeeded", g22["ok"], False)
    check("GenMol run 22 molecules", g22["generated_count"], 0)

    check("'Ames' metric rows persisted by ADMET run 13",
          conn.execute("SELECT COUNT(*) FROM metric WHERE run_id = 13 AND metric_name = 'Ames'").fetchone()[0], 0)
    check("'ClinTox' metric rows anywhere",
          conn.execute("SELECT COUNT(*) FROM metric WHERE metric_name = 'ClinTox'").fetchone()[0], 0)

    boltz = [json.loads(d) for (d,) in conn.execute("SELECT data FROM result WHERE run_id = 41")]
    check("Boltz-2 predictions attempted", len(boltz), 4)
    check("Boltz-2 predictions that succeeded", sum(1 for b in boltz if b["ok"]), 0)
    check("Boltz-2 failure type", {b["error_type"] for b in boltz}, {"TimeoutError"})

    prexsyn = [v for (v,) in conn.execute("SELECT value_float FROM metric WHERE metric_name='prexsyn_hit_count'")]
    check("PrexSyn seeds searched", len(prexsyn), 9)
    check("PrexSyn analog hits returned", int(sum(prexsyn)), 79)
    check("PrexSyn analogs persisted", len(subset_members(conn, 17)), 20)


# ------------------------------------------------------ Boltz-2 affinity re-run

# The reported table, ranked by predicted pIC50, from
# log/responses/12_f4_boltz2_affinity_rerun.md.
BOLTZ2_REPORTED = [
    # ligand, pIC50, affinity value, binder prob, confidence, ipTM, pLDDT, ipLDDT, ipDE
    ("1718", 7.443, 0.543, 0.213, 0.915, 0.761, 0.953, 0.727, 3.595),
    ("1721", 7.124, 0.777, 0.410, 0.966, 0.898, 0.983, 0.960, 1.554),
    ("1663", 7.118, 0.781, 0.363, 0.958, 0.921, 0.968, 0.870, 1.031),
    ("1572", 6.959, 0.898, 0.160, 0.885, 0.648, 0.944, 0.640, 4.777),
    ("1527", 6.857, 0.973, 0.248, 0.948, 0.831, 0.978, 0.916, 2.182),
    ("1522", 6.223, 1.438, 0.277, 0.972, 0.938, 0.981, 0.944, 0.822),
    ("1543", 6.223, 1.438, 0.217, 0.908, 0.700, 0.960, 0.776, 4.183),
    ("1568", 5.946, 1.641, 0.328, 0.936, 0.796, 0.971, 0.862, 2.767),
    ("1664", 5.499, 1.969, 0.201, 0.927, 0.803, 0.958, 0.803, 2.490),
    ("1582", 5.072, 2.281, 0.215, 0.964, 0.897, 0.980, 0.937, 1.495),
]


def stage_boltz2_rerun(cascade):
    """Turn 12: the Boltz-2 affinity run the cascade's turn 11 failed to produce.

    A separate chat and a separate database, so it gets its own connection; `cascade`
    is the turn-1-to-10 connection, used only to confirm the ten ligands are the ones
    the cascade shortlisted. Every reported number is read back out of the raw NIM
    output JSON, not the metric rows, and the metric rows are then checked against it.
    """
    print("\nBoltz-2 affinity re-run (2026-09-18, data/boltz2_rerun/)")
    conn = sqlite3.connect(f"file:{RERUN / 'farmaco.db'}?mode=ro", uri=True)
    check("workflow runs recorded", conn.execute("SELECT tool FROM run").fetchall(), [("boltz2_predict",)])
    check("database contents (targets, ligands, results, metrics)",
          tuple(conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
                for t in ("target", "ligand", "result", "metric")), (1, 10, 10, 40))

    # The prompt supplied the ten SMILES literally; they must be the cascade's shortlist.
    shortlist = {r[0] for r in cascade.execute(
        "SELECT smiles FROM ligand WHERE id IN (SELECT ligand_id FROM ligandsubsetmember WHERE subset_id = 21)")}
    check("ligands are exactly the cascade's sub_cb4151d8 shortlist",
          {r[0] for r in conn.execute("SELECT smiles FROM ligand")}, shortlist)

    rows = []
    for lid, name in conn.execute("SELECT id, name FROM ligand ORDER BY id"):
        stored = json.loads(conn.execute("SELECT data FROM result WHERE ligand_id = ?", (lid,)).fetchone()[0])
        raw = json.loads((RERUN / stored["output_json_path"]).read_text())
        resp = raw["response"]
        aff = resp["affinities"]["B1"]
        # Every scalar the NIM returns is a one-element list, one entry per diffusion sample.
        pick = lambda v: v[0] if isinstance(v, list) else v
        rows.append(
            dict(
                ligand=name,
                smiles=conn.execute("SELECT smiles FROM ligand WHERE id = ?", (lid,)).fetchone()[0],
                http_status=raw["status_code"],
                ok=stored["ok"],
                msa_status=stored["msa_status"],
                predicted_pic50=pick(aff["affinity_pic50"]),
                affinity_pred_value=pick(aff["affinity_pred_value"]),
                binder_probability=pick(aff["affinity_probability_binary"]),
                confidence=pick(resp["confidence_scores"]),
                ptm=pick(resp["ptm_scores"]),
                iptm=pick(resp["iptm_scores"]),
                ligand_iptm=pick(resp["ligand_iptm_scores"]),
                complex_plddt=pick(resp["complex_plddt_scores"]),
                complex_iplddt=pick(resp["complex_iplddt_scores"]),
                complex_ipde=pick(resp["complex_ipde_scores"]),
                complex_pde=pick(resp["complex_pde_scores"]),
                structure=stored["structure_paths"][0],
                # The manuscript's cross-case-study scale; see the README.
                pic50_6_minus_value=round(6.0 - pick(aff["affinity_pred_value"]), 4),
            )
        )

    check("ligands submitted", len(rows), 10)
    payload = json.loads((RERUN / json.loads(
        conn.execute("SELECT data FROM result WHERE ligand_id = 1").fetchone()[0])["output_json_path"]).read_text())["payload"]
    check("sampling parameters (diffusion, affinity, MW correction)",
          (payload["diffusion_samples"], payload["diffusion_samples_affinity"], payload["affinity_mw_correction"]),
          (1, 1, False))
    check("predictions that succeeded", sum(r["ok"] for r in rows), 10)
    check("HTTP statuses", sorted({r["http_status"] for r in rows}), [200])
    check("MSA statuses", sorted({r["msa_status"] for r in rows}), ["hit"])
    check("structures written", sum((RERUN / r["structure"]).exists() for r in rows), 10)
    check("cached MSA alignments", conn.execute("SELECT COUNT(*), MAX(n_sequences) FROM msacache").fetchone(), (1, 200))

    # predicted_pic50 is not 6 - affinity_pred_value; the backend scales it by 1.364.
    check("predicted_pic50 == 1.364 * (6 - affinity_pred_value)",
          all(abs(r["predicted_pic50"] - 1.364 * (6 - r["affinity_pred_value"])) < 1e-9 for r in rows), True)

    by_name = {r["ligand"]: r for r in rows}
    fields = ("predicted_pic50", "affinity_pred_value", "binder_probability", "confidence",
              "iptm", "complex_plddt", "complex_iplddt", "complex_ipde")
    double_rounded = []
    for name, *reported in BOLTZ2_REPORTED:
        r = by_name[name]
        # The reported table is rounded to three decimals, so allow one unit in that place.
        check(f"ligand {name} within 0.001 of the reported row",
              all(abs(r[f] - v) <= 1.01e-3 for f, v in zip(fields, reported)), True)
        double_rounded += [f"{name}.{f}" for f, v in zip(fields, reported) if round(r[f], 3) != v]
        # The metric rows must agree with the JSON they were derived from.
        stored = {n: v for n, v in conn.execute(
            "SELECT metric_name, value_float FROM metric m JOIN ligand l ON l.id = m.ligand_id WHERE l.name = ?", (name,))}
        check(f"ligand {name} metric rows match the raw output",
              (stored["predicted_pic50"], stored["binding_affinity"], stored["binding_probability"], stored["confidence"]),
              (r["predicted_pic50"], r["affinity_pred_value"], r["binder_probability"], r["confidence"]))

    # Three of the eighty reported cells sit one unit high in the last decimal: the agent
    # rounded a four-decimal intermediate a second time (2.1815 -> 2.182, 0.9375 -> 0.938,
    # 0.9435 -> 0.944), where the stored values are 2.18145, 0.937450 and 0.943475.
    check("cells the agent double-rounded", sorted(double_rounded),
          ["1522.complex_iplddt", "1522.iptm", "1527.complex_ipde"])

    ranked = sorted(rows, key=lambda r: -r["predicted_pic50"])
    check("rank order by predicted pIC50", [r["ligand"] for r in ranked], [n for n, *_ in BOLTZ2_REPORTED])
    # bfloat16-quantized regression output: 1522 and 1543 land on the same value.
    check("distinct affinity values among 10 ligands", len({r["affinity_pred_value"] for r in rows}), 9)
    # Affinity rank and binder-probability rank disagree at the top.
    check("highest binder probability", max(rows, key=lambda r: r["binder_probability"])["ligand"], "1721")
    check("ipTM equals ligand ipTM for every complex", all(r["iptm"] == r["ligand_iptm"] for r in rows), True)

    for i, r in enumerate(ranked, 1):
        r["rank"] = i
    write_csv("boltz2_affinity.csv", ranked,
              ["rank", "ligand", "smiles", "predicted_pic50", "pic50_6_minus_value", "affinity_pred_value",
               "binder_probability", "confidence", "ptm", "iptm", "ligand_iptm", "complex_plddt", "complex_iplddt",
               "complex_ipde", "complex_pde", "msa_status", "http_status", "structure"])


# The per-turn ablation table as the manuscript prints it:
# turn, calls/cost/latency with the database, then the same without it.
NODB_REPORTED = [
    (1,  11, 0.25, 84,   5,  0.14, 48),
    (2,  14, 0.37, 112,  5,  0.27, 77),
    (3,  5,  0.19, 42,   2,  0.13, 38),
    (4,  34, 0.78, 1153, 35, 2.03, 1128),
    (5,  15, 1.07, 501,  5,  1.22, 218),
    (6,  82, 5.55, 3897, 22, 4.76, 907),
    (7,  30, 2.42, 1100, 16, 2.62, 627),
    (8,  48, 2.55, 1049, 7,  1.46, 422),
    (9,  1,  0.21, 190,  1,  0.25, 119),
    (10, 63, 3.76, 2258, 5,  1.09, 368),
]


def stage_nodb_ablation():
    """Reproduce ten-turn subtotals and totals including successful Boltz-2 completions."""
    print("\nNo-database ablation (2026-09-18, analysis/nodb_cost_comparison.csv)")
    with open(NODB, newline="") as handle:
        rows = list(csv.DictReader(handle))

    check("turns compared", len(rows), 10)
    for turn, a_calls, a_cost, a_lat, b_calls, b_cost, b_lat in NODB_REPORTED:
        row = rows[turn - 1]
        check(f"turn {turn} model calls (db, no-db)",
              (int(row["db_llm_calls"]), int(row["nodb_llm_calls"])), (a_calls, b_calls))
        # The table rounds cost to cents and latency to whole seconds.
        check(f"turn {turn} cost USD (db, no-db)",
              (round(float(row["db_cost_usd"]), 2), round(float(row["nodb_cost_usd"]), 2)),
              (a_cost, b_cost))
        check(f"turn {turn} latency s (db, no-db)",
              (round(float(row["db_latency_seconds"])), round(float(row["nodb_latency_seconds"]))),
              (a_lat, b_lat))

    totals = lambda key: sum(float(r[key]) for r in rows)
    check("total model calls (db, no-db)",
          (int(totals("db_llm_calls")), int(totals("nodb_llm_calls"))), (303, 103))
    check("total cost USD (db, no-db)",
          (round(totals("db_cost_usd"), 2), round(totals("nodb_cost_usd"), 2)), (17.16, 13.97))
    check("total latency s (db, no-db)",
          (round(totals("db_latency_seconds")), round(totals("nodb_latency_seconds"))), (10387, 3952))

    # Four turns are cheaper with the database. Three are the bulk-data turns the
    # manuscript names; the fourth is turn 9, which calls no tool at all and answers
    # from context, and where the gap is USD 0.04.
    cheaper_with_db = [int(r["turn"]) for r in rows
                       if float(r["db_cost_usd"]) < float(r["nodb_cost_usd"])]
    check("turns cheaper with the database", cheaper_with_db, [4, 5, 7, 9])
    check("of those, the bulk-data turns",
          [t for t in cheaper_with_db if int(rows[t - 1]["db_tool_calls"]) > 0], [4, 5, 7])
    check("turn 9 makes no tool call in either configuration",
          (int(rows[8]["db_tool_calls"]), int(rows[8]["nodb_tool_calls"])), (0, 0))

    # The no-database completion continues its original conversation; the database
    # completion is separately archived as turn 12, after failed/empty recovery attempts.
    with open(ROOT / "log" / "nodb" / "run_index.csv", newline="") as handle:
        index = list(csv.DictReader(handle))
    check("no-database turns recorded", len(index), 11)
    check("no-database turns completed",
          sorted({r["turn_status"] for r in index}), ["completed"])
    check("eleventh turn is the Boltz-2 one that failed with the database",
          index[10]["prompt"], "f3_boltz2_affinity_incomplete")

    with open(ROOT / "log" / "run_index.csv", newline="") as handle:
        db_index = list(csv.DictReader(handle))
    resource_totals = []
    fields = ["configuration", "scope", "source_turns", "completed_executions",
              "total_cost_usd", "total_latency_seconds", "total_latency_hours", "total_tokens",
              "model_calls", "known_model_calls", "model_calls_complete"]
    for configuration, prefix, execution_index, completion_turn, history_path in [
        ("database", "db", db_index, "12", "log/boltz2_rerun_history.json"),
        ("no_database", "nodb", index, "11", "log/nodb/history.json"),
    ]:
        by_turn = {row["turn"]: row for row in execution_index}
        original = [by_turn[str(turn)] for turn in range(1, 11)]
        completion = by_turn[completion_turn]
        check(f"{configuration} completion status", completion["turn_status"], "completed")
        with open(ROOT / history_path) as handle:
            history = json.load(handle)
        check(f"{configuration} completion is in archived history",
              completion["turn_id"] in {turn["turn_id"] for turn in history["turns"]}, True)
        # Validate that the ten-turn comparison and independently exported run indexes
        # use the same executions and recorded totals before adding the completion.
        check(f"{configuration} ten-turn comparison matches execution index", all(
            Decimal(row[f"{prefix}_{comparison_key}"]) == Decimal(archived[index_key])
            for row, archived in zip(rows, original)
            for comparison_key, index_key in [
                ("cost_usd", "total_cost_usd"),
                ("latency_seconds", "latency_seconds"),
                ("total_tokens", "total_tokens"),
            ]
        ), True)
        original_calls = sum(int(row[f"{prefix}_llm_calls"]) for row in rows)
        completion_calls = int(completion["llm_call_count"]) if completion.get("llm_call_count") else None
        for scope, selected, model_calls, known_calls in [
            ("original_ten_turns", original, original_calls, original_calls),
            ("successful_boltz2_completion", [completion], completion_calls, completion_calls or 0),
            ("including_successful_boltz2", original + [completion],
             None if completion_calls is None else original_calls + completion_calls,
             original_calls + (completion_calls or 0)),
        ]:
            cost = sum(Decimal(row["total_cost_usd"]) for row in selected)
            latency = sum(Decimal(row["latency_seconds"]) for row in selected)
            tokens = sum(int(row["total_tokens"]) for row in selected)
            resource_totals.append({
                "configuration": configuration,
                "scope": scope,
                "source_turns": ";".join(row["turn"] for row in selected),
                "completed_executions": len(selected),
                "total_cost_usd": str(cost),
                "total_latency_seconds": str(latency),
                "total_latency_hours": f"{latency / Decimal(3600):.6f}",
                "total_tokens": tokens,
                "model_calls": model_calls,
                "known_model_calls": known_calls,
                "model_calls_complete": model_calls is not None,
            })
        expanded = resource_totals[-1]
        expected = {
            "database": ("17.660070", "10695.79", 16479165, None),
            "no_database": ("14.741756", "5143.41", 15464913, 106),
        }[configuration]
        check(f"{configuration} completed executions included", expanded["completed_executions"], 11)
        check(f"{configuration} expanded cost, latency, tokens, model calls",
              (expanded["total_cost_usd"], expanded["total_latency_seconds"],
               expanded["total_tokens"], expanded["model_calls"]), expected)
    write_csv("resource_totals.csv", resource_totals, fields)


def main():
    OUT.mkdir(exist_ok=True)
    conn = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    tested = load_tested(conn)
    stage_ingestion(conn, tested)
    stage_enrichment(conn, tested)
    stage_strategy(tested)
    stage_blinded_top50(conn, tested)
    stage_pose_recovery(conn, tested)
    stage_admet_triage(conn, tested)
    stage_generated(conn)
    stage_caveats(conn)
    stage_boltz2_rerun(conn)
    stage_nodb_ablation()
    print(f"\n{'all reported values reproduced' if not failures else f'{failures} MISMATCHES'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
