"""Independent prefix-poset/ascending-router audit using full chain insertion.
No agent code is imported. Formula-based conditions audit an analytic theorem.
"""
from heapq import heapify, heappop, heappush
from itertools import combinations
from random import Random

def additive_closure(P,M):
    s={0}
    for d in range(1,M):
        if any(d-g in s for g in P if g<=d):s.add(d)
    return s-{0}

def extension(H,L,P):
    M=H+L;adj=[set() for _ in range(M)];degree=[0]*M
    def edge(a,b):
        if b not in adj[a]:adj[a].add(b);degree[b]+=1
    for g in set(P):
        for i in range(M-g):edge(i,i+g)
    chain=[]
    for i in range(L-1,-1,-1):chain.extend([H+i,i])
    for a,b in zip(chain,chain[1:]):edge(a,b)
    todo=[i for i in range(M) if degree[i]==0];heapify(todo);order=[]
    while todo:
        v=heappop(todo);order.append(v)
        for u in adj[v]:
            degree[u]-=1
            if degree[u]==0:heappush(todo,u)
    if len(order)!=M:return None
    x=[0]*M
    for r,p in enumerate(order):x[p]=r
    return x

def gap_pass(x,q):
    y=x[:];events=[]
    for i in range(q,len(y)):
        j=i
        while j>=q and y[j-q]>y[j]:
            events.append((j-q,j,y[j-q],y[j]));y[j-q],y[j]=y[j],y[j-q];j-=q
    return y,events

def main():
    rng=Random(19220261011);tested=feasible=stages=events=smallprefix=0
    for H in range(1,23):
        for L in range(1,H+1):
            M=H+L;prefixes=[(),(M+1,),tuple(range(M,M+3))]
            for g in range(1,M+1):prefixes.append((g,))
            for _ in range(24):prefixes.append(tuple(rng.sample(range(1,M+4),rng.randrange(0,min(7,M+3)))))
            for P in prefixes:
                S=additive_closure(P,M)
                allowed=not(S.intersection(range(1,L)) or S.intersection(range(H,H+L)))
                x=extension(H,L,P)
                assert (x is not None)==allowed;tested+=1
                if not allowed:continue
                feasible+=1
                smallprefix+=any(g<H for g in P)
                # Higher identity padding cannot create cross-boundary inversions.
                x.extend(range(M,M+3));n=len(x)
                initial=x[:]
                for g in P:
                    x,e=gap_pass(x,g);assert x==initial and not e
                participants=set(range(L))|set(range(H,H+L))
                participant_values=sorted(x[i] for i in participants)
                ordinal={r:i for i,r in enumerate(participant_values)}
                cost=0
                for j in range(L):
                    before=x[:];x,e=gap_pass(x,H+j)
                    assert [(a,b,ordinal[u],ordinal[v]) for a,b,u,v in e]==[(i,H+j+i,2*L-2*i-j-1,2*L-2*i-j-2) for i in range(L-j)]
                    assert all(x[i]==before[i] for i in range(L,H))
                    cost+=len(e);stages+=1;events+=len(e)
                    # Prefix and completed target repeats remain no-ops.
                    for g in P+tuple(range(H,H+j+1))+(n+1,):
                        y,z=gap_pass(x,g);assert y==x and not z
                assert cost==L*(L+1)//2
    # A genuinely smaller prefix is compatible, unlike a blanket >H hypothesis.
    assert extension(10,3,(7,)) is not None
    print(dict(prefix_constraints=tested,compatible_inputs=feasible,smaller_prefix_inputs=smallprefix,actual_target_passes=stages,actual_successful_events=events,all_checks_passed=True))
if __name__=='__main__':main()
