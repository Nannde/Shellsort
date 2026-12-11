"""Paid deferral of a matching a-sort until a common d-chain endpoint.

Actual arbitrary inputs; local rank metric includes cross-child changes.
No frozen validator or audit is called.
"""
import json
from itertools import permutations
from random import Random
from collections import Counter
from scratch_root_oct27_gray_prefix_module import execute


def cmp_distance(x,y):
    assert sorted(x)==sorted(y)
    return sum((x[i]<x[j]) != (y[i]<y[j])
               for i in range(len(x)) for j in range(i+1,len(x)))


def inspect(entry,a,d,suffix):
    n=len(entry)
    assert a%d==0 and a>d
    t=a//d
    assert suffix[-1]==d and all(g%d==0 for g in suffix)
    assert all(entry[i]<entry[i+h] for h in (2*a,3*a) for i in range(max(0,n-h)))
    repaired=entry[:]
    repair=execute(repaired,[a])
    distance=cross=0
    for r in range(d):
        x,y=entry[r::d],repaired[r::d]
        D=cmp_distance(x,y)
        internal=sum((x[i]<x[j]) != (y[i]<y[j])
                     for i in range(len(x)) for j in range(i+1,len(x)) if i%t==j%t)
        R=D-internal
        assert 0<=R<=2*(t-1)*len(x)
        distance+=D;cross+=R
    assert distance==repair['moves']+cross
    direct=entry[:]
    postponed=dict(moves=0,comparisons=0,scans=0)
    completed=dict(moves=0,comparisons=0,scans=0)
    prefix_checks=0
    for g in suffix:
        f=execute(direct,[g]);h=execute(repaired,[g])
        for metric in f:
            postponed[metric]+=f[metric];completed[metric]+=h[metric]
        remaining=sum(cmp_distance(direct[r::d],repaired[r::d]) for r in range(d))
        assert abs(postponed['moves']-completed['moves'])<=distance-remaining
        assert abs(postponed['comparisons']-completed['comparisons'])<=distance-remaining
        assert postponed['moves']-repair['moves']-completed['moves']<=cross-remaining
        prefix_checks+=1
    assert direct==repaired
    dw=postponed['moves']-repair['moves']-completed['moves']
    dc=postponed['comparisons']-repair['comparisons']-completed['comparisons']
    ds=postponed['scans']-repair['scans']-completed['scans']
    records=repair['moves']+repair['scans']-repair['comparisons']
    assert dw<=cross
    assert dc<=cross-repair['scans']+records
    assert ds==-repair['scans']
    assert dw+dc+ds<=2*cross-2*repair['scans']+records
    return dict(n=n,a=a,d=d,t=t,repair=repair,local_distance=distance,
                cross_disagreement=cross,delta_moves=dw,delta_comparisons=dc,
                delta_scans=ds,records=records,prefix_checks=prefix_checks)


def completed_entry(original,a):
    x=original[:]
    # This common paid prefix genuinely establishes both parents.
    execute(x,[4*a,6*a,2*a,3*a])
    return x


if __name__=='__main__':
    counts=Counter();maximum=None
    for n in range(2,8):
        for p in permutations(range(n)):
            entry=completed_entry(list(p),2)
            r=inspect(entry,2,1,[5,3,1])
            counts['exhaustive_histories']+=1
            counts['extra_moves']+=r['delta_moves']>0
            if maximum is None or r['delta_moves']>maximum['delta_moves']:
                maximum=dict(r,input=list(p))
    rng=Random(271037);examples=[]
    for n in (16,31,64,127,256):
        for d,t in ((1,2),(2,2),(4,2),(1,3),(2,4)):
            a=d*t
            for trial in range(6):
                x=list(range(n));rng.shuffle(x)
                entry=completed_entry(x,a)
                examples.append(inspect(entry,a,d,[7*d,5*d,3*d,d]))
    result=dict(counts=dict(counts),maximum_observed=maximum,examples=examples,
                scope='one paid deletion and common endpoint; no cumulative multi-stage bound')
    with open('scratch-root-oct27-deferred-matching-cleanup-audit.json','w',encoding='utf-8') as f:
        json.dump(result,f,indent=2)
    print(json.dumps(dict(counts=dict(counts),random_histories=len(examples),maximum_observed=maximum)))
