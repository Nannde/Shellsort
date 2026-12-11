from scipy.optimize import linprog
from fractions import Fraction as F
from scratch_root_consecutive_gap_density_probe import graph
from scratch_root_density_affine_candidate import density,window
exec(open('scratch-agent-nonconsecutive-probe.py').read().split('for k in range')[0])
for k in range(3,8):
 for t in range(2,4):
  p=t*k-1;st,ed=graph(k,p)
  if len(st)>15000:continue
  fs=list(map(f,st));rate=density(window(k,p));q=-F(1,2*k**4);cu=F(1,12*k**4*p);lo=None;hi=None
  for u,v,g in ed:
   dx=[fs[v][j]-fs[u][j] for j in range(3)];req=F(g)-rate-q*dx[0]-cu*dx[1]
   if dx[2]>0:lo=max(lo,req/dx[2]) if lo is not None else req/dx[2]
   elif dx[2]<0:hi=min(hi,req/dx[2]) if hi is not None else req/dx[2]
   elif req>0:print('fail zero')
  print(k,t,p,'lo',lo,'hi',hi,'scaledlo',lo*6*k**5,'scaledhi',hi*6*k**5,flush=True)
