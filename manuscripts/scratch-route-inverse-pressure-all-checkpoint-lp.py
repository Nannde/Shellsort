from importlib.util import spec_from_file_location,module_from_spec
from scipy.optimize import linprog
import numpy as np,json,math
s=spec_from_file_location('L','scratch-route-inverse-pressure-checkpoint-hook-lp.py');L=module_from_spec(s);s.loader.exec_module(L)
rows=[]
for q in [4,8,16,32]:
 B=L.P.W.build(q,q+1);B['phases']=tuple((q,t-1,t,0)for t in range(1,len(B['word'])+1));aa=L.states(q,q<=8,trials=700);A=[];F=[];witness=[]
 for a in aa:
  for r in range(q):
   b=list(a);b[r]+=1
   if not all(b[(s+q+1)%q]<=b[s]+(s+q+1)//q for s in range(q)):continue
   f,e,cp=L.field(a,r,B);A.append(e);F.append(f);witness.append((a,r))
 A=np.array(A);F=np.array(F);n=A.shape[1]
 so=linprog(np.r_[1.,np.zeros(n)],A_ub=np.c_[-np.ones(len(F)),-A],b_ub=-F,bounds=[(0,None)]+[(None,None)]*n,method='highs')
 assert so.success
 idx=int(np.argmax(F-A@so.x[1:]));out=dict(q=q,exact_state_set=q<=8,states=len(aa),edges=len(F),word=B['word'],price=so.x[0],normalized_price=so.x[0]/math.log(q+1),coefficients=so.x[1:].tolist(),witness_counts=witness[idx][0],witness_r=witness[idx][1],witness_fee=int(F[idx]),witness_etas=A[idx].tolist())
 print(out,flush=True);rows.append(out)
open('scratch-route-inverse-pressure-all-checkpoint-lp.json','w').write(json.dumps(rows,indent=2))

