import json, html
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent
DELIV = DATA.parent

with open(DATA / "ligand_svgs.json") as f:
    svgs = json.load(f)

with open(DATA / "full_interaction_detail.json") as f:
    detail = json.load(f)

with open(DATA / "full_interactions_with_coords.json") as f:
    coords_detail = json.load(f)

with open(DATA / "diffdock_scores.json") as f:
    diffdock_scores = json.load(f)

with open(DATA / "3Dmol-min.js") as f:
    mol3d_js = f.read()

with open(DATA / "stage2_full_data.json") as f:
    stage2 = json.load(f)

with open(DATA / "admet_compact.json") as f:
    admet_data = json.load(f)

with open(DATA / "sa_scores.json") as f:
    sa_scores = json.load(f)

PASS_ORDER = [1, 3, 4, 6, 7, 8, 13, 14, 15, 19, 20, 23, 24]

TRIAGE = {
    1: {"category": "rescue", "why": [
        "Moderate PGK2 selectivity over PGK1 (ΔpIC50 +0.39)",
        "Decent overall ADMET relative to the set",
    ], "problem": "Unconstrained Boltz-2 did not independently find the same TYR242 contact (not a contradiction, just unconfirmed — see note above) — worth a targeted re-dock / pose audit rather than a hard pass"},
    3: {"category": "drop", "why": [
        "No real selectivity (ΔpIC50 -0.04)",
    ], "problem": "Boltz-2 did not independently confirm the TYR242 contact; combined with no selectivity, P-gp, hERG, DILI flags"},
    4: {"category": "drop", "why": [
        "Boltz-2 still retains the TYR242 H-bond",
    ], "problem": "Clearest PGK1-biased molecule in the set (ΔpIC50 -0.61) — good pocket binder, wrong selectivity direction"},
    6: {"category": "advance", "why": [
        "TYR242 H-bond independently confirmed by unguided Boltz-2 — a real positive signal",
        "Cleanest ADMET profile of the TYR242-confirmed group",
    ], "problem": "Weak PGK2 potency (pIC50 7.07) and essentially no selectivity (ΔpIC50 -0.10) — best viewed as a pocket-faithful anchor scaffold, not a selective lead yet"},
    7: {"category": "drop", "why": [], "problem": (
        "Manual expert structural review invalidates the Stage 1 TYR242 \"H-bond\": the acceptor "
        "oxygen's lone pairs do not point toward the donor, so no hydrogen bond is possible "
        "regardless of distance. Treated as never having had a validated TYR242 interaction at "
        "any stage. Boltz-2 independently also loses TYR242. Strongest negative reclassification "
        "in the set."
    )},
    8: {"category": "rescue", "why": [
        "Strong PGK2 bias (ΔpIC50 +0.55) and high PGK2 predicted potency (pIC50 8.97)",
    ], "problem": "Not independently confirmed by unguided Boltz-2 (inconclusive, not contradictory); poor solubility, high DILI"},
    13: {"category": "drop", "why": [], "problem": "No selectivity (ΔpIC50 -0.02) and no independent Boltz-2 confirmation; AMES, DILI, ClinTox concerns"},
    14: {"category": "rescue", "why": [
        "Very strong PGK2 structural metrics (confidence 0.958, pLDDT 0.961) and TYR242 independently confirmed by Boltz-2",
    ], "problem": "Slightly PGK1-favored (ΔpIC50 -0.20); poor solubility, high DILI — keep only as a pocket-valid, non-selective scaffold to optimize"},
    15: {"category": "rescue", "why": [
        "Numeric PGK2 bias (ΔpIC50 +0.41)",
    ], "problem": "Not independently confirmed by unguided Boltz-2, and lowest PGK2 Boltz confidence in the set (0.902); DILI high"},
    19: {"category": "advance", "why": [
        "Best Stage 2 PGK2 potency in the set (pIC50 9.223)",
        "TYR242 independently confirmed by unguided Boltz-2 — a real positive signal",
        "Modest PGK2 bias over PGK1 (ΔpIC50 +0.229)",
    ], "problem": "ADMET flags are heavy (hERG, AMES, DILI, ClinTox)"},
    20: {"category": "advance", "why": [
        "TYR242 independently confirmed by unguided Boltz-2",
        "Good PGK2 confidence, slight positive PGK2 selectivity (ΔpIC50 +0.065)",
        "Cleaner ADMET than ligand 19",
    ], "problem": "DILI flag remains high; TYR242 confirmation is hydrophobic only, not H-bond"},
    23: {"category": "drop", "why": [
        "TYR242 independently confirmed by Boltz-2 (hydrophobic)",
    ], "problem": "PGK1-biased (ΔpIC50 -0.24) with weak PGK2 potency (pIC50 6.87); AMES, DILI, poor solubility — the pocket-agreement doesn't offset the wrong-direction selectivity and ADMET risk"},
    24: {"category": "rescue", "why": [
        "Strongest numeric PGK2 selectivity in the set (ΔpIC50 +0.887)",
        "Strong confidence/pLDDT",
    ], "problem": "Not independently confirmed by unguided Boltz-2 (inconclusive, not contradictory); hERG, AMES, ClinTox flags"},
}

with open(DATA / "run11_full_interactions.json") as f:
    run11_raw = json.load(f)

with open(DATA / "alignment_rmsd.json") as f:
    alignment_rmsd = json.load(f)

with open(DATA / "ligand_pose_rmsd.json") as f:
    ligand_pose_rmsd = json.load(f)

def simplify_interactions(raw_list):
    simplified = []
    for it in raw_list:
        t = it.get("interaction_type")
        entry = {"type": t, "resnr": it.get("RESNR"), "restype": it.get("RESTYPE")}
        if t == "hbond":
            entry["dist"] = it.get("DIST_H-A")
            entry["sidechain"] = it.get("SIDECHAIN")
        elif t in ("hydrophobic", "halogen"):
            entry["dist"] = it.get("DIST")
        elif t == "pistacking":
            entry["dist"] = it.get("CENTDIST")
        simplified.append(entry)
    return simplified

def lines_from_raw(raw_list):
    lines = []
    for it in raw_list:
        ligcoo, protcoo = it.get("LIGCOO"), it.get("PROTCOO")
        if not ligcoo or not protcoo:
            continue
        lines.append({
            "type": it.get("interaction_type"),
            "lig": ligcoo, "prot": protcoo,
            "resnr": it.get("RESNR"), "restype": it.get("RESTYPE"),
        })
    return lines

TRIAGE_ORDER = {"advance": 0, "rescue": 1, "drop": 2}
TRIAGE_LABEL = {"advance": "Advance", "rescue": "Rescue / re-dock", "drop": "Drop"}
ADMET_RISK_KEYS = ["hERG", "AMES", "DILI", "ClinTox"]
ADMET_INFO_KEYS = ["HIA_Hou", "BBB_Martins"]

