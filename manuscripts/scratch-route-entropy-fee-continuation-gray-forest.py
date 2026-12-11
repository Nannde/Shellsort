"""Actual first-band Gray key-exchange graph, no asymptotic extrapolation."""
from random import Random
from itertools import permutations
from importlib.util import spec_from_file_location,module_from_spec
S=spec_from_file_location('GR','scratch-route-global-word-continuation-gray-word.py')
GR=module_from_spec(S);S.loader.exec_module(GR)


def check(x,q,reverse=False):
    n=len(x);x=list(x);H=q*(q-1)//2
    basis=[g for g in range(H,H+q) if g//q<g%q]
    word=[basis[i] for i in GR.reflected_indices(len(basis))]
    if reverse:word.reverse()
    parent=list(range(n));edges=[];first=None;seen=set();repeats=0
    def root(i):
        while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
        return i
    for g in word:
        assert all(x[i]<x[i+2*g] for i in range(n-2*g))
        for i in range(n-g):
            j=i+g
            if x[i]>x[j]:
                a,b=x[i],x[j];ra,rb=root(a),root(b)
                pair=(min(a,b),max(a,b))
                if pair in seen:repeats+=1
                if ra==rb and pair not in seen and first is None:first=dict(g=g,positions=(i,j),keys=(a,b),prior=tuple(edges))
                seen.add(pair)
                parent[ra]=rb;edges.append((a,b));x[i],x[j]=b,a
    return first,len(edges),repeats


def run(q=16,trials=100):
    rng=Random(20261017847);n=4*q*(q-1);tested=0
    # Each random linear extension of the actual finite <q,q+1> positional
    # order is an ordinary permutation, without imposing a periodic sigma.
    adj=[[] for _ in range(n)];degree=[0]*n
    for g in (q,q+1):
        for i in range(n-g):adj[i].append(i+g);degree[i+g]+=1
    for trial in range(trials):
        deg=degree[:];ready=[i for i,d in enumerate(deg) if d==0];x=[0]*n
        for label in range(n):
            j=rng.randrange(len(ready));i=ready[j];ready[j]=ready[-1];ready.pop();x[i]=label
            for s in adj[i]:
                deg[s]-=1
                if deg[s]==0:ready.append(s)
        assert all(x[i]<x[i+g] for g in (q,q+1) for i in range(n-g))
        first,W,repeats=check(x,q);tested+=1
        if first:
            print(dict(q=q,n=n,tested=tested,first_cycle=first,repeats=repeats),flush=True);return
    print(dict(q=q,n=n,tested=tested,no_cycle_found=True),flush=True)


def periodic_graph(v,q):
    """Keep actual integer key lifts; quotient edges are deduplicated by lift."""
    H=q*(q-1)//2;n=q//2;word=[H+i for i in GR.reflected_indices(n)]
    v=list(v);counts={};parent=list(range(q));edges=[]
    for g in word:
        old=v[:]
        for r in range(q):
            turn,s=divmod(r+g,q);a,b=old[r],old[s]+q*turn
            if a>b:
                # Canonical translation class of the undirected actual key pair.
                lo,hi=sorted((a,b));pair=(lo%q,hi-lo)
                counts[pair]=counts.get(pair,0)+1
                v[r]=b;v[s]=a-q*turn
    # Finite lift, large enough to expose genuine simple cycles in small sources.
    L=6*q;P=list(range(L));first=None
    def root(i):
        while P[i]!=i:P[i]=P[P[i]];i=P[i]
        return i
    for (r,delta),multiplicity in counts.items():
        for a in range(r,L-delta,q):
            b=a+delta;u,w=root(a),root(b)
            if u==w and first is None:first=(a,b)
            P[u]=w
    return dict(q=q,period_fee=sum(counts.values())/q,distinct_edges=len(counts),
                max_multiplicity=max(counts.values(),default=0),simple_cycle=first)


if __name__=='__main__':
    import sys
    for q in map(int,sys.argv[1:] or ['4','6','8','16','32','64']):run(q)
