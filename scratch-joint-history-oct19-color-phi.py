from itertools import permutations
from fractions import Fraction
from math import lcm
from random import Random

def phi(a,m,Q):
 ls=sorted(a[:m],reverse=True);rs=sorted(a[m:])
 return sum(Q//max(p+1,j+1) for p,x in enumerate(ls) for j,y in enumerate(rs) if x>y)
def batch(a,m,c):
 b=a[:];w=0
 for i in range(m):
  j=m+(i+c)%m
  if b[i]>b[j]:b[i],b[j]=b[j],b[i];w+=1
 return b,w
rng=Random(1919)
for m in (2,3,4,8):
 Q=lcm(*range(1,m+1));worst=None
 srcs=permutations(range(2*m)) if m<=4 else [rng.sample(range(2*m),2*m) for _ in range(10000)]
 for src in srcs:
  a=list(src);v=phi(a,m,Q);drop=0;w=0
  for c in range(m):
   b,t=batch(a,m,c);drop+=v-phi(b,m,Q);w+=t
  ratio=Fraction(drop,w*Q) if w else Fraction(100)
  if worst is None or ratio<worst[0]:worst=ratio,a,drop,w
 print(m,worst,flush=True)