pass_smiles = {
    1: "O=C(O)CCCN1C(=O)c2ccccc2C1Cc1cnc2c(O)cccc2c1",
    3: "OC1=CNN(c2ccccc2)c2nc3c(cnn3Cc3ccccc3)c(O)c21",
    4: "COc1ccc(Nc2cn(C)[nH+]c2-c2cccc3[nH]c(=O)c(O)nc23)cc1",
    6: "O=c1cc[n+](CCCc2ccccc2)c2ccc(S(=O)(=O)O)ccc1-2",
    7: "CCOc1cccc(Nc2ccc3c(=O)n(C)c(=O)n(Cc4ccccc4)c3n2)c1",
    8: "O=c1nc(O)c2c(O)cccc2n1N=Cc1ccc2ncc3ccccc3c2c1",
    13: "Cc1[nH]c(=O)c2c(O)nc3[nH+]c4ncccc4cc3c2c1-c1ccccc1",
    14: "Oc1ncnc2nc(-c3ccc4ccccc4c3)c3nc4ccccc4n3c12",
    15: "Cc1cc(C(=O)Oc2ccc(C(=O)O)c3cc(O)cnc23)nn1-c1ccccc1",
    19: "Cc1cc2c(ccc3[nH]c(=O)c(N4CCC(N(C)C)C4)nc32)oc1=O",
    20: "Oc1ccc(Nc2nc[nH]c3nnc(-c4ccc(F)cc4)c2-3)cc1",
    23: "O=C1N=CC(=O)c2c1ncn2Cc1cccc2nc(-c3ccccc3)cnc12",
    24: "Oc1cccc2nc3c(OCCN4CCNCC4)cccc3nc12",
}

fail_data = {
    10: "O=C(O)CCC1=Nc2nccc3nc(C4CCC5(O)CCCCC45)nc(c23)O1",
    11: "O=C(Nc1ccccc1Cc1ccc(F)c(O)c1F)N1CCOc2ccccc2C1",
    12: "O=c1[nH]c(=O)n2nc(-c3ccccc3)[nH]c2c1-c1ccccc1.c1ccccc1",
    22: "Cc1nc2cc(-c3c(CC(F)C(=O)C(=O)O)[nH]c4ccccc34)ccc2[nH]1",
}

INTERACTION_LABELS = {
    "hbond": "H-bond",
    "hydrophobic": "Hydrophobic",
    "pistacking": "π-stacking",
    "halogen": "Halogen bond",
    "saltbridge": "Salt bridge",
    "waterbridge": "Water bridge",
    "pication": "π-cation",
    "metal": "Metal",
}

ligands = []
for lig in PASS_ORDER:
    d = detail[str(lig)]
    with open(DATA / "structures_diffdock" / f"ligand_{lig}_stripped.pdb") as f:
        pdb = f.read()
    tyr_lines = [it for it in d["interactions"] if it["resnr"] == 242 and it["restype"] == "TYR"]
    counts = {k: v for k, v in d["interaction_type_counts"].items() if v > 0}
    ligands.append({
        "id": lig,
        "smiles": pass_smiles[lig],
        "svg": svgs[str(lig)],
        "counts": counts,
        "interactions": d["interactions"],
        "tyr242": tyr_lines,
        "pdb": pdb,
        "total": d["interaction_count"],
        "diffdock_confidence": diffdock_scores[str(lig)]["rank1_confidence"],
    })

fails = []
for lig, smi in sorted(fail_data.items()):
    fails.append({"id": lig, "smiles": smi, "svg": svgs.get(str(lig), "")})

# ---- build per-card HTML ----

def badge_html(counts):
    out = []
    for k, v in counts.items():
        label = INTERACTION_LABELS.get(k, k)
        out.append(f'<span class="pill pill-{k}"><span class="pill-dot"></span>{label} ×{v}</span>')
    return "".join(out)

# Manual expert QC: interactions PLIP flagged geometrically that do not hold up on inspection.
# Distance/angle cutoffs alone did not catch this — it is an acceptor lone-pair orientation problem,
# which PLIP's donor-angle-only geometric model does not check.
MANUAL_QC_REJECTED = {
    (7, 242, "TYR"): (
        "Rejected on expert review: the acceptor oxygen's lone pairs are not oriented toward "
        "the donor, so no hydrogen bond is geometrically possible here — independent of the "
        "measured distance. PLIP's default hbond geometry check only evaluates the D-H⋯A "
        "angle from the donor side and does not model acceptor lone-pair directionality."
    ),
}

def interaction_rows(interactions, ligand_id):
    rows = []
    for it in sorted(interactions, key=lambda x: (x["restype"] != "TYR", x["resnr"] is None, x["resnr"])):
        is_tyr = it["restype"] == "TYR" and it["resnr"] == 242
        dist = it.get("dist", "–")
        qc_note = MANUAL_QC_REJECTED.get((ligand_id, it["resnr"], it["restype"]))
        row_cls = " class=\"tyr-row\"" if is_tyr else ""
        if qc_note:
            row_cls = " class=\"tyr-row rejected-row\""
        pill_extra = ' rejected-pill' if qc_note else ''
        rows.append(
            f'<tr{row_cls}><td>{html.escape(it["restype"] or "")}{it["resnr"] if it["resnr"] is not None else ""}</td>'
            f'<td><span class="pill pill-{it["type"]}{pill_extra} pill-sm"><span class="pill-dot"></span>{INTERACTION_LABELS.get(it["type"], it["type"])}</span></td>'
            f'<td class="num">{dist} Å</td></tr>'
        )
        if qc_note:
            rows.append(
                f'<tr class="qc-note-row"><td colspan="3">&#9888; {html.escape(qc_note)}</td></tr>'
            )
    return "".join(rows)

conf_values = [lig["diffdock_confidence"] for lig in ligands]
conf_min, conf_max = min(conf_values), max(conf_values)
conf_span = (conf_max - conf_min) or 1.0

