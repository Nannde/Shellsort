from scratch_root_consecutive_gap_density_probe import graph
from scipy.optimize import linprog
from fractions import Fraction
import json
states,edges=graph(3,4)
for degree in (2,3,4):
 powers=[(i,j) for i in range(degree+1) for j in range(degree+1-i) if i+j]
 def feature(a):
  x=a[0]-a[2];y=a[1]-a[2]
  return [x**i*y**j for i,j in powers]+[int(sum(a)%3==1),int(sum(a)%3==2)]
 A=[[x-y for x,y in zip(feature(states[i]),feature(states[j]))]+[-1] for i,j,g in edges]
 B=[-g for i,j,g in edges]
 n=len(powers)+2
 r=linprog([0]*n+[1],A_ub=A,b_ub=B,bounds=[(None,None)]*(n+1),method='highs')
 out=dict(degree=degree,rate=str(Fraction(float(r.fun)).limit_denominator(1000)),coefficients=[])
 for i,v in enumerate(r.x):
  if abs(v)>1e-9:
   out['coefficients'].append((powers[i] if i<len(powers) else i,str(Fraction(float(v)).limit_denominator(1000))))
 print(json.dumps(out))
