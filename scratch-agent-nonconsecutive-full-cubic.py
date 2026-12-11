from pathlib import Path
from itertools import combinations_with_replacement
from fractions import Fraction as F
from scipy.optimize import linprog
import sympy as s
from scratch_root_consecutive_gap_density_probe import graph
from scratch_root_density_affine_candidate import window,density
import json

def patterns(k):
 return sorted({min(tuple(sorted((x+i)%k for x in a)) for i in range(k)) for a in combinations_with_replacement(range(k),3)})
def fullfeature(a,pats):
 k=len(a);b=[k*a[i]+i for i in range(k)];Z=[k*x-sum(b) for x in b]
 return [sum((b[i]-b[(i+d)%k])**2 for i in range(k)) for d in range(1,k//2+1)]+[sum(Z[(i+x)%k]*Z[(i+y)%k]*Z[(i+z)%k] for i in range(k)) for x,y,z in pats]
results=[]
for k,p in [(5,7),(5,8),(5,12),(5,13),(7,9),(7,10),(7,11)]:
 pats=patterns(k);st,ed=graph(k,p);fs=[fullfeature(a,pats) for a in st]
 _,cols=s.Matrix(fs[:min(len(fs),400)]).rref();fs=[[v[j] for j in cols] for v in fs]
 rate=density(window(k,p));m=len(cols)
 A=[[x-y for x,y in zip(fs[u],fs[v])] for u,v,g in ed];B=[float(rate-g) for u,v,g in ed]
 res=linprog([0]*m,A_ub=A,b_ub=B,bounds=[(None,None)]*m,method='highs')
 coeff=[F(float(x)).limit_denominator(1000000000000) for x in res.x] if res.success else []
 exact=bool(res.success and all(sum(c*(fs[v][j]-fs[u][j]) for j,c in enumerate(coeff))>=g-rate for u,v,g in ed))
 if res.success and not exact:
  near=sorted(range(len(A)),key=lambda j:abs(sum(A[j][q]*res.x[q] for q in range(m))-B[j]))[:min(1000,len(A))]
  active=[(A[j],s.Rational((rate-ed[j][2]).numerator,(rate-ed[j][2]).denominator)) for j in near if abs(sum(A[j][q]*res.x[q] for q in range(m))-B[j])<1e-7]
  active += [([int(i==j) for i in range(m)],s.Integer(0)) for j in range(m) if abs(res.x[j])<1e-12]
  mat=s.Matrix([row for row,rhs in active]);_,ix=mat.T.rref()
  if len(ix)==m:
   sol=s.Matrix([active[j][0] for j in ix]).inv()*s.Matrix([active[j][1] for j in ix]);coeff=[F(int(v.p),int(v.q)) for v in sol]
   exact=all(sum(c*(fs[v][j]-fs[u][j]) for j,c in enumerate(coeff))>=g-rate for u,v,g in ed)
 row=dict(k=k,p=p,patterns=pats,columns=cols,rate=str(rate),feasible=res.success,exact=exact,coeff=list(map(str,coeff)));results.append(row)
 print(json.dumps(row),flush=True)
Path('scratch-agent-nonconsecutive-full-cubic.json').write_text(json.dumps(results,indent=2)+'\n')

