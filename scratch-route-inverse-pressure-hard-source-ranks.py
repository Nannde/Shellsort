from importlib.util import spec_from_file_location,module_from_spec
import json,math
s=spec_from_file_location('L','scratch-route-inverse-pressure-checkpoint-hook-lp.py');L=module_from_spec(s);s.loader.exec_module(L)
rows=[]
for q in [16,32,64,128,256,512,1024]:
 B=L.P.W.build(q,q+1);v=L.P.W.H.hard_source(q);start=v;fees=[0]*q
 for g in B['word']:
  v,ev=L.P.W.H.matching(v,g)
  for r,s,left,right in ev:fees[right%q]+=1
 top=sorted(range(q),key=lambda k:fees[k],reverse=True)[:6];examples=[]
 for k in top:
  counts=[-((x-k)//q)for x in start];lo=min(counts);a=tuple(x-lo for x in counts);r=next(r for r,x in enumerate(start)if x%q==k)
  f,e,cp=L.field(a,r,B);assert f==fees[k]
  examples.append(dict(key=k,fee=f,initial_hook=e[0],residual=f-e[0],counts=a,r=r,checkpoint_etas=e,checkpoint_indices=cp))
 row=dict(q=q,total_moves=sum(fees),density=sum(fees)/q,max_keyfee=max(fees),examples=examples)
 print({k:v for k,v in row.items()if k!='examples'},flush=True);rows.append(row)
open('scratch-route-inverse-pressure-hard-source-ranks.json','w').write(json.dumps(rows,indent=2))
