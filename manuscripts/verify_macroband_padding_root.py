"""Exact padding of arbitrary macro inputs into complete Shellsort passes.
No imported construction. Covers arbitrarily long inert chain tails.
"""
from itertools import permutations
import random,json

def shellpass(x,g):
    moves=0
    for j in range(g,len(x)):
        k=j
        while k>=g and x[k-g]>x[k]:
            x[k-g],x[k]=x[k],x[k-g];k-=g;moves+=1
    return moves

def embed(a,H,N):
    L=len(a)//2
    x=[None]*N
    for i in range(L):x[i]=a[i];x[H+i]=a[L+i]
    filler=[i for i in range(N) if x[i] is None]
    for rank,i in enumerate(filler,2*L):x[i]=rank
    return x,filler

runs=passes=moves=fillerchecks=0
rng=random.Random(19520261011)
for L in range(1,5):
    inputs=list(permutations(range(2*L))) if L<=3 else [rng.sample(range(2*L),2*L) for _ in range(40)]
    orders=list(permutations(range(L)))
    for H in (L,L+1,2*L):
        for N in (H+L,2*H+L,5*H+L):
            for a in inputs:
                for order in orders:
                    x,fill=embed(a,H,N);original=x.copy();y=list(a)
                    for d in order:
                        local=0
                        for i in range(L-d):
                            if y[i]>y[L+i+d]:y[i],y[L+i+d]=y[L+i+d],y[i];local+=1
                        actual=shellpass(x,H+d)
                        assert actual==local
                        assert [x[i] for i in range(L)]+[x[H+i] for i in range(L)]==y
                        assert all(x[i]==original[i] for i in fill)
                        passes+=1;moves+=actual;fillerchecks+=len(fill)
                    runs+=1
# Infinite quadratic source in the three-vertex band N=6L.
large=[]
for L in (8,16,32,64,100,200):
    a=list(range(2*L-1,0,-2))+list(range(2*L-2,-1,-2))
    x,fill=embed(a,2*L,6*L)
    total=0
    for d in range(L):
        w=shellpass(x,2*L+d);assert w==L-d;total+=w
    assert total==L*(L+1)//2
    assert shellpass(x,3*L)==0
    large.append(dict(N=6*L,L=L,moves=total))
print(json.dumps(dict(all_checks_passed=True,runs=runs,passes=passes,actual_moves=moves,inert_filler_checks=fillerchecks,three_chain_quadratic=large)))
