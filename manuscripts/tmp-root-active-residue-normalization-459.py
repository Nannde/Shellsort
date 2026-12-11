"""UNREGISTERED actual q-sorted drift tests; no theorem from small cases."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from random import Random
import json
from scratch_root_retained_residue_reflection_budget import retained_residue_reflection_energy

def inputs(H,q):
    chains=[tuple(range(r,2*H,q)) for r in range(q)]
    def build(k,remaining,x):
        if k==q-1:
            y=list(x)
            for i,v in zip(chains[k],remaining):y[i]=v
            yield tuple(y);return
        for pick in combinations(remaining,len(chains[k])):
            y=list(x);S=set(pick)
            for i,v in zip(chains[k],pick):y[i]=v
            yield from build(k+1,tuple(v for v in remaining if v not in S),y)
    yield from build(0,tuple(range(2*H)),[None]*(2*H))

@lru_cache(None)
def price(x,q):
    rows=retained_residue_reflection_energy(x,q)['blocks'];H=len(x)//2
    out={};inc={}
    for b in rows:
        if b['energy']:
            a=b['leftResidue'];r=(H+b['rightOffsetResidue'])%q
            out.setdefault(a,[]).append(b['energy']);inc.setdefault(r,[]).append(b['energy'])
    u=sum((sum(v,F(0))/len(v) for v in out.values()),F(0))
    v=sum((sum(v,F(0))/len(v) for v in inc.values()),F(0))
    return u,v,min(u,v),sum((b['energy'] for b in rows),F(0))

def nextstate(x,d):
    H=len(x)//2;a=list(x);w=0
    for i in range(H-d):
        j=H+i+d
        if a[i]>a[j]:a[i],a[j]=a[j],a[i];w+=1
    return tuple(a),w

for H,q in ((3,3),(4,2),(4,3),(4,4),(5,3)):
    maxdrift=[F(0)]*3;witness=[None]*3;cases=0
    for x in inputs(H,q):
        before=price(x,q);drifts=[F(0)]*3
        for d in range(H):
            a,w=nextstate(x,d);p=price(a,q)
            for k in range(3):drifts[k]+=F(w,H)+F(p[k]-before[k],H)
        for k,v in enumerate(drifts):
            if v>maxdrift[k]:maxdrift[k]=v;witness[k]=x
        cases+=1
    print(json.dumps(dict(H=H,q=q,cases=cases,maximumDrifts=list(map(str,maxdrift)),witnesses=witness)),flush=True)
