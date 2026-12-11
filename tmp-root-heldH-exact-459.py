"""UNREGISTERED exact coherent graph envelope vs actual numeric future."""
from fractions import Fraction as F
from functools import lru_cache
import json
H=6
edges=[(i,H+i+d,d) for d in range(H) for i in range(H-d)]
def step(x,d):
 a=list(x);w=0
 for i in range(H-d):
  j=H+i+d
  if a[i]>a[j]:a[i],a[j]=a[j],a[i];w+=1
 return tuple(a),w
@lru_cache(None)
def actual(x):
 branches=[(a,w) for d in range(H) for a,w in [step(x,d)] if w]
 return sum((w+actual(a) for a,w in branches),F(0))/len(branches) if branches else F(0)
def source(n):return tuple((n>>(4*i))&15 for i in range(2*H))
V={0:F(0)};arg={};reps={}
for line in open('tmp-root-heldH-graph-459-H6.tsv'):
 row=list(map(int,line.split()));mask=row[0];children=row[1:1+H];x=source(row[-1]);reps.setdefault(mask,x)
 branches=[]
 for d in range(H):
  w=sum(1 for e,(_,_,c) in enumerate(edges) if c==d and mask>>e&1)
  if w:branches.append(w+V[children[d]])
 val=sum(branches,F(0))/len(branches) if branches else F(0)
 if val>V.get(mask,F(-1)):V[mask]=val;arg[mask]=(x,children)
best=max(V,key=V.get);x=arg[best][0]
print(json.dumps(dict(graphMax=str(V[best]),graph=best,source=x,actual=str(actual(x))),ensure_ascii=False),flush=True)
for m in sorted(V,key=V.get,reverse=True)[:40]:
 x=arg[m][0];v=actual(x)
 print(json.dumps(dict(mask=m,robust=str(V[m]),actual=str(v),source=x)),flush=True)
print('cache',actual.cache_info())
