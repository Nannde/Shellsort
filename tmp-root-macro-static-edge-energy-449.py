"""UNREGISTERED diagnostic root prediction energy on SAME ordinary inputs.

All full words exact for tinyH; samples inputs atH4. No all-H bound.
"""
from itertools import permutations
from collections import defaultdict
from fractions import Fraction as F
from random import Random
import json

rng=Random(449)
for H in (2,3,4,5,6):
 N=2*H;words=tuple(permutations(range(H)));xs=list(permutations(range(N))) if H<=3 else []
 if H>=4:
  for _ in range(300):
   x=list(range(N));rng.shuffle(x);xs.append(tuple(x))
 best=F(-1);witness=None;cost=None
 for x in xs:
  means=defaultdict(int);W=0
  for word in words:
   a=list(x)
   for d in word:
    for i in range(H-d):
     j=H+i+d
     if a[i]>a[j]:
      means[a[i],i,j]+=1;means[a[j],i,j]-=1;a[i],a[j]=a[j],a[i];W+=1
  energy=sum((F(v,len(words))**2 for v in means.values()),F(0))
  if energy>best:best=energy;witness=x;cost=F(W,len(words))
 print(json.dumps(dict(H=H,static=str(best),perH=str(best/H),cost=str(cost),input=witness,scope='ALL inputsH<=3;300 sampledinputsH>=4, ALL words exact')),flush=True)
