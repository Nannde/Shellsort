"""Mutable rank-window occupancy research; no registered writes.

All windows belong to one ordinary rank-separated input. No actual move
upper is inferred merely from entropy or balanced-window retirement.
"""
from math import log


def rank_positions(x):
    n=len(x)
    if sorted(x)!=list(range(n)):raise ValueError('ordinary permutation required')
    p=[0]*n
    for i,v in enumerate(x):p[v]=i
    return tuple(p)


def occupancies(x,q):
    n=len(x);p=rank_positions(x);out=[]
    for u in range(n):
        counts=[0]*q
        for v in range(u,u+q):
            cycle,r=divmod(v,n);counts[(p[r]+cycle*n)%q]+=1
        assert sum(counts)==q
        out.append(tuple(counts))
    return tuple(out)


def statistics(x,q):
    rows=occupancies(x,q)
    entropy=sum(d*log(d) for row in rows for d in row if d)/q
    missing=sum(sum(d==0 for d in row) for row in rows)
    balanced=tuple(all(d==1 for d in row) for row in rows)
    return dict(entropy=entropy,missing=missing,balanced=balanced,rows=rows)


def actual_pass(x,g):
    a=list(x);W=0
    for i in range(g,len(a)):
        v=a[i];j=i
        while j>=g and a[j-g]>v:a[j]=a[j-g];j-=g;W+=1
        a[j]=v
    return tuple(a),W


def held(x,g):
    return all(x[i]<x[i+g] for i in range(len(x)-g))


if __name__=='__main__':
    from itertools import permutations
    out=dict(histories=0,retired_windows=0,window_profiles=0,zero_class=0)
    for n in range(2,8):
        for x in permutations(range(n)):
            for q in range(2,n+1):
                if not held(x,q):continue
                A=statistics(x,q)
                assert 0<=A['entropy']<=n*log(q)+1e-10
                assert A['entropy']+1e-10>=2*log(2)*A['missing']/q
                p=rank_positions(x)
                periodic=all((p[(r+q)%n]+((r+q)//n)*n)==p[r]+q for r in range(n))
                assert all(A['balanced'])==periodic
                out['zero_class']+=int(periodic)
                for g in range(1,n):
                    if not (held(x,2*g) and held(x,3*g)):continue
                    y,W=actual_pass(x,g);B=statistics(y,q)
                    assert B['entropy']<=A['entropy']+1e-9
                    for old,new,ba,bb in zip(A['rows'],B['rows'],A['balanced'],B['balanced']):
                        aa=sorted(old,reverse=True);zz=sorted(new,reverse=True)
                        assert all(sum(aa[:k])>=sum(zz[:k]) for k in range(1,q+1))
                        assert not ba or bb
                        out['retired_windows']+=int(not ba and bb)
                        out['window_profiles']+=1
                    out['histories']+=1
        print(dict(n=n,**out,scope='occupancy bank identities only; no ordinary fee bound'),flush=True)
