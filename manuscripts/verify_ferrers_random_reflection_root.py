"""Independent rank-path reflection and exact random first-moment audit.
Sorted left/right halves only; no arbitrary-input upper is inferred.
"""
from itertools import combinations,permutations
from fractions import Fraction as F
from math import comb
import json

def walk(x,H):
    left=set(x[:H]);out=[0]
    for rank in range(2*H):out.append(out[-1]+(-1 if rank in left else 1))
    return out

def step(x,H,d):
    w=0
    for i in range(H-d):
        if x[i]>x[H+i+d]:x[i],x[H+i+d]=x[H+i+d],x[i];w+=1
    return w

f=[]
for m in range(160):
    f.append(1+sum((f[r] for r in range(m-1,-1,-2)),F(0))/F(m+1))
    k=(m+1)//2
    expected=2-F(comb(2*k,k),4**k)
    assert f[m]==expected
    assert f[m]<2
    if m:assert f[m]>=f[m-1]

runs=passes=swaps=path_edges=0
for H in range(1,6):
    for left in combinations(range(2*H),H):
        right=sorted(set(range(2*H))-set(left))
        initial=list(left)+right
        initial_path=walk(initial,H)
        predicted=sum((f[min(a,b)] if min(a,b)>=0 else F(0) for a,b in zip(initial_path,initial_path[1:])),F(0))/2
        total=0
        for order in permutations(range(H)):
            x=initial.copy();w=0
            for d in order:
                old=walk(x,H)
                actual=step(x,H,d)
                new=walk(x,H)
                reflected=[min(v,2*d-v) for v in old]
                assert new==reflected
                flips=sum(min(a,b)>=d for a,b in zip(old,old[1:]))
                assert flips==2*actual
                assert x[:H]==sorted(x[:H]) and x[H:]==sorted(x[H:])
                w+=actual;passes+=1;swaps+=actual;path_edges+=2*H
            total+=w;runs+=1
        fact=1
        for j in range(1,H+1):fact*=j
        assert F(total,fact)==predicted
        assert predicted<2*H

halfrot=[]
for H in range(1,9):
    expected=sum(f[:H],F(0))
    m=H//2;c=F(comb(2*m,m),4**m)
    closed=(4*m+1)*(1-c) if H%2==0 else 4*m+3-(4*m+2)*c
    assert expected==closed
    if H==8:
        total=0;count=0
        for order in permutations(range(H)):
            x=list(range(H,2*H))+list(range(H));w=0
            for d in order:w+=step(x,H,d)
            total+=w;count+=1
        assert count==40320 and total==498015 and F(total,count)==expected
    halfrot.append(dict(H=H,expected=str(expected)))
print(json.dumps(dict(all_checks_passed=True,sorted_half_runs=runs,actual_passes=passes,actual_swaps=swaps,rank_path_edge_checks=path_edges,scalar_identities=len(f),halfrotation=halfrot)))