n_reclassified = 0
card_sections = {}
for lig in ligands:
    valid_tyr_hits = [t for t in lig["tyr242"] if (lig["id"], 242, "TYR") not in MANUAL_QC_REJECTED]
    reclassified = bool(lig["tyr242"]) and not valid_tyr_hits

    tyr_summary = ""
    if valid_tyr_hits:
        types = sorted(set(t["type"] for t in valid_tyr_hits))
        dists = ", ".join(f'{t["dist"]}Å' for t in valid_tyr_hits)
        tyr_summary = f'TYR242 {" + ".join(INTERACTION_LABELS.get(t,t) for t in types)} · {dists}'
    elif reclassified:
        tyr_summary = 'No valid TYR242 contact — see flagged row below'
        n_reclassified += 1

    rows_html = interaction_rows(lig["interactions"], lig["id"])
    conf = lig["diffdock_confidence"]
    conf_pct = round(100 * (conf - conf_min) / conf_span)

    pass_pill = (
        '<span class="pass-pill rejected">TYR242 reclassified ✗</span>'
        if reclassified else
        '<span class="pass-pill">TYR242 ✓</span>'
    )
    card_cls = " reclassified" if reclassified else ""

    # --- Stage 2 block ---
    lig_id = lig["id"]
    b2 = stage2["boltz_pgk2"].get(str(lig_id), {})
    b1 = stage2["boltz_pgk1"].get(str(lig_id), {})
    delta_pic50 = b2["pic50"] - b1["pic50"]
    tyr_after_boltz = stage2["tyr_retention"].get(str(lig_id), [])
    admet = admet_data.get(str(lig_id), {})
    triage = TRIAGE[lig_id]
    cat = triage["category"]

    boltz_rows = "".join(f"""
              <tr><td>{name}</td><td class="num">{b["confidence"]:.3f}</td><td class="num">{b["plddt"]:.3f}</td><td class="num">{b["pic50"]:.2f}</td></tr>"""
        for name, b in (("PGK2", b2), ("PGK1", b1))
    )

    tyr_after_badge = (
        f'<span class="pill pill-{tyr_after_boltz[0]} pill-sm"><span class="pill-dot"></span>Independently confirmed ({", ".join(INTERACTION_LABELS.get(t,t) for t in tyr_after_boltz)})</span>'
        if tyr_after_boltz else
        '<span class="pill pill-lost pill-sm"><span class="pill-dot"></span>Not confirmed (unconstrained Boltz-2)</span>'
    )

    admet_pills = []
    for k in ADMET_RISK_KEYS:
        v = admet.get(k)
        if v is None:
            continue
        risk_cls = "admet-risk" if v > 0.5 else "admet-ok"
        admet_pills.append(f'<span class="admet-pill {risk_cls}">{k} {v:.2f}</span>')
    for k in ADMET_INFO_KEYS:
        v = admet.get(k)
        if v is None:
            continue
        admet_pills.append(f'<span class="admet-pill admet-info">{k.split("_")[0]} {v:.2f}</span>')

    sa_val = sa_scores[str(lig_id)]
    qed_val = admet.get("QED")
    sa_pct = round(100 * (10 - sa_val) / 9)  # inverted: fuller bar = easier to synthesize
    qed_pct = round(100 * qed_val) if qed_val is not None else 0

    why_html = "".join(f"<li>{html.escape(w)}</li>" for w in triage["why"])
    why_block = f'<ul class="why-list">{why_html}</ul>' if why_html else ""
    problem_block = f'<p class="triage-problem">{html.escape(triage["problem"])}</p>' if triage.get("problem") else ""

    card_sections.setdefault(cat, []).append(f"""
      <article class="card{card_cls}" data-ligand="{lig['id']}">
        <header class="card-head">
          <span class="lig-id">Ligand {lig['id']:02d}</span>
          <span class="triage-pill triage-{cat}">{TRIAGE_LABEL[cat]}</span>
        </header>
        <div class="card-body">
          <div class="depiction">{lig['svg']}</div>
          <div class="card-meta">
            <p class="smiles">{html.escape(lig['smiles'])}</p>
            <p class="tyr-line">Stage 1: {tyr_summary} {pass_pill}</p>
            <div class="score-row">
              <span class="score-label">DiffDock confidence</span>
              <span class="score-value">{conf:+.2f}</span>
              <div class="score-track"><div class="score-fill" style="width:{conf_pct}%"></div></div>
            </div>
            <div class="score-row">
              <span class="score-label">SA_Score (1=easy, 10=hard)</span>
              <span class="score-value">{sa_val:.2f}</span>
              <div class="score-track"><div class="score-fill" style="width:{sa_pct}%"></div></div>
            </div>
            <div class="score-row">
              <span class="score-label">QED</span>
              <span class="score-value">{qed_val:.3f}</span>
              <div class="score-track"><div class="score-fill" style="width:{qed_pct}%"></div></div>
            </div>
            <div class="pills">{badge_html(lig['counts'])}</div>
          </div>
        </div>
        <details class="card-interactions">
          <summary>Stage 1 protein contacts ({lig['total']})</summary>
          <table class="int-table">
            <thead><tr><th>Residue</th><th>Interaction</th><th>Distance</th></tr></thead>
            <tbody>{rows_html}</tbody>
          </table>
        </details>
        <div class="stage2-block">
          <p class="stage2-heading">Stage 2 — Boltz-2 co-folding &amp; selectivity</p>
          <table class="int-table stage2-table">
            <thead><tr><th>Target</th><th>Confidence</th><th>pLDDT</th><th>pIC50</th></tr></thead>
            <tbody>{boltz_rows}</tbody>
          </table>
          <div class="stage2-row">
            <span class="score-label">ΔpIC50 (PGK2 − PGK1)</span>
            <span class="score-value">{delta_pic50:+.3f}</span>
          </div>
          <div class="stage2-row">
            <span class="score-label">TYR242 after Boltz-2</span>
            {tyr_after_badge}
          </div>
          <div class="stage2-row">
            <span class="score-label">Ligand pose RMSD (vs DiffDock)</span>
            <span class="score-value">{ligand_pose_rmsd[str(lig_id)]:.2f} Å</span>
          </div>
          <div class="admet-pills">{"".join(admet_pills)}</div>
          {why_block}
          {problem_block}
        </div>
        <footer class="card-foot">
          <button class="view-btn" data-ligand="{lig['id']}">View 3D structures →</button>
          <span class="int-total">{lig['total']} contacts</span>
        </footer>
      </article>""")

# ---- residue contact frequency across all 13 passing ligands ----
from collections import defaultdict
residue_ligands = defaultdict(set)
residue_types = defaultdict(lambda: defaultdict(int))
for lig in ligands:
    for it in lig["interactions"]:
        key = (it["resnr"], it["restype"])
        residue_ligands[key].add(lig["id"])
        residue_types[key][it["type"]] += 1

freq_rows = sorted(residue_ligands.items(), key=lambda kv: -len(kv[1]))
n_pass = len(ligands)
freq_html_rows = []
for (resnr, restype), ligs in freq_rows:
    pct = round(100 * len(ligs) / n_pass)
    type_counts = residue_types[(resnr, restype)]
    dominant = max(type_counts.items(), key=lambda kv: kv[1])[0]
    type_pills = "".join(
        f'<span class="pill pill-{t} pill-sm"><span class="pill-dot"></span>{INTERACTION_LABELS.get(t,t)} ×{c}</span>'
        for t, c in sorted(type_counts.items(), key=lambda kv: -kv[1])
    )
    is_gate = resnr == 242 and restype == "TYR"
    row_cls = ' class="gate-row"' if is_gate else ""
    freq_html_rows.append(f"""
      <tr{row_cls}>
        <td class="freq-res">{restype}{resnr}{' <span class="gate-tag">gate</span>' if is_gate else ''}</td>
        <td class="freq-bar-cell"><div class="freq-bar-track"><div class="freq-bar-fill pill-{dominant}-bg" style="width:{pct}%"></div></div></td>
        <td class="num">{len(ligs)}/{n_pass}</td>
        <td>{type_pills}</td>
      </tr>""")
freq_table_html = "".join(freq_html_rows)

fail_rows = []
for f in fails:
    fail_rows.append(
        f'<li><span class="fail-id">Ligand {f["id"]:02d}</span>'
        f'<span class="fail-smiles">{html.escape(f["smiles"])}</span></li>'
    )

