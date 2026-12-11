"""Independent exact per-insertion semigroup-hole attainment audit.
This proves finite witness correctness, not simultaneous N*kappa stage costs.
"""
from collections import deque
from itertools import permutations
from pathlib import Path
import json


def closure(n, gaps):
    seen=[False]*n
    seen[0]=True
    for v in range(1,n):
        seen[v]=any(v>=g and seen[v-g] for g in gaps)
    return seen


def sortpass(x,q):
    x=x[:];counts=[]
    for i in range(q,len(x)):
        j=i;w=0
        while j>=q and x[j]<x[j-q]:
            x[j],x[j-q]=x[j-q],x[j]
            j-=q;w+=1
        counts.append((i,w))
    return x,counts


def witness(n,gaps,q,seen):
    t=(n-1)//q;end=t*q
    edges=[set() for _ in range(n)]
    for g in gaps:
        for i in range(n-g):edges[i].add(i+g)
    holes=[k for k in range(1,t+1) if not seen[k*q]]
    for k in holes:edges[end].add(end-k*q)
    indeg=[0]*n
    for row in edges:
        for v in row:indeg[v]+=1
    ready=deque(i for i,d in enumerate(indeg) if not d)
    ranks=[None]*n;step=0
    while ready:
        u=ready.popleft();ranks[u]=step;step+=1
        for v in sorted(edges[u]):
            indeg[v]-=1
            if not indeg[v]:ready.append(v)
    assert step==n
    assert sum(ranks[end-k*q]>ranks[end] for k in range(1,t+1))==len(holes)
    current=ranks
    # Reversed and repeated order: the witness is actually fixed by every pass.
    for g in list(reversed(gaps))+list(gaps):
        current,counts=sortpass(current,g)
        assert current==ranks and sum(w for _,w in counts)==0
    result,counts=sortpass(current,q)
    actual=dict(counts).get(end,0)
    assert actual==len(holes)
    for _,w in counts:assert w<=len(holes)
    criterion=all(k*q>=n or seen[k*q] for k in (2,3))
    assert criterion==(len(holes)<=1)
    if criterion:
        used=set()
        for i in range(n-q):
            if ranks[i]>ranks[i+q]:
                assert i not in used and i+q not in used
                used.update((i,i+q))
    for m in range(1,t+1):
        if not seen[m*q]:
            assert len(holes)>= (m//2+1)
    return len(holes)


def main():
    rows=[];total=0;positive=0;maximum=0
    for n in range(2,12):
        cases=0
        for mask in range(1<<(n-1)):
            gaps=[g for g in range(1,n) if mask>>(g-1)&1]
            seen=closure(n,gaps)
            for q in range(1,n):
                k=witness(n,gaps,q,seen)
                cases+=1;positive+=bool(k);maximum=max(maximum,k)
        total+=cases;rows.append(dict(n=n,witness_cases=cases))
    brute=0;prefix_states=0
    for n in range(2,7):
        for mask in range(1<<(n-1)):
            gaps=[g for g in range(1,n) if mask>>(g-1)&1]
            seen=closure(n,gaps)
            maxima=[0]*n
            for x in permutations(range(n)):
                current=list(x)
                for g in reversed(gaps):current,_=sortpass(current,g)
                prefix_states+=1
                for q in range(1,n):
                    _,counts=sortpass(current,q)
                    k=sum(not seen[v] for v in range(q,n,q))
                    actual=max((w for _,w in counts),default=0)
                    assert actual<=k
                    maxima[q]=max(maxima[q],actual);brute+=1
            for q in range(1,n):
                assert maxima[q]==sum(not seen[v] for v in range(q,n,q))
    summary=dict(all_checks_passed=True,topological_witnesses=total,
                 positive_witnesses=positive,maximum_kappa=maximum,
                 exhaustive_prefix_inputs=prefix_states,
                 exhaustive_current_passes=brute)
    Path('scratch-prefix-hole-attainment-root-audit.json').write_text(
        json.dumps(dict(summary=summary,rows=rows),indent=2),encoding='utf-8')
    print(json.dumps(summary))


if __name__=='__main__':main()
