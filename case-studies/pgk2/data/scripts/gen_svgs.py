import json
from pathlib import Path
DATA = Path(__file__).resolve().parent.parent
from rdkit import Chem
from rdkit.Chem import AllChem
from rdkit.Chem.Draw import rdMolDraw2D

pass_data = {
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

def gen_svg(smiles, size=260):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None
    AllChem.Compute2DCoords(mol)
    d = rdMolDraw2D.MolDraw2DSVG(size, size)
    opts = d.drawOptions()
    opts.clearBackground = False
    opts.bondLineWidth = 2
    rdMolDraw2D.PrepareAndDrawMolecule(d, mol)
    d.FinishDrawing()
    svg = d.GetDrawingText()
    # strip XML header, keep just <svg>...</svg>
    svg = svg.replace("<?xml version='1.0' encoding='iso-8859-1'?>\n", "")
    return svg

out = {}
for lig, smi in {**pass_data, **fail_data}.items():
    svg = gen_svg(smi)
    out[lig] = svg

with open(DATA / "ligand_svgs.json", "w") as f:
    json.dump(out, f)

print("generated", len(out), "svgs")
for k in list(out.keys())[:2]:
    print(k, out[k][:200])