# JS data payload: id -> {pdb, interactions, smiles, tyr242 dist summary}
js_ligand_data = {}
for lig in ligands:
    raw_interactions = coords_detail.get(str(lig["id"]), [])
    lines = []
    for it in raw_interactions:
        ligcoo = it.get("LIGCOO")
        protcoo = it.get("PROTCOO")
        if not ligcoo or not protcoo:
            continue
        lines.append({
            "type": it.get("interaction_type"),
            "lig": ligcoo,
            "prot": protcoo,
            "resnr": it.get("RESNR"),
            "restype": it.get("RESTYPE"),
        })
    raw11 = run11_raw.get(str(lig["id"]), [])
    s2_interactions = simplify_interactions(raw11)
    with open(DATA / "structures_boltz2" / f"aligned_ligand_{lig['id']}.pdb") as f:
        aligned_boltz_ligand_pdb = f.read()
    with open(DATA / "structures_boltz2" / f"aligned_full_{lig['id']}.pdb") as f:
        aligned_full_pdb = f.read()
    with open(DATA / "structures_boltz2" / f"aligned_lines_{lig['id']}.json") as f:
        s2_lines = json.load(f)

    js_ligand_data[lig["id"]] = {
        "smiles": lig["smiles"],
        "stage1": {
            "pdb": lig["pdb"],
            "rows_html": interaction_rows(lig["interactions"], lig["id"]),
            "total": lig["total"],
            "lines": lines,
        },
        "stage2": {
            "pdb": aligned_full_pdb,
            "rows_html": interaction_rows(s2_interactions, lig["id"]),
            "total": len(s2_interactions),
            "lines": s2_lines,
        },
        "overlay": {
            "boltz_ligand_pdb": aligned_boltz_ligand_pdb,
            "rmsd": alignment_rmsd[str(lig["id"])],
            "ligand_rmsd": ligand_pose_rmsd[str(lig["id"])],
        },
    }

ligand_data_json = json.dumps(js_ligand_data)

