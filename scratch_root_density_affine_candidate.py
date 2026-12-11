"""Exact per-period inversion density of a saturated p-stable affine window."""
from fractions import Fraction
from math import gcd
import json
from scratch_root_consecutive_gap_density_probe import mean

def window(k,p):
 x=[0]*k
 for j in range(k):
  r=(j*p)%k;x[r]=j-k*((j*p)//k)
 return x
def density(x):
 k=len(x);count=0
 for r in range(k):
  for t in range(k):
   lo=0 if t>r else 1
   hi=(x[r]-x[t]-1)//k
   count+=max(0,hi-lo+1)
 return Fraction(count,k)
if __name__=='__main__':
 for k in range(2,6):
  for p in range(k+1,2*k+2):
   if gcd(k,p)!=1:continue
   x=window(k,p);rate=density(x);optimal=mean(k,p)
   print(json.dumps(dict(k=k,p=p,affine_density=str(rate),computed_max=optimal['mean'],matches=str(rate)==optimal['mean'],window=x)),flush=True)
