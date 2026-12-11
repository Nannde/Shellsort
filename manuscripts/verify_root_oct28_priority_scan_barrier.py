"""Exact full-priority pruning and literal indispensable-pass witnesses."""
from math import gcd
from pathlib import Path
from random import Random
import json


def core(g):
    r = g
    for p in (2,3):
        while r % p == 0:
            r //= p
    return g//r,r


def word(n,u,v):
    return sorted(range(1,n),
                  key=lambda g:(core(g)[0]**v*core(g)[1]**u,g),
                  reverse=True)


def prune(n,w):
    covered = [False]*n; covered[0] = True
    kept=[]
    for g in w:
        if covered[g]:
            continue
        kept.append(g)
        for j in range(g,n):
            covered[j] |= covered[j-g]
    return kept


def run(x,g):
    W=C=0
    for i in range(g,len(x)):
        key,j=x[i],i
        while j>=g:
            C+=1
            if x[j-g]<key:
                break
            x[j]=x[j-g];j-=g;W+=1
        x[j]=key
    return W,C,max(0,len(x)-g)


def check(n,u,v,rng):
    w=word(n,u,v); kept=prune(n,w)
    smooth={g for g in range(1,n) if core(g)[1]==1}
    rough={g for g in range(1,n) if gcd(g,6)==1}
    essential=(smooth if u<=v else rough)
    if u==v:
        essential=smooth|rough
    assert essential <= set(kept)
    witness_count=0
    for g in sorted(essential):
        if n>65 and g not in {min(essential),max(essential)}:
            continue
        prefix=w[:w.index(g)]
        assert all(h>g for h in prefix)
        x=list(range(n));x[0],x[g]=x[g],x[0]
        original=x[:]
        for h in prefix:
            assert run(x,h)[0]==0 and x==original
        assert run(x,g)[0]==1
        assert x==list(range(n))
        witness_count+=1
    scans=sum(n-g for g in kept)
    if u<=v:
        assert scans>=sum(n-g for g in smooth)
    if u>=v:
        assert scans>=sum(n-g for g in rough)
    x=list(range(n));rng.shuffle(x)
    W=C=B=0
    for g in kept:
        for parent in (2*g,3*g):
            assert all(x[i]<x[i+parent] for i in range(n-parent))
        a,b,c=run(x,g)
        assert a<=n//2 and c<=b<=a+c
        W+=a;C+=b;B+=c
    assert x==list(range(n)) and B==scans
    return dict(n=n,u=u,v=v,kept=len(kept),witnesses=witness_count,
                moves=W,comparisons=C,scans=B,
                smooth_scan=sum(n-g for g in smooth),
                rough_scan=sum(n-g for g in rough))


def main():
    rng=Random(281035)
    rows=[check(n,u,v,rng) for n in (17,32,65,129,257,513)
          for u,v in ((0,1),(1,4),(1,2),(3,4),(7,8),
                      (1,1),(5,4),(3,2),(2,1),(3,1))]
    result=dict(status="PASS",histories=len(rows),
                essential_witnesses=sum(r["witnesses"] for r in rows),
                retained_passes=sum(r["kept"] for r in rows),rows=rows)
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k!="rows"}))


if __name__=="__main__":
    main()
