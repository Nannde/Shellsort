"""Independent semigroup-DP and actual-orbit audit of selected Pratt matchings."""
from collections import defaultdict, deque
from itertools import permutations
from fractions import Fraction
from pathlib import Path
import json


def word(B):
    s=set(); a=1
    while a<B:
        b=a
        while b<B:
            s.add(b); b*=3
        a*=2
    return sorted(s,reverse=True)


def birth(B):
    dp=[False]*B; dp[0]=True; H=[None]*B; H[0]=0
    for q in word(B):
        for u in range(q,B):
            if dp[u-q] and not dp[u]: dp[u]=True; H[u]=q
    assert all(v is not None for v in H)
    out=defaultdict(list)
    for u,h in enumerate(H):
        if u: out[h].append(u)
    return dict(out), H


def chains(K,q):
    g=defaultdict(list)
    for u in sorted(K): g[u%q].append(u)
    return list(g.values())


def costsort(K,x,q):
    count=0; y=dict(x)
    for c in chains(K,q):
        vals=[x[u] for u in c]
        count+=sum(a>b for i,a in enumerate(vals) for b in vals[i+1:])
        for u,a in zip(c,sorted(vals)): y[u]=a
    return count,y


def selected(K,Q,q):
    arcs={u:set() for u in K}
    for r in Q:
        if r>q:
            for c in chains(K,r):
                for a,b in zip(c,c[1:]): arcs[a].add(b)
    T=0
    for c in chains(K,q):
        for i in range(0,len(c)-1,2):
            assert c[i+1]-c[i]==q
            arcs[c[i+1]].add(c[i]); T+=1
    deg={u:0 for u in K}
    for targets in arcs.values():
        for u in targets: deg[u]+=1
    ready=deque(u for u in K if not deg[u]); order=[]
    while ready:
        u=ready.popleft(); order.append(u)
        for v in arcs[u]:
            deg[v]-=1
            if not deg[v]: ready.append(v)
    assert len(order)==len(K)
    x={u:i for i,u in enumerate(order)}
    for r in Q:
        if r<q: break
        paid,y=costsort(K,x,r)
        assert paid==(T if r==q else 0)
        x=y
    return {u:i for i,u in enumerate(order)},T


def capacity(K,h,Q):
    E=R=C=0
    for q in Q:
        if q<=h: continue
        for c in chains(K,q):
            if len(c)>1:
                assert all(b-a==q for a,b in zip(c,c[1:]))
                E+=len(c)-1; R+=1; C+=len(c)//2
    assert 2*C<=E+R
    a=b=0; t=h
    while t%2==0: a+=1; t//=2
    while t%3==0: b+=1; t//=3
    assert t==1
    assert R<=len(K)*(Fraction(3,2)*a+2*b)
    return E,R,C


def actual_pack(B,bands,H,Q):
    x=[None]*B; x[B-1]=0; offset=1; targets=0
    for h in Q:
        K=bands.get(h,[])
        if not K: continue
        choices=[(sum(len(c)//2 for c in chains(K,q)),q) for q in Q if q>h]
        T,q=max(choices,default=(0,None))
        if q is None: ranks={u:i for i,u in enumerate(K)}
        else: ranks,T=selected(K,Q,q)
        targets+=T
        for u in K: x[B-1-u]=offset+len(K)-1-ranks[u]
        offset+=len(K)
    assert sorted(x)==list(range(B))
    total=G=0
    for j,q in enumerate(Q):
        G+=sum(H[v]==q and (H[u]==0 or H[u]>q) for u in range(B) for v in range(u+q,B,q))
        K=list(range(B)); paid,y=costsort(K,dict(enumerate(x)),q)
        x=[y[i] for i in K]; total+=paid
    assert x==list(range(B))
    assert total>=G+targets
    return total,G,targets


def main():
    dag=swaps=capacitychecks=globalchecks=0
    for B in (20,32,48,64,96,128,192,256):
        bands,H=birth(B); Q=word(B)
        E=R=C=0
        for h,K in bands.items():
            e,r,c=capacity(K,h,Q); E+=e;R+=r;C+=c;capacitychecks+=1
            for q in Q:
                if q>h and any(len(c)>1 for c in chains(K,q)):
                    _,T=selected(K,Q,q); dag+=1;swaps+=T
        assert R<=2*(B-1)*B.bit_length()
        actual_pack(B,bands,H,Q);globalchecks+=1
    bands,_=birth(48); K=bands[8];Q=word(48)
    assert K==[8,17,20,26,29,35,38,47]
    mean=0; best=0; ceilings=0
    for perm in permutations(range(8)):
        x=dict(zip(K,perm));total=0
        for q in Q:
            if q<=8: break
            paid,x=costsort(K,x,q); total+=paid
            assert paid<=sum(len(c)//2 for c in chains(K,q))
        mean+=total;best=max(best,total);ceilings+=1
    assert best==12 and Fraction(mean,40320)==Fraction(611,105)
    result=dict(dag_constructions=dag,target_swaps=swaps,capacity_bands=capacitychecks,
                global_actual_packings=globalchecks,h8_inputs=ceilings,h8_max=best,
                h8_mean=str(Fraction(mean,40320)),passed=True)
    Path('scratch-pratt-selected-capacity-root-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__': main()
