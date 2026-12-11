"""Finite local degree exploration only; no general-k theorem."""
from itertools import product
from math import comb
from fractions import Fraction
from scipy.optimize import linprog
import numpy as np
import json
from scratch_root_consecutive_gap_density_probe import graph
def probe(k,degree):
 states,edges=graph(k,k+1)
 powers=[p for p in product(range(degree+1),repeat=k-1) if 1<=sum(p)<=degree]
 def feat(a):
  x=[a[i]-a[-1] for i in range(k-1)]
  out=[]
  for p in powers:
   v=1
   for y,e in zip(x,p):v*=y**e
   out.append(v)
  out.extend(int(sum(a)%k==s) for s in range(1,k))
  return np.array(out,dtype=float)
 F=[feat(a) for a in states];n=len(F[0])
 A=np.array([list(F[i]-F[j])+[-1] for i,j,g in edges])
 b=np.array([-g for i,j,g in edges])
 c=np.zeros(n+1);c[-1]=1
 result=linprog(c,A_ub=A,b_ub=b,bounds=[(None,None)]*(n+1),method='highs')
 out=dict(k=k,degree=degree,states=len(states),features=n,status=result.message)
 if result.success:out.update(rate=str(Fraction(float(result.fun)).limit_denominator(10000)),true_rate=str(Fraction(k*k-1,6)))
 return out
if __name__=='__main__':
 for k in range(3,8):
  for d in (2,3):print(json.dumps(probe(k,d)),flush=True)
