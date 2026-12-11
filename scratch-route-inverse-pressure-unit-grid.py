"""Coherent all-unit Gray biclique calibration and exact token-order law.
No unproved linear unit-count assertion is used.
"""
from itertools import permutations
import json

def gray(n):
    if n==1:return[0]
    a=gray(n//2);return[2*x for x in a]+[2*x+1 for x in a[::-1]]

def network(n):
    m=n//2
    return[(i,m+j)for d in gray(n)for i in range(m)if 0<=(j:=i+d-m+1)<m]

def unit_history(p,E):
    n=len(p);m=n//2;x=list(p);initial=tuple(p)
    # Token labels are physical sites, stored in numerical-rank order.
    token=[None]*n
    for site,k in enumerate(p):token[k]=site
    L=[u for u in token if u<m];R=[u for u in token if u>=m]
    inv={u:j for j,u in enumerate(L)}|{u:j for j,u in enumerate(R)}
    crossings=[]
    for t,(i,j)in enumerate(E):
        A,B=x[i],x[j]
        if A<=B:continue
        if A!=B+1:return None
        assert token[B]==j and token[A]==i
        token[B],token[A]=token[A],token[B]
        x[i],x[j]=B,A;crossings.append((i,j,t))
        assert [u for u in token if u<m]==L
        assert [u for u in token if u>=m]==R
    expected={(i,j)for i in L for j in R if initial[i]>initial[j]}
    assert {(i,j)for i,j,t in crossings}==expected
    assert len(crossings)==len(expected)
    # Along each left token, right-token order decreases. Along each
    # right token, left-token order increases (ordinary adjacent bubble).
    for i in L:
        seq=[inv[j]for u,j,t in crossings if u==i]
        assert seq==sorted(seq,reverse=True)
    for j in R:
        seq=[inv[i]for i,u,t in crossings if u==j]
        assert seq==sorted(seq)
    return len(crossings)

if __name__=='__main__':
    rows=[]
    for n in(4,8):
        E=network(n);valid=best=0;source=None
        for p in permutations(range(n)):
            w=unit_history(p,E)
            if w is None:continue
            valid+=1
            if w>best:best=w;source=p
        row=dict(n=n,all_unit_histories=valid,max_successes=best,source=source)
        rows.append(row);print(row,flush=True)
    open('scratch-route-inverse-pressure-unit-grid.json','w').write(json.dumps(rows,indent=2))
