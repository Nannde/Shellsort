"""Test full numeric biclique embeddings against the compulsory q+1 fillers.
Only literal same-source periodic replay is evidence; abstract W is separate.
"""
from random import Random
from heapq import heappush,heappop
from scratch_root_periodic_entropy_fee import matching_pass,held
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('GR','scratch-route-global-word-continuation-gray-word.py')
GR=module_from_spec(s);s.loader.exec_module(GR)


def abstract(p,n):
    k=n//2;S=list(range(k));T=list(range(k-1,2*k-1));L=list(p[:k]);R=list(p[k:]);W=0
    for d in GR.reflected_indices(n):
        for i,x in enumerate(S):
            j=x+d-(k-1)
            if 0<=j<k and L[i]>R[j]:L[i],R[j]=R[j],L[i];W+=1
    return W


def lift(p,n):
    q=2*n;k=n//2;H=q*(q-1)//2;start=n+k-1
    a=[0]*q
    for r in range(k,start+1):a[r]=r-k+1-int(r>=n)
    for r in range(start,q-1):a[r]=n-1
    vertices=list(range(k))+list(range(start,q-1));assert len(vertices)==n
    adj=[[] for _ in range(q)];deg=[0]*q
    def edge(u,v):adj[u].append(v);deg[v]+=1
    for r in range(1,q):
        if a[r]==a[r-1]+1:edge(r-1,r)
    # A full common numeric order on all selected keys.
    byrank=[vertices[i] for i in sorted(range(n),key=p.__getitem__)]
    for u,v in zip(byrank,byrank[1:]):edge(u,v)
    ready=[]
    for r,d in enumerate(deg):
        if not d:heappush(ready,r)
    sigma=[-1]*q
    for label in range(q):
        if not ready:return None
        r=heappop(ready);sigma[r]=label
        for j in adj[r]:
            deg[j]-=1
            if not deg[j]:heappush(ready,j)
    v=tuple(sigma[r]-q*a[r] for r in range(q));assert held(v,q+1)
    W=0
    for d in GR.reflected_indices(n):v,f=matching_pass(v,H+d);W+=f
    return W/q


def run(n,steps=10000):
    rng=Random(20261017913+n);p=list(range(n));rng.shuffle(p);best=abstract(p,n)
    for step in range(steps):
        i,j=rng.sample(range(n),2);p[i],p[j]=p[j],p[i];v=abstract(p,n)
        if v>=best:best=v
        else:p[i],p[j]=p[j],p[i]
    actual=lift(p,n)
    print(dict(n=n,q=2*n,steps=steps,abstract_W=best,abstract_W_per_vertex=best/n,
               true_qperiod_rho=actual,p=p),flush=True)


if __name__=='__main__':
    import sys
    for n in map(int,sys.argv[1:] or ['8','16','32','64','128']):run(n)
