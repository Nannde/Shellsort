import importlib.util,json,math
s=importlib.util.spec_from_file_location('M','scratch-route-inverse-pressure-two-bank-forest.py');M=importlib.util.module_from_spec(s);s.loader.exec_module(M)
rows=[]
for old in json.load(open('scratch-route-inverse-pressure-two-bank-long-path.json')):
 q=old['q'];a=tuple(old['counts']);r=old['r'];C=M.T.build(q,q+1);B=dict(word=C['word'],phases=tuple((p['d'],p['start'],end,0)for p in C['phases']for end in(p['middle'],p['end'])))
 f,e,cp=M.M.field(a,r,B);assert f==old['fee']
 row=dict(q=q,fee=f,initial_forest_etas=e[0],final_forest_etas=e[-1],all_forest_checkpoints=e,checkpoint_indices=cp,counts=a,r=r)
 print({k:v for k,v in row.items()if k in('q','fee','initial_forest_etas','final_forest_etas')},flush=True);rows.append(row)
open('scratch-route-inverse-pressure-long-path-forest.json','w').write(json.dumps(rows,indent=2))