html_out = f"""<title>PGK2 Docking Hits</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root {{
  --bg: #f6f4ec;
  --paper: #ffffff;
  --ink: #1c231f;
  --ink-soft: #4d5650;
  --line: #dcd6c6;
  --accent: #2f6f5e;
  --accent-ink: #163c31;
  --accent-soft: #dfe9e3;
  --gold: #b8860b;
  --fail-bg: #efe9dc;
  --danger: #b23a2e;
  --danger-ink: #7a2419;
  --danger-soft: #f3e2de;

  --c-hbond: #2e6fdb;
  --c-hydrophobic: #4c8a5e;
  --c-pistacking: #d98a2b;
  --c-halogen: #2fa6a6;
  --c-saltbridge: #b23a7a;
  --c-waterbridge: #6fa8c9;
  --c-pication: #7c5cd4;
  --c-metal: #8a8272;

  --font-display: 'Fraunces', 'Iowan Old Style', Georgia, serif;
  --font-body: 'IBM Plex Sans', -apple-system, sans-serif;
  --font-mono: 'IBM Plex Mono', ui-monospace, monospace;
}}

@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
    --bg: #12160f1a;
    --bg: #10140f;
    --paper: #181d17;
    --ink: #eae6d8;
    --ink-soft: #a9a690;
    --line: #303628;
    --accent: #5fae95;
    --accent-ink: #dff2e8;
    --accent-soft: #1e2f27;
    --gold: #d9a53a;
    --fail-bg: #1b1f18;
    --danger: #e0796b;
    --danger-ink: #f7d9d2;
    --danger-soft: #2e1712;
  }}
}}
:root[data-theme="dark"] {{
  --bg: #10140f;
  --paper: #181d17;
  --ink: #eae6d8;
  --ink-soft: #a9a690;
  --line: #303628;
  --accent: #5fae95;
  --accent-ink: #dff2e8;
  --accent-soft: #1e2f27;
  --gold: #d9a53a;
  --fail-bg: #1b1f18;
  --danger: #e0796b;
  --danger-ink: #f7d9d2;
  --danger-soft: #2e1712;
}}

* {{ box-sizing: border-box; }}
html {{ background: var(--bg); }}
body {{
  background: var(--bg);
  color: var(--ink);
  font-family: var(--font-body);
  line-height: 1.5;
  padding: 0 0 5rem;
  min-height: 100vh;
}}
::selection {{ background: var(--accent-soft); }}

.wrap {{ max-width: 74rem; margin: 0 auto; padding: 0 1.75rem; }}

header.hero {{
  border-bottom: 1px solid var(--line);
  padding: 3rem 0 2.25rem;
  background: linear-gradient(180deg, var(--accent-soft) 0%, transparent 100%);
}}
.eyebrow {{
  font-family: var(--font-mono);
  font-size: 0.72rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--accent-ink);
  background: var(--accent-soft);
  display: inline-block;
  padding: 0.3rem 0.65rem;
  border-radius: 3px;
  margin-bottom: 1rem;
}}
h1 {{
  font-family: var(--font-display);
  font-weight: 600;
  font-size: clamp(2rem, 4vw, 2.9rem);
  text-wrap: balance;
  margin: 0 0 0.6rem;
  color: var(--ink);
}}
.hero-sub {{
  max-width: 46rem;
  color: var(--ink-soft);
  font-size: 1.02rem;
}}
.hero-sub b {{ color: var(--ink); font-weight: 600; }}

.funnel {{
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 1rem;
  margin-top: 2rem;
}}
.funnel-step {{
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 6px;
  padding: 0.9rem 1rem 1rem;
}}
.funnel-n {{
  font-family: var(--font-display);
  font-size: 1.9rem;
  font-variant-numeric: tabular-nums;
  color: var(--ink);
  line-height: 1;
}}
.funnel-label {{
  font-size: 0.78rem;
  color: var(--ink-soft);
  margin-top: 0.35rem;
}}
.funnel-bar {{
  height: 5px;
  border-radius: 3px;
  background: var(--accent);
  margin-top: 0.6rem;
}}
.funnel-n-sub {{
  font-family: var(--font-mono);
  font-size: 1.05rem;
  color: var(--danger-ink);
  margin-left: 0.3rem;
}}

section.grid-section {{ padding: 2.75rem 0 1rem; }}
.section-head {{
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  margin-bottom: 1.4rem;
  gap: 1rem;
  flex-wrap: wrap;
}}
.section-head h2 {{
  font-family: var(--font-display);
  font-size: 1.5rem;
  margin: 0;
}}
.section-head p {{ color: var(--ink-soft); font-size: 0.9rem; margin: 0; }}

.card-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(19.5rem, 1fr));
  gap: 1.1rem;
}}
.card {{
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 10px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  transition: border-color 0.15s ease, transform 0.15s ease;
}}
.card:hover {{ border-color: var(--accent); }}
.card.reclassified {{ border-color: var(--danger); background: var(--danger-soft); }}
.card.reclassified:hover {{ border-color: var(--danger); }}
.card-head {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.75rem 1rem;
  border-bottom: 1px solid var(--line);
}}
.lig-id {{
  font-family: var(--font-mono);
  font-size: 0.82rem;
  color: var(--ink-soft);
  letter-spacing: 0.02em;
}}
.pass-pill {{
  font-family: var(--font-mono);
  font-size: 0.72rem;
  font-weight: 600;
  color: var(--accent-ink);
  background: var(--accent-soft);
  border-radius: 999px;
  padding: 0.2rem 0.6rem;
  white-space: nowrap;
}}
.pass-pill.rejected {{ color: #fff; background: var(--danger); }}

.triage-pill {{
  font-family: var(--font-mono);
  font-size: 0.7rem;
  font-weight: 600;
  border-radius: 999px;
  padding: 0.22rem 0.65rem;
  white-space: nowrap;
}}
.triage-advance {{ color: #fff; background: var(--accent); }}
.triage-rescue {{ color: #3a2c04; background: var(--gold); }}
.triage-drop {{ color: #fff; background: var(--danger); }}

.triage-group {{ margin-bottom: 2.2rem; }}
.triage-group-title {{
  font-family: var(--font-display);
  font-size: 1.2rem;
  display: flex;
  align-items: baseline;
  gap: 0.55rem;
  margin: 0 0 0.9rem;
  padding-bottom: 0.5rem;
  border-bottom: 2px solid var(--line);
}}
.triage-group-advance .triage-group-title {{ border-color: var(--accent); }}
.triage-group-rescue .triage-group-title {{ border-color: var(--gold); }}
.triage-group-drop .triage-group-title {{ border-color: var(--danger); }}
.triage-group-count {{
  font-family: var(--font-mono);
  font-size: 0.9rem;
  color: var(--ink-soft);
  font-weight: 400;
}}

.stage2-block {{
  padding: 0.9rem 1.15rem 1.1rem;
  border-top: 1px solid var(--line);
  background: var(--bg);
}}
.stage2-heading {{
  font-size: 0.72rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--ink-soft);
  font-family: var(--font-mono);
  margin: 0 0 0.6rem;
}}
.stage2-table {{ margin-bottom: 0.7rem; }}
.stage2-table th, .stage2-table td {{ padding: 0.3rem 0.5rem; }}
.stage2-row {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.6rem;
  font-size: 0.78rem;
  margin-bottom: 0.5rem;
}}
.pill-lost .pill-dot {{ background: var(--ink-soft); }}
.admet-pills {{ display: flex; flex-wrap: wrap; gap: 0.3rem; margin-bottom: 0.7rem; }}
.admet-pill {{
  font-family: var(--font-mono);
  font-size: 0.66rem;
  padding: 0.16rem 0.45rem;
  border-radius: 4px;
  white-space: nowrap;
}}
.admet-pill.admet-risk {{ background: var(--danger-soft); color: var(--danger-ink); }}
.admet-pill.admet-ok {{ background: var(--accent-soft); color: var(--accent-ink); }}
.admet-pill.admet-info {{ background: var(--paper); color: var(--ink-soft); border: 1px solid var(--line); }}
.why-list {{ margin: 0 0 0.5rem; padding-left: 1.1rem; font-size: 0.78rem; color: var(--ink); }}
.why-list li {{ margin-bottom: 0.2rem; }}
.triage-problem {{
  font-size: 0.78rem;
  color: var(--ink-soft);
  margin: 0;
  font-style: italic;
}}
.card-body {{ display: flex; gap: 1.1rem; padding: 1.1rem 1.15rem; flex: 1; }}
.depiction {{
  flex: 0 0 7.5rem;
  width: 7.5rem;
  height: 7.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  /* chemical structures are always drawn on a light ground, independent of page theme */
  background: #fbfaf3;
  border-radius: 6px;
  border: 1px solid #ddd6c0;
  padding: 0.3rem;
}}
.depiction svg {{ width: 100%; height: 100%; }}
.card-meta {{ flex: 1; min-width: 0; padding-top: 0.1rem; }}
.smiles {{
  font-family: var(--font-mono);
  font-size: 0.72rem;
  color: var(--ink-soft);
  word-break: break-all;
  margin: 0 0 0.6rem;
  line-height: 1.5;
}}
.tyr-line {{
  font-size: 0.8rem;
  color: var(--accent-ink);
  font-weight: 600;
  margin: 0 0 0.5rem;
}}
.score-row {{
  display: grid;
  grid-template-columns: auto auto 1fr;
  align-items: center;
  gap: 0.5rem;
  margin: 0 0 0.65rem;
}}
.score-label {{ font-size: 0.72rem; color: var(--ink-soft); white-space: nowrap; }}
.score-value {{
  font-family: var(--font-mono);
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--ink);
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
}}
.score-track {{ height: 5px; border-radius: 3px; background: var(--bg); border: 1px solid var(--line); overflow: hidden; }}
.score-fill {{ height: 100%; background: var(--accent); border-radius: 3px; }}
.pills {{ display: flex; flex-wrap: wrap; gap: 0.3rem; }}
.pill {{
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.68rem;
  font-family: var(--font-mono);
  padding: 0.18rem 0.5rem;
  border-radius: 999px;
  background: var(--bg);
  border: 1px solid var(--line);
  color: var(--ink-soft);
  white-space: nowrap;
}}
.pill-sm {{ font-size: 0.65rem; padding: 0.12rem 0.4rem; }}
.pill-dot {{ width: 6px; height: 6px; border-radius: 50%; flex: none; }}
.pill-hbond .pill-dot {{ background: var(--c-hbond); }}
.pill-hydrophobic .pill-dot {{ background: var(--c-hydrophobic); }}
.pill-pistacking .pill-dot {{ background: var(--c-pistacking); }}
.pill-halogen .pill-dot {{ background: var(--c-halogen); }}
.pill-saltbridge .pill-dot {{ background: var(--c-saltbridge); }}
.pill-waterbridge .pill-dot {{ background: var(--c-waterbridge); }}
.pill-pication .pill-dot {{ background: var(--c-pication); }}
.pill-metal .pill-dot {{ background: var(--c-metal); }}

.card-foot {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.7rem 1rem;
  border-top: 1px solid var(--line);
  background: var(--bg);
}}
.view-btn {{
  font-family: var(--font-body);
  font-size: 0.82rem;
  font-weight: 600;
  color: var(--accent-ink);
  background: none;
  border: none;
  cursor: pointer;
  padding: 0.2rem 0;
}}
.view-btn:hover {{ text-decoration: underline; }}
.view-btn:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 2px; }}
.int-total {{ font-size: 0.72rem; color: var(--ink-soft); font-family: var(--font-mono); }}

section.freq-section {{ padding: 2.75rem 0 0.5rem; }}
.freq-table-wrap {{ overflow-x: auto; border: 1px solid var(--line); border-radius: 10px; background: var(--paper); }}
.freq-table {{ width: 100%; border-collapse: collapse; font-size: 0.85rem; min-width: 32rem; }}
.freq-table th {{
  text-align: left;
  font-family: var(--font-mono);
  font-size: 0.68rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--ink-soft);
  padding: 0.7rem 1rem;
  border-bottom: 1px solid var(--line);
}}
.freq-table td {{ padding: 0.6rem 1rem; border-bottom: 1px solid var(--line); vertical-align: middle; }}
.freq-table tr:last-child td {{ border-bottom: none; }}
.freq-table tr.gate-row {{ background: var(--accent-soft); }}
.freq-res {{ font-family: var(--font-mono); font-weight: 600; white-space: nowrap; }}
.gate-tag {{
  font-family: var(--font-body);
  font-weight: 500;
  font-size: 0.62rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--accent-ink);
  background: var(--paper);
  border: 1px solid var(--accent);
  border-radius: 999px;
  padding: 0.05rem 0.4rem;
  margin-left: 0.4rem;
}}
.freq-bar-cell {{ width: 30%; min-width: 8rem; }}
.freq-bar-track {{ height: 8px; border-radius: 4px; background: var(--bg); border: 1px solid var(--line); overflow: hidden; }}
.freq-bar-fill {{ height: 100%; border-radius: 4px 0 0 4px; }}
.pill-hbond-bg {{ background: var(--c-hbond); }}
.pill-hydrophobic-bg {{ background: var(--c-hydrophobic); }}
.pill-pistacking-bg {{ background: var(--c-pistacking); }}
.pill-halogen-bg {{ background: var(--c-halogen); }}
.pill-saltbridge-bg {{ background: var(--c-saltbridge); }}
.pill-waterbridge-bg {{ background: var(--c-waterbridge); }}
.pill-pication-bg {{ background: var(--c-pication); }}
.pill-metal-bg {{ background: var(--c-metal); }}
.freq-table td:last-child {{ display: flex; flex-wrap: wrap; gap: 0.3rem; }}

.card-interactions {{ border-top: 1px solid var(--line); }}
.card-interactions summary {{
  cursor: pointer;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--accent-ink);
  padding: 0.6rem 1.15rem;
  list-style: none;
  display: flex;
  align-items: center;
  gap: 0.4rem;
}}
.card-interactions summary::-webkit-details-marker {{ display: none; }}
.card-interactions summary::before {{ content: '▸'; font-size: 0.7rem; transition: transform 0.15s ease; }}
.card-interactions[open] summary::before {{ transform: rotate(90deg); }}
.card-interactions .int-table {{ margin: 0 1.15rem 0.9rem; width: calc(100% - 2.3rem); }}

.fail-section {{
  margin-top: 2.5rem;
  padding: 1.4rem 1.5rem;
  background: var(--fail-bg);
  border: 1px solid var(--line);
  border-radius: 10px;
}}
.fail-section h3 {{
  font-family: var(--font-display);
  font-size: 1.05rem;
  margin: 0 0 0.2rem;
}}
.fail-section > p {{ color: var(--ink-soft); font-size: 0.85rem; margin: 0 0 0.9rem; }}
.fail-section ul {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 0.5rem; }}
.fail-section li {{
  display: flex;
  gap: 0.8rem;
  align-items: baseline;
  font-size: 0.8rem;
  flex-wrap: wrap;
}}
.fail-id {{ font-family: var(--font-mono); color: var(--ink-soft); flex: none; width: 5.5rem; }}
.fail-smiles {{ font-family: var(--font-mono); color: var(--ink-soft); word-break: break-all; }}

footer.page-foot {{
  margin-top: 3rem;
  padding-top: 1.5rem;
  border-top: 1px solid var(--line);
  color: var(--ink-soft);
  font-size: 0.78rem;
}}

/* modal */
.modal-backdrop {{
  position: fixed; inset: 0;
  background: rgba(10, 12, 9, 0.55);
  display: none;
  align-items: center;
  justify-content: center;
  z-index: 50;
  padding: 1.5rem;
}}
.modal-backdrop.open {{ display: flex; }}
.modal {{
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 12px;
  width: min(64rem, 100%);
  max-height: min(42rem, 92vh);
  display: flex;
  overflow: hidden;
  box-shadow: 0 20px 60px rgba(0,0,0,0.35);
}}
.modal-viewer {{ flex: 1.4; position: relative; background: #0d1210; min-width: 0; }}
.modal-viewer .viewer-canvas {{ position: absolute; inset: 0; }}
.modal-side {{
  flex: 1;
  padding: 1.3rem 1.4rem;
  overflow-y: auto;
  border-left: 1px solid var(--line);
  min-width: 16rem;
}}
.modal-side h3 {{ font-family: var(--font-display); margin: 0 0 0.2rem; font-size: 1.3rem; }}
.modal-close {{
  position: absolute;
  top: 0.7rem; right: 0.7rem;
  background: rgba(20,20,20,0.55);
  color: #fff;
  border: none;
  width: 2rem; height: 2rem;
  border-radius: 50%;
  cursor: pointer;
  font-size: 1rem;
  line-height: 1;
  z-index: 2;
}}
.modal-smiles {{
  font-family: var(--font-mono);
  font-size: 0.7rem;
  color: var(--ink-soft);
  word-break: break-all;
  margin: 0 0 1rem;
}}
.stage-tabs {{ display: flex; gap: 0.4rem; margin-bottom: 0.9rem; }}
.stage-tab {{
  flex: 1;
  font-family: var(--font-body);
  font-size: 0.76rem;
  font-weight: 600;
  padding: 0.45rem 0.5rem;
  border-radius: 6px;
  border: 1px solid var(--line);
  background: var(--bg);
  color: var(--ink-soft);
  cursor: pointer;
}}
.stage-tab.active {{ background: var(--accent); border-color: var(--accent); color: #fff; }}
.overlay-note {{
  font-size: 0.78rem;
  color: var(--ink-soft);
  background: var(--bg);
  border: 1px solid var(--line);
  border-radius: 6px;
  padding: 0.6rem 0.75rem;
  margin: 0 0 1rem;
}}
.overlay-note b {{ color: var(--ink); }}
.lines-toggle {{
  display: flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.78rem;
  color: var(--ink-soft);
  margin-bottom: 0.9rem;
  cursor: pointer;
}}
.lines-toggle input {{ accent-color: var(--accent); }}
.legend {{ display: flex; flex-wrap: wrap; gap: 0.4rem; margin-bottom: 1rem; }}
.int-table {{ width: 100%; border-collapse: collapse; font-size: 0.78rem; }}
.int-table th {{
  text-align: left;
  font-family: var(--font-mono);
  font-size: 0.65rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--ink-soft);
  padding: 0.3rem 0.4rem;
  border-bottom: 1px solid var(--line);
}}
.int-table td {{ padding: 0.35rem 0.4rem; border-bottom: 1px solid var(--line); }}
td.num {{ font-family: var(--font-mono); text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }}
.int-table tr.tyr-row {{ background: var(--accent-soft); }}
.int-table tr.tyr-row td:first-child {{ font-weight: 700; }}
.int-table tr.rejected-row {{ background: var(--danger-soft); }}
.int-table .rejected-pill {{ text-decoration: line-through; opacity: 0.7; }}
.int-table tr.qc-note-row td {{
  font-size: 0.72rem;
  color: var(--danger-ink);
  background: var(--danger-soft);
  padding: 0.5rem 0.4rem 0.7rem;
  line-height: 1.45;
}}
.viewer-hint {{
  font-size: 0.68rem;
  color: var(--ink-soft);
  position: absolute;
  bottom: 0.6rem; left: 0.8rem;
  background: rgba(20,20,20,0.5);
  color: #cfd8d1;
  padding: 0.25rem 0.5rem;
  border-radius: 4px;
  z-index: 2;
}}

@media (max-width: 760px) {{
  .funnel {{ grid-template-columns: repeat(2, 1fr); }}
  .modal {{ flex-direction: column; max-height: 92vh; }}
  .modal-viewer {{ height: 46vh; flex: none; }}
  .modal-side {{ border-left: none; border-top: 1px solid var(--line); }}
}}
</style>

<div class="wrap">
  <header class="hero">
    <span class="eyebrow">PGK2 · co-crystal pocket · v10 pilot run · Stage 1 + Stage 2 complete</span>
    <h1>13 Molecules Triaged: {len(card_sections.get("advance", []))} Advance, {len(card_sections.get("rescue", []))} Rescue, {len(card_sections.get("drop", []))} Drop</h1>
    <p class="hero-sub">25 <i>de novo</i> molecules were generated at the PGK2 co-crystal pocket, filtered, docked with DiffDock, and screened with PLIP for a <b>Tyr242</b> interaction (Stage 1). The 13 that passed were then co-folded with Boltz-2 against both <b>PGK2</b> and <b>PGK1</b>, re-checked for pocket occupancy, and profiled with ADMET-AI (Stage 2). On expert visual review, Ligand&nbsp;07's Stage 1 "H-bond" was rejected as geometrically invalid (the acceptor oxygen's lone pairs do not point at the donor) — it is treated as never having had a validated TYR242 interaction, consistent with Boltz-2 independently losing that contact too.</p>
    <div class="funnel">
      <div class="funnel-step"><div class="funnel-n">25</div><div class="funnel-label">Generated</div><div class="funnel-bar" style="width:100%"></div></div>
      <div class="funnel-step"><div class="funnel-n">24</div><div class="funnel-label">Valid after normalization</div><div class="funnel-bar" style="width:96%"></div></div>
      <div class="funnel-step"><div class="funnel-n">17</div><div class="funnel-label">Passed cheap filters &amp; docked</div><div class="funnel-bar" style="width:68%"></div></div>
      <div class="funnel-step"><div class="funnel-n">{n_pass}<span class="funnel-n-sub">→{n_pass - n_reclassified}</span></div><div class="funnel-label">Passed TYR242 gate (automated → reviewed)</div><div class="funnel-bar" style="width:52%; background:var(--gold);"></div></div>
    </div>
  </header>

  <section class="freq-section">
    <div class="section-head">
      <h2>Protein contact frequency</h2>
      <p>Residues on PGK2 contacted across all 13 passing poses</p>
    </div>
    <div class="freq-table-wrap">
      <table class="freq-table">
        <thead><tr><th>Residue</th><th>Prevalence</th><th>Ligands</th><th>Interaction types</th></tr></thead>
        <tbody>{freq_table_html}</tbody>
      </table>
    </div>
  </section>

  <section class="grid-section">
    <div class="section-head">
      <h2>Stage 1 + Stage 2 integrated triage</h2>
      <p>Click a structure to open its Stage 1 docking pose in 3D</p>
    </div>
    <p class="overlay-note">
      <b>Reading Boltz-2 agreement correctly:</b> Boltz-2's co-folding has no pocket-conditioning input,
      so it places each ligand wherever its own model prefers across the whole protein surface — it was
      never told about the co-crystal pocket or Tyr242. Because of that asymmetry, <b>agreement between
      DiffDock (pocket-guided) and Boltz-2 (unguided) is a meaningful positive signal</b> — an independent,
      unguided method converging on the same site — while <b>disagreement is inconclusive, not
      contradictory evidence</b> against the DiffDock pose. Note also that "TYR242 retained" (a binary
      contact check) and "ligand pose RMSD" (a continuous, whole-molecule measure) are different signals:
      a molecule can keep its Tyr242 anchor while the rest of the scaffold reorients, so the two do not
      always track each other in this set.
    </p>
    {"".join(
        f'''<div class="triage-group triage-group-{cat}">
          <h3 class="triage-group-title">{TRIAGE_LABEL[cat]} <span class="triage-group-count">{len(card_sections.get(cat, []))}</span></h3>
          <div class="card-grid">{"".join(card_sections.get(cat, []))}</div>
        </div>'''
        for cat in ("advance", "rescue", "drop")
    )}

    <div class="fail-section">
      <h3>4 molecules did not pass</h3>
      <p>Docked successfully but PLIP found no interaction with Tyr242 in the rank-1 pose.</p>
      <ul>
        {''.join(fail_rows)}
      </ul>
    </div>
  </section>

  <footer class="page-foot">
    Target: human PGK2, chain A &middot; Docking: DiffDock (rank 1 pose) &middot; Interaction analysis: PLIP &middot; Generated by pocketxmol_sample at the co-crystal pocket (radius 8.0 Å).
    <br>"DiffDock confidence" is DiffDock's own model-confidence score for the pose (higher = more confident), not a physical binding energy or affinity; the progress bar scales relative to the min/max within this set of 13.
  </footer>
</div>

<div class="modal-backdrop" id="modal">
  <div class="modal">
    <div class="modal-viewer">
      <div class="viewer-canvas" id="viewer-canvas"></div>
      <div class="viewer-hint">drag to rotate &middot; scroll to zoom</div>
      <button class="modal-close" id="modal-close" aria-label="Close">&#10005;</button>
    </div>
    <div class="modal-side">
      <h3 id="modal-title">Ligand</h3>
      <p class="modal-smiles" id="modal-smiles"></p>
      <div class="stage-tabs" id="stage-tabs">
        <button class="stage-tab active" data-stage="stage1">Stage 1 · DiffDock</button>
        <button class="stage-tab" data-stage="stage2">Stage 2 · Boltz-2 PGK2</button>
        <button class="stage-tab" data-stage="overlay">Overlay</button>
      </div>
      <label class="lines-toggle"><input type="checkbox" id="lines-toggle" checked> Show interaction lines</label>
      <p class="overlay-note" id="overlay-note" hidden></p>
      <div class="legend" id="modal-legend"></div>
      <p class="stage2-heading">Stage 1 · DiffDock contacts</p>
      <table class="int-table">
        <thead><tr><th>Residue</th><th>Interaction</th><th>Distance</th></tr></thead>
        <tbody id="modal-rows-stage1"></tbody>
      </table>
      <p class="stage2-heading">Stage 2 · Boltz-2 PGK2 contacts</p>
      <table class="int-table">
        <thead><tr><th>Residue</th><th>Interaction</th><th>Distance</th></tr></thead>
        <tbody id="modal-rows-stage2"></tbody>
      </table>
    </div>
  </div>
</div>

<script>
{mol3d_js}
</script>
<script>
const LIGAND_DATA = {ligand_data_json};
const INTERACTION_COLORS = {{
  hbond: '#2e6fdb', hydrophobic: '#4c8a5e', pistacking: '#d98a2b',
  halogen: '#2fa6a6', saltbridge: '#b23a7a', waterbridge: '#6fa8c9',
  pication: '#7c5cd4', metal: '#8a8272'
}};

let viewer = null;
let currentLigandId = null;
let currentStage = 'stage1';
let sharedView = null;
const backdrop = document.getElementById('modal');
const canvasEl = document.getElementById('viewer-canvas');

function ensureViewer() {{
  if (!viewer) {{
    viewer = window.$3Dmol.createViewer(canvasEl, {{ backgroundColor: '#0d1210' }});
  }}
  return viewer;
}}

function updateLegendAndTables(ligData) {{
  document.getElementById('modal-rows-stage1').innerHTML = ligData.stage1.rows_html;
  document.getElementById('modal-rows-stage2').innerHTML = ligData.stage2.rows_html;

  const activeData = ligData[currentStage === 'overlay' ? 'stage1' : currentStage];
  const seen = new Set();
  const legendEl = document.getElementById('modal-legend');
  legendEl.innerHTML = '';
  Object.keys(INTERACTION_COLORS).forEach(function(k) {{
    if (activeData.rows_html.indexOf('pill-' + k + ' ') !== -1 || activeData.rows_html.indexOf('pill-' + k + '"') !== -1) seen.add(k);
  }});
  seen.forEach(function(k) {{
    const span = document.createElement('span');
    span.className = 'pill pill-' + k;
    span.innerHTML = '<span class="pill-dot"></span>' + k;
    legendEl.appendChild(span);
  }});
}}

function openLigand(id) {{
  currentLigandId = id;
  currentStage = 'stage1';
  sharedView = null;
  document.querySelectorAll('.stage-tab').forEach(function(t) {{
    t.classList.toggle('active', t.getAttribute('data-stage') === 'stage1');
  }});
  document.getElementById('modal-title').textContent = 'Ligand ' + String(id).padStart(2, '0');
  document.getElementById('modal-smiles').textContent = LIGAND_DATA[id].smiles;
  renderStage();
  backdrop.classList.add('open');
}}

function renderStage() {{
  const ligData = LIGAND_DATA[currentLigandId];
  if (!ligData) return;
  const isOverlay = currentStage === 'overlay';
  document.getElementById('overlay-note').hidden = !isOverlay;

  updateLegendAndTables(ligData);

  const v = ensureViewer();
  if (sharedView) {{ sharedView = v.getView(); }}
  v.clear();
  v.removeAllShapes();

  if (isOverlay) {{
    const stage1 = ligData.stage1;
    const overlay = ligData.overlay;
    document.getElementById('overlay-note').innerHTML =
      'Boltz-2 protein was superposed onto the DiffDock/crystal frame (Cα alignment, protein RMSD <b>' +
      overlay.rmsd.toFixed(2) + ' Å</b>) so both ligand poses can be compared directly. ' +
      'Ligand pose RMSD (whole molecule, in the shared frame): <b>' + overlay.ligand_rmsd.toFixed(2) + ' Å</b>. ' +
      '<span style="color:#4c8a5e">■</span> DiffDock pose &nbsp; <span style="color:#c2469a">■</span> Boltz-2 pose';

    v.addModel(stage1.pdb, 'pdb');
    v.addModel(overlay.boltz_ligand_pdb, 'pdb');
    v.setStyle({{model: 0, hetflag: false}}, {{cartoon: {{color: '#2f6f5e', opacity: 0.85}}}});
    v.setStyle({{model: 0, hetflag: true}}, {{stick: {{colorscheme: 'greenCarbon', radius: 0.16}}}});
    v.setStyle({{model: 1}}, {{stick: {{colorscheme: 'magentaCarbon', radius: 0.16}}}});
    applyContactStyle(v, 0, stage1.lines);
    v.setStyle({{model: 0, resn: 'TYR', resi: 242}}, {{cartoon: {{color: '#b8860b'}}, stick: {{colorscheme: 'yellowCarbon', radius: 0.13}}}});
    v.addResLabels({{model: 0, resn: 'TYR', resi: 242}}, {{fontSize: 13, backgroundColor: '#b8860b', backgroundOpacity: 0.85, fontColor: '#1c1200'}});
    drawInteractionLines(v, stage1);
  }} else {{
    const data = ligData[currentStage];
    v.addModel(data.pdb, 'pdb');
    v.setStyle({{hetflag: false}}, {{cartoon: {{color: '#2f6f5e', opacity: 0.92}}}});
    v.setStyle({{hetflag: true}}, {{stick: {{colorscheme: 'greenCarbon', radius: 0.18}}}});
    applyContactStyle(v, null, data.lines);
    v.setStyle({{resn: 'TYR', resi: 242}}, {{cartoon: {{color: '#b8860b'}}, stick: {{colorscheme: 'yellowCarbon', radius: 0.15}}}});
    v.addResLabels({{resn: 'TYR', resi: 242}}, {{fontSize: 13, backgroundColor: '#b8860b', backgroundOpacity: 0.85, fontColor: '#1c1200'}});
    drawInteractionLines(v, data);
  }}

  if (sharedView) {{
    v.setView(sharedView);
  }} else {{
    v.zoomTo(isOverlay ? {{model: 0, hetflag: true}} : {{hetflag: true}});
    v.zoom(isOverlay ? 0.5 : 0.55, 300);
  }}
  v.render();
  sharedView = v.getView();
}}

function applyContactStyle(v, modelIdx, lines) {{
  const contactResi = Array.from(new Set((lines || []).map(function(l) {{ return l.resnr; }})));
  if (!contactResi.length) return;
  const sel = modelIdx === null ? {{resi: contactResi, hetflag: false}} : {{model: modelIdx, resi: contactResi, hetflag: false}};
  v.setStyle(sel, {{
    cartoon: {{color: '#2f6f5e', opacity: modelIdx === null ? 0.92 : 0.85}},
    stick: {{colorscheme: 'whiteCarbon', radius: 0.12}}
  }});
}}

function drawInteractionLines(v, data) {{
  const showLines = document.getElementById('lines-toggle').checked;
  if (!showLines) return;
  (data.lines || []).forEach(function(line) {{
    const color = INTERACTION_COLORS[line.type] || '#999999';
    const start = {{x: line.lig[0], y: line.lig[1], z: line.lig[2]}};
    const end = {{x: line.prot[0], y: line.prot[1], z: line.prot[2]}};
    v.addCylinder({{start: start, end: end, radius: 0.07, color: color, dashed: true, fromCap: 1, toCap: 1}});
  }});
}}

document.querySelectorAll('.view-btn').forEach(function(btn) {{
  btn.addEventListener('click', function() {{
    openLigand(parseInt(btn.getAttribute('data-ligand'), 10));
  }});
}});

document.querySelectorAll('.stage-tab').forEach(function(tab) {{
  tab.addEventListener('click', function() {{
    if (tab.classList.contains('active')) return;
    currentStage = tab.getAttribute('data-stage');
    document.querySelectorAll('.stage-tab').forEach(function(t) {{
      t.classList.toggle('active', t === tab);
    }});
    renderStage();
  }});
}});

document.getElementById('lines-toggle').addEventListener('change', function() {{
  if (currentLigandId === null || !viewer) return;
  viewer.removeAllShapes();
  const ligData = LIGAND_DATA[currentLigandId];
  const data = currentStage === 'overlay' ? ligData.stage1 : ligData[currentStage];
  drawInteractionLines(viewer, data);
  viewer.render();
}});

document.getElementById('modal-close').addEventListener('click', function() {{
  backdrop.classList.remove('open');
}});
backdrop.addEventListener('click', function(e) {{
  if (e.target === backdrop) backdrop.classList.remove('open');
}});
document.addEventListener('keydown', function(e) {{
  if (e.key === 'Escape') backdrop.classList.remove('open');
}});
</script>
"""

out_path = DELIV / "pgk2_docking_hits.html"
with open(out_path, "w") as f:
    f.write(html_out)

print("wrote", out_path, len(html_out), "bytes")
