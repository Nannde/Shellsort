"""Unregistered research on the actual degree-layer trace heap.

Exact finite linear-extension counts guide a possible common-history
fee; they are not evidence of an asymptotic complexity bound.
"""
from functools import lru_cache
import json
import random


def heap_data(x,allowed):
    n=len(x)
    pred=[0]*n
    for i in range(n):
        for j in range(n):
            if x[j]<x[i] and abs(i-j) not in allowed:
                pred[i]|=1<<j
    for i in sorted(range(n),key=x.__getitem__):
        for j in range(n):
            if pred[i]>>j&1:
                pred[i]|=pred[j]
    @lru_cache(None)
    def count(mask):
        if mask==(1<<n)-1:
            return 1
        return sum(count(mask|1<<i) for i in range(n)
                   if not mask>>i&1 and not pred[i]&~mask)
    pool=sum(x[i]>x[j] for i in range(n) for j in range(i+1,n)
             if not (pred[i]>>j&1 or pred[j]>>i&1))
    return count(0),pool


def sample(n,k,rng):
    parents={2**a*3**(k+1-a) for a in range(k+2)}
    old=[g for g in parents if g<n]
    pred=[{i-g for g in old if i>=g} for i in range(n)]
    unused=set(range(n)); assigned=set(); x=[None]*n
    for rank in range(n):
        ready=sorted(i for i in unused if pred[i]<=assigned)
        i=rng.choice(ready);x[i]=rank;unused.remove(i);assigned.add(i)
    return x


if __name__=='__main__':
    rng=random.Random(2919)
    stats={'nonunit_ext_increase':0,'nonunit_ext_decrease':0,
           'nonunit_ext_equal':0,'examples':[]}
    for n in (6,8,10):
        for k in (1,2,3):
            allowed={2**a*3**(k-a) for a in range(k+1)}
            for _ in range(30):
                x=sample(n,k,rng)
                for g in sorted(allowed,reverse=True):
                    if g>=n:
                        continue
                    before=x.copy();old=heap_data(x,allowed)
                    spans=[];used=set()
                    for i in range(n-g):
                        j=i+g
                        if x[i]>x[j]:
                            assert i not in used and j not in used
                            used.update((i,j));spans.append(x[i]-x[j])
                            x[i],x[j]=x[j],x[i]
                    new=heap_data(x,allowed)
                    if any(d>1 for d in spans):
                        sign='increase' if new[0]>old[0] else 'decrease' if new[0]<old[0] else 'equal'
                        stats['nonunit_ext_'+sign]+=1
                        if len(stats['examples'])<8 and sign!='equal':
                            stats['examples'].append({'n':n,'k':k,'g':g,
                                'input':before,'spans':spans,'old':old,'new':new})
    print(json.dumps(stats,indent=2))
