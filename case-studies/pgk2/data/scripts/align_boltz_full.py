from Bio.PDB import PDBParser, Superimposer
import warnings, json, numpy as np
warnings.filterwarnings("ignore")

from pathlib import Path
DATA = Path(__file__).resolve().parent.parent
PASS_ORDER = [1, 3, 4, 6, 7, 8, 13, 14, 15, 19, 20, 23, 24]

parser = PDBParser(QUIET=True)

with open(DATA / "run11_full_interactions.json") as f:
    run11_raw = json.load(f)

def ca_by_resnum(structure, chain_id="A"):
    out = {}
    for model in structure:
        for chain in model:
            if chain.id != chain_id:
                continue
            for res in chain:
                if "CA" in res:
                    out[res.id[1]] = res["CA"]
        break
    return out

def pdb_line(serial, name, resname, chain, resnum, x, y, z, element, hetero):
    rectype = "HETATM" if hetero else "ATOM  "
    return (f"{rectype}{serial:5d} {name:<4s} {resname:<3s} {chain}{resnum:4d}    "
            f"{x:8.3f}{y:8.3f}{z:8.3f}  1.00  0.00          {element:>2s}")

rmsd_report = {}

for lig in PASS_ORDER:
    ref = parser.get_structure("ref", str(DATA / "structures_diffdock" / f"ligand_{lig}_stripped.pdb"))
    mob = parser.get_structure("mob", str(DATA / "structures_boltz2" / f"boltz_ligand_{lig}.pdb"))

    ref_ca = ca_by_resnum(ref)
    mob_ca = ca_by_resnum(mob)
    common = sorted(set(ref_ca.keys()) & set(mob_ca.keys()))

    sup = Superimposer()
    sup.set_atoms([ref_ca[r] for r in common], [mob_ca[r] for r in common])
    rmsd_report[lig] = sup.rms
    rot, tran = sup.rotran
    rot = rot.astype("f")
    tran = tran.astype("f")

    all_mob_atoms = list(mob.get_atoms())
    sup.apply(all_mob_atoms)

    # write full aligned structure (protein + ligand)
    lines = []
    serial = 1
    for model in mob:
        for chain in model:
            for res in chain:
                het_flag = res.id[0].strip() != ""
                for atom in res:
                    x, y, z = atom.coord
                    name = atom.get_name()
                    elem = atom.element if atom.element else name[0]
                    lines.append(pdb_line(serial, name, res.resname, chain.id, res.id[1], x, y, z, elem, het_flag))
                    serial += 1
        break
    lines.append("END")
    with open(DATA / "structures_boltz2" / f"aligned_full_{lig}.pdb", "w") as f:
        f.write("\n".join(lines) + "\n")

    # ligand-only snippet (for overlay mode)
    lig_lines = [l for l in lines if l.startswith("HETATM")] + ["END"]
    with open(DATA / "structures_boltz2" / f"aligned_ligand_{lig}.pdb", "w") as f:
        f.write("\n".join(lig_lines) + "\n")

    # transform the run11 interaction coordinates into the same aligned frame
    raw_interactions = run11_raw.get(str(lig), [])
    aligned_lines = []
    for it in raw_interactions:
        ligcoo, protcoo = it.get("LIGCOO"), it.get("PROTCOO")
        if not ligcoo or not protcoo:
            continue
        lig_arr = np.dot(np.array(ligcoo, dtype="f"), rot) + tran
        prot_arr = np.dot(np.array(protcoo, dtype="f"), rot) + tran
        aligned_lines.append({
            "type": it.get("interaction_type"),
            "lig": lig_arr.tolist(),
            "prot": prot_arr.tolist(),
            "resnr": it.get("RESNR"),
            "restype": it.get("RESTYPE"),
        })
    with open(DATA / "structures_boltz2" / f"aligned_lines_{lig}.json", "w") as f:
        json.dump(aligned_lines, f)

    print(f"ligand {lig}: RMSD={sup.rms:.3f} Å, {len(lig_lines)-1} ligand atoms, {len(aligned_lines)} interaction lines transformed")

with open(DATA / "alignment_rmsd.json", "w") as f:
    json.dump(rmsd_report, f)
