from math import gcd
from scratch_root_consecutive_gap_density_probe import mean,graph
from scratch_root_density_affine_candidate import window,density
for k in range(2,7):
 for p in range(2,3*k+1):
  if gcd(k,p)!=1:continue
  st,ed=graph(k,p)
  if len(st)>2000:continue
  mu=mean(k,p)['mean'];aff=str(density(window(k,p)))
  print(k,p,len(st),mu,aff,mu==aff,flush=True)
