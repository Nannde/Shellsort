from fractions import Fraction as F
from scipy.optimize import linprog
from math import gcd
from scratch_root_consecutive_gap_density_probe import graph
from scratch_root_density_affine_candidate import window,density
from scratch_root_cyclic_cubic_probe import feature
import json
results=[]
for k in range(3,8):
 for p in range(k+1,3*k+1):
  if gcd(k,p)!=1:continue
  st,ed=graph(k,p)
  if len(st)>13000:continue
  fs=list(map(feature,st));rate=density(window(k,p));m=len(fs[0])
  A=[[x-y for x,y in zip(fs[u],fs[v])] for u,v,g in ed];B=[float(rate-g) for u,v,g in ed]
  res=linprog([0]*m,A_ub=A,b_ub=B,bounds=[(None,None)]*m,method='highs')
  coeff=[F(float(x)).limit_denominator(1000000000) for x in res.x] if res.success else []
  exact=bool(res.success and all(sum(c*(fs[v][j]-fs[u][j]) for j,c in enumerate(coeff))>=g-rate for u,v,g in ed))
  row=dict(k=k,p=p,states=len(st),rate=str(rate),feasible=res.success,exact=exact,coeff=list(map(str,coeff)));results.append(row);print(json.dumps(row),flush=True)
open('scratch-agent-nonconsecutive-enriched-lp.json','w').write(json.dumps(results,indent=2)+'\n')
