"""Fresh exact all-subset and literal-array audit for AR1--8."""
from heapq import heappop, heappush
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from random import Random
from pathlib import Path
from collections import Counter
import json


def apery(gens):
    m=min(gens); inf=10**30; a=[inf]*m; a[0]=0; heap=[(0,0)]
    while heap:
        v,r=heappop(heap)
        if v!=a[r]: continue
        for g in gens:
            z=v+g; s=z%m
            if z<a[s]: a[s]=z; heappush(heap,(z,s))
    assert max(a)<inf
    return a


def height(a,T,R):
    m=len(a)
    return [min([R]+[a[(r-s)%m] for s in T]) for r in range(m)]


def spread(f):
    m=len(f)
    return Q(sum(abs(x-y) for x in f for y in f),m*m)


def rawinv(v):
    order={x:i+1 for i,x in enumerate(sorted(set(v)))}
    tree=[0]*(len(order)+1); seen=ans=0
    for x in v:
        at=order[x]; here=0; j=at
        while j: here+=tree[j]; j-=j&-j
        ans+=seen-here; seen+=1
        while at<len(tree): tree[at]+=1; at+=at&-at
    return ans


def rankize(v):
    order={pair:j for j,pair in enumerate(sorted((x,i) for i,x in enumerate(v)))}
    return [order[x,i] for i,x in enumerate(v)]


def run(gens,stats):
    a=apery(gens); m=len(a); A=max(a); J=(m-1).bit_length()+1
    assert all(a[(r+d)%m]<=a[r]+a[d] for r in range(m) for d in range(m))
    for R in sorted({1,max(1,A//4),max(1,A//2)}):
        assert 1<=R<=A/2
        subsets=[tuple(s for s in range(m) if mask>>s&1) for mask in range(1<<m)]
        fs=[height(a,T,R) for T in subsets]
        H=[spread(f) for f in fs]
        for f in fs:
            assert all(f[(r+d)%m]-f[r]<=a[d] for r in range(m) for d in range(m))
            stats['feasible_subset_heights']+=1
        sum_expect=Q()
        for j in range(1,J+1):
            p=Q(1,1<<j)
            exact=sum((p**len(T)*(1-p)**(m-len(T))*h for T,h in zip(subsets,H)),Q())
            formula=Q()
            for t in range(R):
                balls=[{(r-s)%m for s in range(m) if a[s]<=t} for r in range(m)]
                b=len(balls[0])
                assert b<=m/2
                assert sum(len(x&y) for x in balls for y in balls)==b*b*m
                formula += Q(2,m*m)*sum(((1-p)**b-(1-p)**len(x|y) for x in balls for y in balls),Q())
                stats['exact_ball_overlap_checks']+=1
            assert exact==formula
            sum_expect+=exact
        assert sum_expect>=Q(R,16)
        best=max(range(len(H)),key=H.__getitem__); f=fs[best]
        assert H[best]>=Q(R,16*J)
        I=sum(f[(r+d)%m]-f[r]>d for r in range(m) for d in range(1,R))
        assert Q(I,m)>=H[best]/2-Q(m-1,2)
        for ell in sorted({2*R+1,2*R+m,3*R+1}):
            windows=[[i-f[(i+phase)%m] for i in range(ell)] for phase in range(m)]
            invs=[rawinv(v) for v in windows]
            assert Q(sum(invs),m)>=Q(ell-R,m)*I
            v=windows[max(range(m),key=invs.__getitem__)]; x=rankize(v)
            assert rawinv(x)==rawinv(v)
            for g in gens:
                assert all(x[i]<x[i+g] for i in range(max(0,ell-g)))
            stats['literal_phase_windows']+=m
            stats['selected_rank_sources']+=1
        stats['spread_instances']+=1
    return dict(gens=gens,m=m,apery=a,F=A-m,genus=sum((a[r]-r)//m for r in range(m)))


def literal_wholeword():
    gens=[3,1000]; a=apery(gens); m=3; ell=2048; N=2*ell+17
    J=(m-1).bit_length()+1; L0=min(ell,max(a)); R=L0//4
    assert R>=32*J*m
    fs=[height(a,[r for r in range(m) if mask>>r&1],R) for mask in range(1<<m)]
    f=max(fs,key=spread)
    windows=[[i-f[(i+phase)%m] for i in range(ell)] for phase in range(m)]
    block=rankize(max(windows,key=rawinv))
    x=[]
    for start in range(0,N,ell):
        length=min(ell,N-start)
        x.extend(start+y for y in (block if length==ell else list(range(length))))
    assert rawinv(x)>=Q(N*min(ell,max(a)),4096*J)
    initial_inv=rawinv(x); word=[ell+1,1000,3,1000,2,3,1]; stats=Counter(); perpass=[]
    for g in word:
        W=C=0
        for root in range(g,N):
            value=x[root]; at=root
            while at>=g:
                C+=1
                if x[at-g]<value: break
                x[at]=x[at-g]; at-=g; W+=1
            x[at]=value
        if g>=3: assert W==0
        stats.update(moves=W,comparisons=C,scans=max(0,N-g))
        perpass.append(dict(g=g,moves=W,comparisons=C,scans=max(0,N-g)))
    assert x==list(range(N))
    assert initial_inv<=3*stats['moves']
    assert stats['moves']>=Q(N*min(ell,max(a)),8192*J*3)
    return dict(gens=gens,m=m,ell=ell,N=N,R=R,height=f,initial_inversions=initial_inv,
                word=word,**stats,passes=perpass)


def main():
    stats=Counter(); rows=[]; rng=Random(27102026)
    cases=[[m,m+1] for m in range(2,9)]
    cases += [[m]+list(range(m+1,2*m)) for m in range(2,9)]
    cases += [[3,1000],[5,1001]]
    for m in range(3,9):
        for _ in range(3):
            gs=sorted({m,rng.randrange(m+1,4*m),rng.randrange(m+1,4*m)})
            if gcd(*gs)==1: cases.append(gs)
    for gs in cases: rows.append(run(gs,stats))
    whole=literal_wholeword()
    out=dict(scope='Exact all-subset expectations and ordinary stable-rank finite windows; all-size AR theorem is proved in companion note.',totals=dict(stats),semigroups=rows,literal_wholeword=whole)
    Path('scratch-agent-oct27b-lower-apery-random-subset-source-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(scope=out['scope'],totals=out['totals'],semigroups=len(rows),literal_wholeword=whole)))


if __name__=='__main__': main()
