import sqlite3,json,csv,collections,numpy as np,os
class cKDTree:
 def __init__(self,points):self.xyz=np.asarray(points)
 def query(self,points):
  pts=np.atleast_2d(points); dd=np.sqrt(((pts[:,None,:]-self.xyz[None,:,:])**2).sum(axis=2)); idx=dd.argmin(axis=1);return dd[np.arange(len(idx)),idx],idx
 def query_ball_point(self,point,dist):return np.where(((self.xyz-point)**2).sum(axis=1)<=dist*dist)[0]

from rdkit import Chem,DataStructs
from rdkit.Chem import AllChem
c=sqlite3.connect('file:farmaco.db?mode=ro',uri=True);c.row_factory=sqlite3.Row
refca={};refprot=[];tps=[]
for line in open('KpThiL_refine_011.pdb'):
 if line[:6].strip() not in ('ATOM','HETATM') or line[76:78].strip() in ('H','D'):continue
 try: xyz=np.array([float(line[i:i+8]) for i in (30,38,46)]);num=int(line[22:26]);chain=line[21];res=line[17:20].strip()
 except ValueError:continue
 if line.startswith('ATOM') and chain=='A' and line[12:16].strip()=='CA':refca[num]=xyz
 if line.startswith('ATOM') and chain in ('A','B'):refprot.append((chain,num,res,xyz))
 if res=='TPS' and chain=='A':tps.append(xyz)
tree=cKDTree([x[3] for x in refprot]);tc=np.mean(tps,axis=0);ttree=cKDTree(tps)
paths={x['ligand_id']:x['path'] for x in c.execute('SELECT ligand_id,path FROM structure WHERE source_run_id=5')}
met=collections.defaultdict(dict)
for x in c.execute('SELECT ligand_id,metric_name,value_float,value_str,value_bool FROM metric WHERE ligand_id IS NOT NULL AND run_id IN (1,2,3,4,5)'):
 met[x['ligand_id']][x['metric_name']]=next((x[k] for k in ('value_float','value_str','value_bool') if x[k] is not None),None)
adm={x['ligand_id']:json.loads(x['data'])['prediction'] for x in c.execute('SELECT ligand_id,data FROM result WHERE run_id=4')}
ligs=list(c.execute('SELECT id,name,smiles FROM ligand ORDER BY id'))
canon=collections.defaultdict(list);fps={};bad=[]
for l in ligs:
 mol=Chem.MolFromSmiles(l['smiles'])
 if mol is None:bad.append(l['id']);continue
 canon[Chem.MolToSmiles(mol,isomericSmiles=True)].append(l['id'])
 fps[l['id']]=AllChem.GetMorganGenerator(radius=2,fpSize=2048).GetFingerprint(mol)
def cif(path):
 ca={};lp=[];pp=[];started=False
 for ln in open(path):
  if ln.startswith('_atom_site.group_PDB'):started=True
  if started and ln.startswith(('ATOM ','HETATM ')):
   a=ln.split()
   if a[2] in ('H','D'):continue
   xyz=np.array([float(v) for v in a[10:13]])
   if a[0]=='ATOM':
    pp.append(xyz)
    if a[3]=='CA':ca[int(a[6])]=xyz
   else:lp.append(xyz)
  elif started and ln.startswith('#') and lp:break
 return ca,np.array(lp),np.array(pp)
