from fractions import Fraction as F
from scipy.optimize import linprog
from scratch_root_consecutive_gap_density_probe import graph

def f(a):
 k=len(a);b=[k*a[i]+i for i in range(k)];U=V=0
 for d in range(1,k):
  ds=[b[i]-b[(i+d)%k] for i in range(k)]
  U+=d*(k-d)*sum(x*x for x in ds);V+=(k-2*d)*sum(x**3 for x in ds)
 Z=[k*x-sum(b) for x in b]
 return [U,V,sum(x**3 for x in Z)]
for k in range(2,7):
 for t in range(1,5):
  st,ed=graph(k,t*k+1)
  if len(st)>12000:continue
  fs=list(map(f,st));rate=F(t*(k*k-1),6)
  A=[[x-y for x,y in zip(fs[u],fs[v])] for u,v,g in ed];B=[float(rate-g) for u,v,g in ed]
  res=linprog([0]*3,A_ub=A,b_ub=B,bounds=[(None,None)]*3,method='highs')
  print(k,t,len(st),res.success,[str(F(float(x)).limit_denominator(100000000)) for x in res.x] if res.success else '',flush=True)
