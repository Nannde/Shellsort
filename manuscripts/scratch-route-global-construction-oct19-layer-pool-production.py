"""Literal complete degree-word pool production, fresh diagnostic only."""
import importlib.util
from pathlib import Path
from math import log
from random import Random

def load(name, file):
    spec=importlib.util.spec_from_file_location(name,Path(file))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

h=load('heap_locality','scratch-route-global-construction-oct19-layer-heap-locality.py')

def pool(x,d):
    return sum(x[i]>x[j] for i,j in h.incomparables(x,d))

def run(n,rng):
    x=list(range(n));rng.shuffle(x)
    best=(-1,None)
    for k in range((n-1).bit_length()-1,-1,-1):
        d=h.gaps(k)
        for g in sorted(d,reverse=True):
            if g>=n:continue
            before=pool(x,d);w=0;nonunit=0;excess=0;logspan=0
            old=x[:]
            used=set()
            for i in range(n-g):
                j=i+g
                if x[i]>x[j]:
                    assert i not in used and j not in used
                    used.update((i,j));delta=x[i]-x[j]
                    w+=1;nonunit+=delta>1;excess+=delta-1;logspan+=log(delta)
                    x[i],x[j]=x[j],x[i]
            after=pool(x,d)
            if nonunit:
                ratio=(after-before+w)/nonunit
                if ratio>best[0]:
                    best=(ratio,dict(n=n,k=k,g=g,w=w,nonunit=nonunit,
                        excess=excess,logspan=logspan,before=before,after=after,input=old))
            else:assert after-before==-w
    assert x==sorted(x)
    return best

if __name__=='__main__':
    rng=Random(19101987)
    for n in (16,32,64,128):
        ans=max((run(n,rng) for _ in range(30)),key=lambda z:z[0])
        print(ans,flush=True)
