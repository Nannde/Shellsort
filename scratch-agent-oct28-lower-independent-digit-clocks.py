"""Fresh periodic full-runner and finite ordinary audits of IC1--5."""
from math import gcd, prod
from itertools import product
from random import Random
from collections import Counter
from pathlib import Path
import json


def raw_period(B,gamma):
    P=B**len(gamma); center=(B-1)*sum(gamma)//2
    return [r+center-sum(c*((r//B**j)%B) for j,c in enumerate(gamma)) for r in range(P)]


def periodic_pass(v,g):
    """Actual periodic runner sorting by residue order and exact mean flow."""
    P=len(v); e=gcd(P,g); L=P//e; T=L*g; out=[None]*P; W=0
    for start in range(e):
        values=[v[(start+t*g)%P]+P*((start+t*g)//P) for t in range(L)]
        quotient=[a//T for a in values]; residues=[a%T for a in values]
        assert len(set(residues))==L
        order={a:i for i,a in enumerate(sorted(residues))}; flow=sum(quotient)
        for i,a in enumerate(values):
            dest=start+g*(L*quotient[i]+order[residues[i]]-flow)
            assert out[dest%P] is None
            out[dest%P]=a-P*(dest//P)
            for j in range(i+1,L):
                W+=abs(quotient[j]-quotient[i]-(residues[j]<residues[i]))
    assert all(a is not None for a in out)
    return out,W


def stage_word(B,m):
    return [(B**s,'anchor',s) if j==-1 else (B**s+B**j,'offset',j)
            for s in range(m,0,-1) for j in [-1]+list(range(s-1,-1,-1))]+[(1,'anchor',0)]


def periodic_history(B,clocks,totals):
    m=len(clocks); P=B**m; gamma=[2*B**k for k in clocks]
    v=raw_period(B,gamma); original=v[:]; first=True; activations=[]
    for g,kind,j in stage_word(B,m):
        out,w=periodic_pass(v,g)
        if kind=='anchor':
            if first:
                assert g==P and w==0; first=False
            else:
                assert gamma[-1]==2*g
                gamma.pop(); assert w==P*(B-1)//2
        elif gamma[j]==2*B**clocks[j] and gamma[j]>2*B**j and g-B**j==B**clocks[j]:
            gamma[j]=2*B**j
            assert w==P*(B-1)//2; activations.append(j)
        else:
            assert w==0
        expected=raw_period(B,gamma)
        assert out==[expected[r%len(expected)]+len(expected)*(r//len(expected)) for r in range(P)]
        v=out; totals.update(periodic_passes=1,periodic_moves=w)
    assert len(activations)==sum(k>j for j,k in enumerate(clocks))
    assert v==list(range(P))
    for j in range(m):
        old=2*P+B**j
        assert all(original[r]<original[(r+old)%P]+P*((r+old)//P) for r in range(P))
    totals['clock_lists']+=1


def literal_pass(a,g):
    W=C=0
    for root in range(g,len(a)):
        at=root; key=a[at]
        while at>=g:
            C+=1
            if a[at-g]<key: break
            a[at]=a[at-g]; at-=g; W+=1
        a[at]=key
    return W,C,max(0,len(a)-g)


def finite_history(B,clocks,totals):
    m=len(clocks); P=B**m; gamma=[2*B**k for k in clocks]
    periodic=raw_period(B,gamma); D=P*m*(B-1)
    word=[(2*P+B**j,'old',j) for j in range(m-1,-1,-1)]+stage_word(B,m)
    L=len(word); N=P*((16*D*(L+1)+P-1)//P)
    raw=[periodic[i%P]+P*(i//P) for i in range(N)]
    ordered=sorted(raw); assert len(set(raw))==N
    rank={v:i for i,v in enumerate(ordered)}; x=[rank[v] for v in raw]
    W=C=S=0
    for t,(g,kind,j) in enumerate(word):
        out,periodw=periodic_pass(periodic,g)
        w,c,s=literal_pass(x,g); W+=w; C+=c; S+=s
        if kind=='old': assert w==0 and out==periodic
        radius=4*D*(t+1)
        if radius<N-radius:
            for i in range(radius,N-radius):
                assert ordered[x[i]]==out[i%P]+P*(i//P)
                totals['finite_bulk_checks']+=1
        periodic=out
    assert x==list(range(N))
    totals.update(finite_histories=1,finite_passes=L,finite_moves=W,finite_comparisons=C,finite_scans=S)
    return dict(B=B,clocks=clocks,N=N,D=D,passes=L,moves=W,comparisons=C,scans=S)


def main():
    rng=Random(28102026); totals=Counter(); rows=[]
    for B,m in [(2,1),(2,2),(2,3),(2,4),(2,5),(3,2),(3,3),(4,2),(5,2),(6,2)]:
        choices=list(product(*(range(j,m+1) for j in range(m))))
        if len(choices)>160: choices=rng.sample(choices,160)
        for clock in choices: periodic_history(B,clock,totals)
    for B,clocks in [(2,[3,1,3]),(2,[2,3,2]),(3,[2,1]),(3,[1,2]),(4,[2,1])]:
        rows.append(finite_history(B,clocks,totals))
    out=dict(scope='Arbitrary independent power clocks; no carry cone. Fresh periodic entire-runner checks plus literal original rank-standardized finite words.',totals=dict(totals),finite_histories=rows)
    Path('scratch-agent-oct28-lower-independent-digit-clocks-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals),finite_cases=len(rows))))


if __name__=='__main__': main()
