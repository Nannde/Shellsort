"""Three-moment candidate for all-k cubic congestion potential."""
from fractions import Fraction
from scipy.optimize import linprog
import json
from scratch_root_consecutive_gap_density_probe import graph
def feature(a):
 k=len(a);b=[k*a[i]+i for i in range(k)]
 quad=cubic=0
 for d in range(1,k):
  quad+=d*(k-d)*sum((b[i]-b[(i+d)%k])**2 for i in range(k))
  cubic+=(k-2*d)*sum((b[i]-b[(i+d)%k])**3 for i in range(k))
 Z=[k*x-sum(b) for x in b]
 return [quad,cubic,sum(x**3 for x in Z)]
if __name__=='__main__':
 for k in range(3,9):
  st,ed=graph(k,k+1);F=[feature(a) for a in st]
  A=[[x-y for x,y in zip(F[i],F[j])]+[-1] for i,j,g in ed];B=[-g for i,j,g in ed]
  r=linprog([0,0,0,1],A_ub=A,b_ub=B,bounds=[(None,None)]*4,method='highs')
  print(json.dumps(dict(k=k,rate=str(Fraction(float(r.fun)).limit_denominator(1000000)),coeff=[str(Fraction(float(x)).limit_denominator(10**9)) for x in r.x])),flush=True)
