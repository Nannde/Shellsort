"""UNREGISTERED exact small searches, no theorem from finite observations."""
from fractions import Fraction as F
from itertools import permutations
from collections import defaultdict
from random import Random
import json

rng=Random(450)
def energy(P,Q,edges,code):
 colors=tuple(sorted({c for i,j,c in edges}));means=[0]*len(edges);W=0;words=0
 for order in permutations(colors):
  x=list(code);D=[0]*len(edges)
  for c in order:
   for k,(i,j,cc) in enumerate(edges):
    if cc==c and x[i]>x[j]:
     D[k]=int(x[i]==1)-int(x[j]==1);x[i],x[j]=x[j],x[i]
  means=[u+v for u,v in zip(means,D)];W+=sum(d*d for d in D);words+=1
 return sum((F(v,words)**2 for v in means),F(0)),F(W,words),means,words
best=(F(0),None)
for P,Q in ((3,3),(4,4),(5,5)):
 for _ in range(2000):
  # Proper diagonal colors on selected arbitrary support (not FULLmacro).
  possible=[(i,P+j,(j-i)%P) for i in range(P) for j in range(Q)]
  E=[e for e in possible if rng.random()<.6]
  if not E:continue
  z=rng.randrange(P+Q);code=[rng.choice((0,2)) for _ in range(P+Q)];code[z]=1
  b,w,means,n=energy(P,Q,E,code)
  if b>best[0]:
   best=(b,(P,Q,E,code,w));print(json.dumps(dict(static=str(b),recourse=str(w),P=P,Q=Q,edges=E,code=code)),flush=True)