rows=[]
for l in ligs:
 i=l['id'];m=met[i];a=adm[i];ca,lig,prot=cif(paths[i]);common=sorted(set(ca)&set(refca));p=np.array([ca[n] for n in common]);q=np.array([refca[n] for n in common]);p0=p.mean(0);q0=q.mean(0);u,s,vt=np.linalg.svd((p-p0).T@(q-q0));rot=u@np.diag([1,1,np.linalg.det(u@vt)])@vt
 rmsd=float(np.sqrt(np.mean(np.sum(((p-p0)@rot+q0-q)**2,axis=1))))
 aligned=(lig-p0)@rot+q0;cent=float(np.linalg.norm(aligned.mean(0)-tc));overlap=float(np.mean(ttree.query(aligned)[0]<=5));within=float(np.mean(np.linalg.norm(aligned-tc,axis=1)<=10));dist,ind=tree.query(aligned);clash=int(np.sum(dist<2));modelclash=int(np.sum(cKDTree(prot).query(lig)[0]<2));contacts=collections.defaultdict(set)
 for pt in aligned:
  for ix in tree.query_ball_point(pt,4.2):
   ch,n,res,_=refprot[ix];contacts[ch].add(f'{res}{n}')
 risk=sum(float(a.get(x,0))>=0.5 for x in ('hERG','AMES','DILI','CYP1A2_Veith','CYP2C19_Veith','CYP2C9_Veith','CYP2D6_Veith','CYP3A4_Veith'))
 alert=sum(float(v or 0) for k,v in m.items() if k.startswith('structural_alert_') and k.endswith('_count') and not k.startswith('structural_alert_pains_'))
 pic=float(m['predicted_pic50']);sol=float(a['Solubility_AqSolDB']);per=float(a['Caco2_Wang']);pocket=cent<9 and overlap>=0.30 and len(contacts['A'])>=2
 score=2.2*max(0,min(pic-4,2.8))+1.2*float(m['binding_probability'])+0.9*float(m['ligand_iptm'])+2.3*pocket+0.5*overlap-0.25*cent/10-0.5*min(clash,5)-0.9*(not pocket)-0.45*max(0,-sol-4)-0.3*max(0,-per-5.5)-0.35*risk-0.2*min(alert,4)+0.8*(m.get('origin')=='enamine_catalogue')
 rows.append(dict(ligand_id=i,name=l['name'],smiles=l['smiles'],origin=m.get('origin'),vendor_id=m.get('vendor_id',''),parent_name=m.get('parent_name',''),boltz_pic50=round(pic,3),boltz_estimated_ic50_uM=round(10**(6-pic),3),boltz_binder_probability=round(m['binding_probability'],3),boltz_confidence=round(m['confidence'],3),boltz_ligand_iptm=round(m['ligand_iptm'],3),receptor_ca_rmsd_A=round(rmsd,2),tps_centroid_distance_A=round(cent,2),tps_atom_overlap_fraction=round(overlap,3),fraction_within_10A_of_tps_centroid=round(within,3),pocket_fit=pocket,chainA_contacts=';'.join(sorted(contacts['A'])),chainB_contacts=';'.join(sorted(contacts['B'])),clash_atoms_experimental_dimer=clash,clash_atoms_predicted_monomer=modelclash,MolWt=round(m['MolWt'],1),MolLogP=round(m['MolLogP'],2),TPSA=round(m['TPSA'],1),solubility_logM=round(sol,2),caco2_log_cm_s=round(per,2),pampa_probability=round(a['PAMPA_NCATS'],3),hepatocyte_clearance_pred=round(a['Clearance_Hepatocyte_AZ'],2),microsome_clearance_pred=round(a['Clearance_Microsome_AZ'],2),cyp3a4_inhibition_probability=round(a['CYP3A4_Veith'],3),max_CYP_inhibition_probability=round(max(a[x] for x in ('CYP1A2_Veith','CYP2C19_Veith','CYP2C9_Veith','CYP2D6_Veith','CYP3A4_Veith')),3),hERG_probability=round(a['hERG'],3),AMES_probability=round(a['AMES'],3),DILI_probability=round(a['DILI'],3),PAINS_count=sum(int(m.get('structural_alert_'+x+'_count',0)) for x in ('pains_a','pains_b','pains_c')),nonPAINS_alert_count=int(alert),risk_count=risk,priority_score=round(score,3),structure_path=paths[i]))
rows.sort(key=lambda x:x['priority_score'],reverse=True)
for ix,x in enumerate(rows):
 x['rank']=ix+1;x['nearest_prior_tanimoto']=round(max([DataStructs.TanimotoSimilarity(fps[x['ligand_id']],fps[y['ligand_id']]) for y in rows[:ix]] or [0]),2)
 x['action']='catalogue: verify stock and order' if x['origin']=='enamine_catalogue' else ('generated: synthesis and pose validation required' if x['origin']=='pocketxmol' else 'route proposed: verify synthesis and availability')
with open('KpThiL_ranked_candidates.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['rank']+[k for k in rows[0] if k!='rank']);w.writeheader();w.writerows(rows)
print('counts',len(rows),'bad',bad,'canondups',[v for v in canon.values() if len(v)>1],'ref_ca',len(refca),'TPS centroid',tc,'pocket passes',sum(x['pocket_fit'] for x in rows),'low clash pocket',sum(x['pocket_fit'] and x['clash_atoms_experimental_dimer']==0 for x in rows),'rmsd median',np.median([x['receptor_ca_rmsd_A'] for x in rows]))
for x in rows[:25]:print(x['rank'],x['ligand_id'],x['name'],x['origin'],x['boltz_pic50'],x['boltz_binder_probability'],x['tps_centroid_distance_A'],x['tps_atom_overlap_fraction'],x['pocket_fit'],x['clash_atoms_experimental_dimer'],x['chainB_contacts'][:65],x['solubility_logM'],x['caco2_log_cm_s'],x['hERG_probability'],x['AMES_probability'],x['DILI_probability'],x['nonPAINS_alert_count'],x['priority_score'])
print('OUTPUT',os.path.abspath('KpThiL_ranked_candidates.csv'))
