from random import Random
from math import log2
from itertools import permutations
from time import monotonic
import json

def gray(n):
 if n==1:return [0]
 c=gray(n//2);return [2*x for x in c]+[2*x+1 for x in c[::-1]]
def network(n):
 m=n//2
 return [(i,m+j) for d in gray(n) for i in range(m) if 0<=(j:=i+d-(m-1))<m]
def run(p,E):
 p=list(p);w=0
 for i,j in E:
  if p[i]>p[j]:p[i],p[j]=p[j],p[i];w+=1
 return w
rng=Random(871231)
rows=[]
for n in [4,8,16,32,64,128]:
 E=network(n);best=-1;bp=None
 if n<=8:
  for p in permutations(range(n)):
   w=run(p,E)
   if w>best:best=w;bp=p
 else:
  end=monotonic()+10
  while monotonic()<end:
   p=list(range(n));rng.shuffle(p);w=run(p,E)
   for it in range(n*60):
    i,j=rng.sample(range(n),2);p[i],p[j]=p[j],p[i];v=run(p,E)
    if v>=w or rng.random()<.001:w=v
    else:p[i],p[j]=p[j],p[i]
    if w>best:best=w;bp=tuple(p)
 row=dict(n=n,best=best,rho=best/n,logn=log2(n),source=bp)
 rows.append(row);print(row,flush=True)
open('scratch-route-inverse-pressure-biclique-samples.json','w').write(json.dumps(rows,indent=2))
