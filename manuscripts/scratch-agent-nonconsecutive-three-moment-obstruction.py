from fractions import Fraction as F
from scipy.optimize import linprog
from scratch_root_consecutive_gap_density_probe import graph
from scratch_root_density_affine_candidate import window,density
import json
exec(open('scratch-agent-nonconsecutive-probe.py').read().split('for k in range')[0])
k,p=5,7
st,ed=graph(k,p);fs=list(map(f,st));rate=density(window(k,p))
rows=[[fs[v][j]-fs[u][j] for u,v,g in ed] for j in range(3)]
res=linprog([-float(F(g)-rate) for u,v,g in ed],A_eq=rows+[[1]*len(ed)],b_eq=[0,0,0,1],bounds=(0,None),method='highs')
terms=[]
for j,weight in enumerate(res.x):
 if weight>1e-8:
  u,v,g=ed[j];terms.append(dict(source=st[u],target=st[v],g=g,weight=str(F(float(weight)).limit_denominator(10000000)),delta=[fs[v][q]-fs[u][q] for q in range(3)]))
w=[F(term['weight']) for term in terms]
assert sum(w)==1
assert all(sum(weight*term['delta'][q] for weight,term in zip(w,terms))==0 for q in range(3))
excess=sum(weight*(term['g']-rate) for weight,term in zip(w,terms))
assert excess>0
result=dict(k=k,p=p,rate=str(rate),terms=terms,exact_weighted_excess=str(excess),scope='These edges rule out every real linear combination of U2,U3,V3 with mean allowance 23/5.')
print(json.dumps(result,indent=2));open('scratch-agent-nonconsecutive-three-moment-obstruction.json','w').write(json.dumps(result,indent=2)+'\n')
