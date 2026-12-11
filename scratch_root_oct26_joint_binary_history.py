"""One actual Fix(q,q+1) source through the entire binary merge hierarchy.

Literal standard insertion, no independent per-layer maximizers. Finite
diagnostics only; no universal lower or upper is inferred by this module.
"""
import argparse
import json


def insertion(a,g):
    moves=comparisons=0
    for i in range(g,len(a)):
        key=a[i]
        j=i
        while j>=g:
            comparisons+=1
            if a[j-g]<=key:
                break
            a[j]=a[j-g]
            j-=g
            moves+=1
        a[j]=key
    return moves,comparisons


def source(n,q):
    raw=[q*(i//q-i%q)+i%q for i in range(n)]
    rank={x:j for j,x in enumerate(sorted(raw))}
    assert len(rank)==n
    a=[rank[x] for x in raw]
    for g in (q,q+1):
        assert all(a[i]<a[i+g] for i in range(max(0,n-g)))
    return a


def run(q,factor=4):
    assert q>=2 and q&(q-1)==0
    n=factor*q*q
    a=source(n,q)
    phases=[]
    d=q//2
    while d:
        gaps=[]
        g=d
        while g<n:
            gaps.append(g)
            g*=3
        W=C=0
        for g in reversed(gaps):
            w,c=insertion(a,g)
            W+=w
            C+=c
        assert all(a[i]<a[i+d] for i in range(n-d))
        assert all(a[i]<a[i+q+1] for i in range(n-q-1))
        phases.append(dict(d=d,moves=W,comparisons=C,passes=len(gaps),
                           moves_per_key=W/n))
        d//=2
    assert a==list(range(n))
    return dict(q=q,n=n,phases=phases,moves=sum(p['moves'] for p in phases),
                comparisons=sum(p['comparisons'] for p in phases),
                scope='single ordinary input, complete same-history word, finite diagnostic')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--q',type=int,nargs='+',default=[8,16,32,64])
    p.add_argument('--factor',type=int,default=4)
    args=p.parse_args()
    for q in args.q:
        print(json.dumps(run(q,args.factor)),flush=True)
