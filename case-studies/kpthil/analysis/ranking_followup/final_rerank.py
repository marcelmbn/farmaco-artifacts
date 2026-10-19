import csv,os
p='KpThiL_ranked_candidates.csv';r=list(csv.DictReader(open(p)));fields=list(r[0]);fields += ['ranking_tier','known_TPS_reference']
for x in r:
 fit=x['pocket_fit']=='True';cl=int(x['clash_atoms_experimental_dimer']);toxic=sum(float(x[k])>=0.8 for k in ('hERG_probability','AMES_probability','DILI_probability'));x['known_TPS_reference']=str(x['name']=='catalogue_003');x['ranking_tier']=('A_pocket_low_clash' if cl<=3 else 'B_pocket_dimer_clash') if fit else 'C_off_TPS_pocket'
 x['priority_score']=str(round(float(x['priority_score'])-1.8*toxic,3))
r.sort(key=lambda x:({'A_pocket_low_clash':0,'B_pocket_dimer_clash':1,'C_off_TPS_pocket':2}[x['ranking_tier']],-float(x['priority_score'])))
for i,x in enumerate(r,1):x['rank']=str(i)
with open(p,'w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(r)
print('re-ranked',len(r),'size',os.path.getsize(p));print('top 15',[(x['rank'],x['name'],x['ranking_tier'],x['priority_score']) for x in r[:15]])