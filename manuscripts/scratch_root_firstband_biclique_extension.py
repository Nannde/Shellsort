"""Attempt to protect one finite antichain subnetwork in a genuine entry.

All constraints are literal ordinary positional orders. A failed candidate
is discarded. This tool establishes no upper or asymptotic lower.
"""
from random import Random
from heapq import heapify, heappop, heappush
from importlib.util import spec_from_file_location,module_from_spec

spec=spec_from_file_location('G','scratch-route-global-word-continuation-gray-word.py')
G=module_from_spec(spec);spec.loader.exec_module(G)

def linear_extension(q,n,endpoint_ranks):
    H=q*(q-1)//2;N=H+2*n-1
    sites=list(range(n))+[H+n-1+j for j in range(n)]
    assert len(set(sites))==2*n
    adj=[set()for _ in range(N)];indeg=[0]*N
    def edge(i,j):
        if j not in adj[i]:adj[i].add(j);indeg[j]+=1
    for g in(q,q+1):
        for i in range(N-g):edge(i,i+g)
    ordered=sorted(sites,key=lambda s:endpoint_ranks[sites.index(s)])
    for i,j in zip(ordered,ordered[1:]):edge(i,j)
    todo=[i for i in range(N)if not indeg[i]];heapify(todo);x=[None]*N;k=0
    while todo:
        i=heappop(todo);x[i]=k;k+=1
        for j in adj[i]:
            indeg[j]-=1
            if not indeg[j]:heappush(todo,j)
    assert k==N
    assert all(x[i]<x[i+g]for g in(q,q+1)for i in range(N-g))
    return x

def execute(x,q):
    H=q*(q-1)//2;basis=[g for g in range(H,H+q)if g//q<g%q]
    word=[basis[i]for i in G.reflected_indices(len(basis))]
    x=x[:];W=0
    for g in word:
        for i in range(g,len(x)):
            key=x[i];j=i
            while j>=g and x[j-g]>key:x[j]=x[j-g];j-=g;W+=1
            x[j]=key
    return W

if __name__=='__main__':
    rng=Random(833)
    for q in(16,32,64):
        n=q//4;best=0
        for _ in range(12):
            ranks=list(range(2*n));rng.shuffle(ranks)
            x=linear_extension(q,n,ranks);W=execute(x,q);best=max(best,W)
        print(dict(q=q,n=n,N=len(x),max_actual_moves=best,density=best/len(x),
                   scope='ordinary legal endpoint extensions, no isolated simulation claimed'),flush=True)
