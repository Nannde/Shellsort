"""UNREGISTERED fixed input, exact WORD means; finite discovery only."""
from functools import lru_cache
from fractions import Fraction as F
from random import Random
import json

def run(H,trials):
 def step(x,d):
  a=list(x);w=0
  for i in range(H-d):
   j=H+i+d
   if a[i]>a[j]:a[i],a[j]=a[j],a[i];w+=1
  return tuple(a),w
 @lru_cache(None)
 def mean(x):
  b=[(a,w) for d in range(1,H) for a,w in [step(x,d)] if w]
  return sum((w+mean(a) for a,w in b),F(0))/len(b) if b else F(0)
 rng=Random(459000+H);best=(F(0),None)
 for z in range(trials):
  x=list(range(2*H));rng.shuffle(x)
  for i in range(H):
   if x[i]>x[H+i]:x[i],x[H+i]=x[H+i],x[i]
  # Also separated, consecutive numeric pairs at arbitrary physical order.
  if z%2:
   p=list(range(H));rng.shuffle(p);x=[2*v for v in p]+[2*v+1 for v in p]
  v=mean(tuple(x))
  if v>best[0]:best=(v,tuple(x))
  if v>H-1:print('COUNTER',H,str(v),x,flush=True);break
 print(json.dumps(dict(H=H,trials=z+1,best=str(best[0]),source=best[1],cache=str(mean.cache_info()))),flush=True)
for H,t in ((7,4000),(8,2500),(9,1200),(10,400),(12,50)):run(H,t)
