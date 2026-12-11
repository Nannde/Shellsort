"""UNREGISTERED complete covered colors: exact finite roottrace minus2.
No all-H inequality from finite diagnostics. Numeric gates all retained.
"""
from itertools import permutations
from collections import defaultdict
from fractions import Fraction as F
from random import Random
import json

rng=Random(451)
def measure(x,P,Q,edges):
 colors=sorted({c for i,j,c in edges});words=tuple(permutations(colors));s=defaultdict(int);W=0
 for word in words:
  a=list(x)
  for c in word:
   for e,(i,j,cc) in enumerate(edges):
    if cc==c and a[i]>a[j]:
     s[a[i],e]+=1;s[a[j],e]-=1;a[i],a[j]=a[j],a[i];W+=1
 return sum((F(v,len(words))**2 for v in s.values()),F(0)),F(W,len(words))
for P,Q in ((2,2),(3,3),(4,4),(3,4)):
 E=tuple((i,P+j,(i+j)%max(P,Q)) for i in range(P) for j in range(Q))
 xs=permutations(range(P+Q)) if P+Q<=6 else (rng.sample(range(P+Q),P+Q) for _ in range(500))
 lo=None;hi=None;lowx=highx=None
 for x in xs:
  if not any(x[i]>x[P+j] for i in range(P) for j in range(Q)):continue
  S,W=measure(x,P,Q,E)
  if lo is None or S<lo:lo=S;lowx=x
  if hi is None or S>hi:hi=S;highx=x
 print(json.dumps(dict(P=P,Q=Q,minimum=str(lo),maximum=str(hi),lowInput=lowx,highInput=highx)),flush=True)
