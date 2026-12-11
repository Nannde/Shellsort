from importlib.util import spec_from_file_location,module_from_spec
import json,math
s=spec_from_file_location('L','scratch-route-inverse-pressure-checkpoint-hook-lp.py');L=module_from_spec(s);s.loader.exec_module(L)
rows=[]
for old in json.load(open('scratch-route-transport-fee-continuation-gray-hook-fiber.json')):
 q=old['q'];z=old['initial_chips'];a=[0]
 for r in range(1,q):a.append(a[-1]+1-z[r])
 assert z[0]==2+a[-1]-a[0]
 lo=min(a);a=tuple(x-lo for x in a)
 assert all(a[(s+q+1)%q]<=a[s]+(s+q+1)//q for s in range(q))
 b=list(a);b[0]+=1
 assert all(b[(s+q+1)%q]<=b[s]+(s+q+1)//q for s in range(q))
 B=L.P.W.build(q,q+1);f,etas,cp=L.field(a,0,B)
 row=dict(q=q,old_firstband_fee=old['fee'],static_wholeword_fee=f,checkpoint_indices=cp,checkpoint_hook_ratios=etas,initial_only_residual=(f-etas[0])/math.log(q+1),counts=a,r=0)
 print({k:v for k,v in row.items()if k!='counts'},flush=True);rows.append(row)
open('scratch-route-inverse-pressure-hard-transport-replay.json','w').write(json.dumps(rows,indent=2))
