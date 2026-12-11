"""Probe spatially invariant quadratic/cubic moment potentials."""
from fractions import Fraction
from scipy.optimize import linprog
import json
from scratch_root_consecutive_gap_density_probe import graph
def feature(a):
 k=len(a);b=[k*a[i]+i for i in range(k)];out=[]
 for d in range(1,k//2+1):out.append(sum((b[i]-b[(i+d)%k])**2 for i in range(k)))
 for d in range(1,(k-1)//2+1):out.append(sum((b[i]-b[(i+d)%k])**3 for i in range(k)))
 Z=[k*x-sum(b) for x in b];out.append(sum(x**3 for x in Z))
 return out
if __name__=='__main__':
 for k in range(3,8):
  st,ed=graph(k,k+1);n=len(feature(st[0]))
  A=[[x-y for x,y in zip(feature(st[i]),feature(st[j]))]+[-1] for i,j,g in ed];B=[-g for i,j,g in ed]
  r=linprog([0]*n+[1],A_ub=A,b_ub=B,bounds=[(None,None)]*(n+1),method='highs')
  print(json.dumps(dict(k=k,rate=str(Fraction(float(r.fun)).limit_denominator(1000)),coeff=[str(Fraction(float(x)).limit_denominator(1000000)) for x in r.x])),flush=True)
