"""Independent exhaustive-subset and literal two-sorted orbit checks."""
from itertools import combinations
from pathlib import Path
import json
from scratch_root_oct28_fold_prefix_search import solve


def action(e,word):
    total=0
    for q in word:
        d=(e+(q-1)//2)//q;total+=abs(d)
        e=(-1 if d%2 else 1)*(e-q*d)
    assert e==0
    return total


def literal(x,word):
    a=x.copy();w=0
    for g in word:
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g and a[j-g]>key:a[j]=a[j-g];j-=g;w+=1
            a[j]=key
    assert a==sorted(x)
    return w


def attainer(m,j):
    # Negative-excursion rank word B^j(AB)^(m-j)A^j.
    color=[1]*j+[v for _ in range(m-j) for v in [0,1]]+[0]*j
    x=[0]*(2*m);positions=[0,1]
    for rank,c in enumerate(color):x[positions[c]]=rank;positions[c]+=2
    assert all(x[i]<x[i+2] for i in range(len(x)-2))
    return x


if __name__=='__main__':
    comparisons=0;literal_checks=0
    for M in range(1,11):
        values=[]
        for mask in range(1<<(M-1)):
            word=[q for q in range(2*M-1,1,-2) if mask>>((q-3)//2)&1]+[1]
            values.append(max(action(e,word) for e in range(1,M+1)))
        for K in range(1,6):
            result=solve(M,K)
            assert result['status']!='UNKNOWN'
            assert (result['status']=='FEASIBLE')==(min(values)<=K);comparisons+=1
    exact=[]
    for K in range(1,6):
        radius=(3**K-1)//2
        lower=solve(radius+1,K,seconds=50,state_limit=2000000)
        assert lower['status']=='INFEASIBLE'
        ternary=[3**j for j in range(K-1,-1,-1)]
        assert max(action(e,ternary) for e in range(1,radius+1))==K
        for m in [radius,2*radius+3]:
            for j in range(1,m+1):
                A=[0]+[action(e,ternary) for e in range(1,m+1)]
                assert literal(attainer(m,j),ternary)==sum(A[1:j+1])+(m-j)*A[j]
                literal_checks+=1
        exact.append(dict(K=K,exact_radius=radius,upper_word=ternary,
                          infeasible_nodes=lower['nodes']))
    output=dict(status='PASS',exhaustive_subset_comparisons=comparisons,
                literal_attainer_histories=literal_checks,exact_radii=exact,
                next_K6_status='NOT_EVALUATED; no all-K formula established')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output))
