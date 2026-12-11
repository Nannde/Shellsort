"""Explicit genuine firstband reflected-Gray logarithmic-density source.
All arithmetic and literal matching below are independent of older verifiers.
Public hard_source(q) returns the q-period integer bijection values at 0..q-1.
q must be a power of two >=8. Full-word replay must keep this same source.
"""
from heapq import heappop,heappush
from math import log2


def gray(n):
    if n==1:return [0]
    child=gray(n//2)
    return [2*i for i in child]+[2*i+1 for i in reversed(child)]


def reverse_bits(i,bits):
    out=0
    for _ in range(bits):out=2*out+(i&1);i//=2
    return out


def hard_order(n,kind='A'):
    assert n>=2 and n&(n-1)==0
    m=n//2;bits=m.bit_length()-1
    offset=m-1 if kind=='A' else m
    return ([2*(m-1-reverse_bits(i,bits))+1 for i in range(m)]+
            [2*(m-1-reverse_bits((offset+j)%m,bits)) for j in range(m)])


def source_for_order(p):
    n=len(p);assert n%2==0 and sorted(p)==list(range(n))
    q=2*n;k=n//2;start=3*k-1
    a=[0]*q
    for r in range(k,start+1):a[r]=r-k+1-int(r>=2*k)
    for r in range(start,q-1):a[r]=n-1
    vertices=list(range(k))+list(range(start,q-1))
    adj=[[] for _ in range(q)];deg=[0]*q
    def edge(u,v):adj[u].append(v);deg[v]+=1
    for r in range(1,q):
        if a[r]==a[r-1]+1:edge(r-1,r)
    order=sorted(range(n),key=p.__getitem__)
    for i,j in zip(order,order[1:]):edge(vertices[i],vertices[j])
    ready=[r for r,d in enumerate(deg) if not d];sigma=[-1]*q
    for label in range(q):
        assert ready,'inconsistent numeric embedding'
        r=heappop(ready);sigma[r]=label
        for j in adj[r]:
            deg[j]-=1
            if deg[j]==0:heappush(ready,j)
    return tuple(sigma[r]-q*a[r] for r in range(q))


def hard_source(q):
    assert q>=8 and q&(q-1)==0
    return source_for_order(hard_order(q//2))


def held(v,g):
    q=len(v)
    return all(v[r]<v[(r+g)%q]+q*((r+g)//q) for r in range(q))


def matching(v,g):
    q=len(v);out=list(v);used=set();events=[]
    assert held(v,2*g) and held(v,3*g)
    for r in range(q):
        t,s=divmod(r+g,q);right=v[s]+q*t
        if v[r]>right:
            assert r not in used and s not in used
            used.update((r,s));events.append((r,s,v[r],right))
            out[r]=right;out[s]=v[r]-q*t
    return tuple(out),events


def abstract(p,kind='A'):
    n=len(p);m=n//2;L=list(p[:m]);R=list(p[m:]);offset=m-1 if kind=='A' else m;W=0
    for d in gray(n):
        for i in range(m):
            j=i+d-offset
            if 0<=j<m and L[i]>R[j]:L[i],R[j]=R[j],L[i];W+=1
    assert max(L)<min(R)
    return W


def run(q):
    n=q//2;H=q*(q-1)//2;p=hard_order(n);v=hard_source(q)
    assert sorted(x%q for x in v)==list(range(q)) and held(v,q) and held(v,q+1)
    selected=set(range(n//2))|set(range(3*n//2-1,q-1))
    selected_labels={v[r]%q for r in selected};W=0
    for d in gray(n):
        v,events=matching(v,H+d)
        for r,s,a,b in events:
            assert (a%q in selected_labels)==(b%q in selected_labels),'outside preemption'
        W+=sum(a%q in selected_labels for r,s,a,b in events)
    expected=n*(n.bit_length())//4
    assert W==expected==abstract(p,'A')==abstract(hard_order(n,'B'),'B')
    print(dict(q=q,n=n,firstband_selected_swaps=W,density=W/q,
               exact_formula='(log2(q/2)+1)/8',true_entry=True),flush=True)


if __name__=='__main__':
    import sys
    for q in map(int,sys.argv[1:] or ['8','16','32','64','128','256','512','1024']):run(q)
