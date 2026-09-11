#!/usr/bin/env python3
"""Independently recompute the p7 docked-vs-crystal ligand RMSDs.

These four RMSDs are the only numbers in the case study that no persisted tool
produced: the agent computed them inline with `repl_tool`, so they live in the
transcript alone. This script re-runs that protocol from the archived structures
and compares against the reported values.

The protocol is the agent's, kept deliberately: superpose the cocrystal chain onto
the cleaned 1L2S receptor on shared CA atoms (Kabsch), map docked pose to crystal
ligand through their maximum common substructure, and take the lowest RMSD over all
symmetry-equivalent MCS matches in both chains. Mappings covering less than 80% of
the docked heavy atoms are rejected. The archived source is
../log/tool_calls/06_p7_interaction_profiles.json, final repl_tool call.

Needs RDKit and NumPy; the rest of the package is standard library only.
"""

from __future__ import annotations

import math
import sqlite3
import sys
from pathlib import Path

import numpy as np
from rdkit import Chem, RDLogger
from rdkit.Chem import rdFMCS

RDLogger.DisableLog("rdApp.*")

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DB = DATA / "farmaco.db"
RUN_DIFFDOCK_COCRYSTAL = 8
CLEANED_RECEPTOR_STRUCTURE_ID = 52

# cocrystal PDB -> the docked ligand's DB id, and the RMSDs reported in the p7 turn.
REPORTED = {
    "9C6P": (131, 3.27, 3.06, 2),
    "9C81": (1145, 5.55, 5.55, 1),
    "9C84": (321, 0.87, 0.87, 1),
    "9DHL": (397, 2.76, 2.57, 7),
}


def parse_ca(path, chain):
    out = {}
    for ln in path.read_text().splitlines():
        if ln.startswith("ATOM") and ln[12:16].strip() == "CA" and ln[21] == chain:
            try:
                out[int(ln[22:26])] = np.array([float(ln[30:38]), float(ln[38:46]), float(ln[46:54])])
            except ValueError:
                pass
    return out


def kabsch(P, Q):
    """Rotation+translation taking P onto Q."""
    Pc, Qc = P.mean(0), Q.mean(0)
    C = (P - Pc).T @ (Q - Qc)
    V, _, Wt = np.linalg.svd(C)
    U = V @ np.diag([1, 1, np.sign(np.linalg.det(V @ Wt))]) @ Wt
    return U, Qc - Pc @ U


def ligand_block(path, chain):
    keep = [
        ln for ln in path.read_text().splitlines()
        if ln.startswith("HETATM") and ln[21] == chain and ln[17:20].strip() not in ("HOH", "WAT")
    ]
    return "\n".join(keep) + "\nEND\n"


def coords(mol):
    conf = mol.GetConformer()
    return np.array([list(conf.GetAtomPosition(i)) for i in range(mol.GetNumAtoms())])


def best_rmsd(dock, crystal, crystal_xyz):
    mcs = rdFMCS.FindMCS([dock, crystal], timeout=5, matchValences=False,
                         ringMatchesRingOnly=False, completeRingsOnly=False)
    patt = Chem.MolFromSmarts(mcs.smartsString)
    dock_xyz = coords(dock)
    best = math.inf
    for a in dock.GetSubstructMatches(patt, uniquify=True, maxMatches=100):
        for b in crystal.GetSubstructMatches(patt, uniquify=True, maxMatches=100):
            diff = dock_xyz[list(a)] - crystal_xyz[list(b)]
            best = min(best, math.sqrt(float((diff * diff).sum()) / len(a)))
    return best, mcs.numAtoms


def main():
    conn = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    receptor = DATA / conn.execute(
        "SELECT path FROM structure WHERE id = ?", (CLEANED_RECEPTOR_STRUCTURE_ID,)
    ).fetchone()[0]
    crystal_path = {
        pdb: DATA / path
        for pdb, path in conn.execute(
            "SELECT t.pdb, s.path FROM structure s JOIN target t ON t.id = s.target_id "
            "WHERE s.kind = 'protein_structure' AND t.pdb != '1L2S'"
        )
    }
    poses = {}
    for lid, rank, path in conn.execute(
        "SELECT ligand_id, rank, path FROM structure WHERE source_run_id = ? AND kind = 'ligand_docked_pose' "
        "ORDER BY ligand_id, rank",
        (RUN_DIFFDOCK_COCRYSTAL,),
    ):
        poses.setdefault(lid, []).append(DATA / path)

    receptor_ca = {ch: parse_ca(receptor, ch) for ch in "AB"}
    rows, failures = [], 0
    print(f"{'pdb':6} {'rank1':>7} {'best10':>7} {'best rank':>9}   reported")
    for pdb, (ligand_id, rep_rank1, rep_best, rep_best_rank) in REPORTED.items():
        pose_files = poses[ligand_id]
        n_heavy = Chem.SDMolSupplier(str(pose_files[0]), removeHs=True)[0].GetNumAtoms()
        vals = []
        for ch in "AB":
            crystal_ca = parse_ca(crystal_path[pdb], ch)
            shared = sorted(set(receptor_ca[ch]) & set(crystal_ca))
            P = np.array([crystal_ca[i] for i in shared])
            Q = np.array([receptor_ca[ch][i] for i in shared])
            U, t = kabsch(P, Q)
            ca_rmsd = math.sqrt(float((((P @ U + t) - Q) ** 2).sum()) / len(shared))
            crystal = Chem.MolFromPDBBlock(ligand_block(crystal_path[pdb], ch), sanitize=True,
                                           removeHs=True, proximityBonding=True)
            crystal_xyz = coords(crystal) @ U + t
            for rank, pose in enumerate(pose_files, 1):
                dock = Chem.SDMolSupplier(str(pose), removeHs=True)[0]
                rmsd, n_mcs = best_rmsd(dock, crystal, crystal_xyz)
                vals.append((rank, ch, rmsd, n_mcs, ca_rmsd, len(shared)))
        good = [v for v in vals if v[3] >= 0.8 * n_heavy]
        rank1 = min((v for v in good if v[0] == 1), key=lambda v: v[2])
        best = min(good, key=lambda v: v[2])
        ok = (round(rank1[2], 2), round(best[2], 2), best[0]) == (rep_rank1, rep_best, rep_best_rank)
        failures += not ok
        print(f"{pdb:6} {rank1[2]:7.2f} {best[2]:7.2f} {best[0]:9d}   "
              f"{rep_rank1:.2f} / {rep_best:.2f} / rank {rep_best_rank}  {'ok' if ok else 'MISMATCH'}")
        rows.append(
            f"{pdb},{ligand_id},{rank1[2]:.4f},{rank1[1]},{best[2]:.4f},{best[0]},{best[1]},"
            f"{rank1[3]},{n_heavy},{rank1[5]},{rank1[4]:.4f}"
        )

    out = ROOT / "analysis" / "pose_rmsd.csv"
    out.write_text(
        "cocrystal_pdb,ligand_id,rank1_rmsd_angstrom,rank1_chain,best_of_10_rmsd_angstrom,best_pose_rank,"
        "best_pose_chain,mcs_atoms,docked_heavy_atoms,ca_atoms_superposed,receptor_ca_rmsd_angstrom\n"
        + "\n".join(rows) + "\n"
    )
    print(f"\nwrote {out.relative_to(ROOT)}")
    print("all reported RMSDs reproduced" if not failures else f"{failures} MISMATCHES")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
