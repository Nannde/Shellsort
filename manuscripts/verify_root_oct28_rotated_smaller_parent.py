"""Independent RP exact-parent and complete ordinary history checks."""
from collections import Counter
from pathlib import Path
from random import Random
import json
import math


def places(H,B):
    ds=[]
    d=1
    while d<H:
        ds.append(d)
        d*=B
    return ds


def parent(H,R,B,cold,d):
    rho=2*R+3
    c=cold*pow(rho-B,-1,H)%H
    r=c*d%H
    far=c*B*d%H
    old=cold*d%(R*H)
    assert (rho*r-old-far)%H==0
    q=(rho*r-old-far)//H
    a=rho-R-1+q
    assert q>=-R and a>=2
    g=H+r
    assert rho*g==R*H+old+H+far+a*H
    b=B-1+(B*r-far)//H
    assert b>=0 and B*g==H+far+b*H
    if B*d>=H:
        assert far==0
    return g,(B-1)*(rho-1)


def held(x,g):
    return all(x[i]<x[i+g] for i in range(max(0,len(x)-g)))


def run(x,g):
    pairs=[]
    comparisons=0
    for root in range(g,len(x)):
        key=x[root]
        at=root
        while at>=g:
            comparisons+=1
            if x[at-g]<key:
                break
            pairs.append((x[at-g],key))
            x[at]=x[at-g]
            at-=g
        x[at]=key
    return pairs,comparisons,max(0,len(x)-g)


def main():
    totals=Counter()
    for H in [2,4,8,16,32,64,128]:
        for B in [2,4,8,16,32]:
            for R in [2,4,8,16]:
                for cold in range(1,R*H,2):
                    for d in places(H,B):
                        parent(H,R,B,cold,d)
                        totals['integer_parents']+=1
                        totals['partial_top_parents']+=B*d>H
    for B in [2,4,8,16,32,64]:
        for R in [2,4,8,16,32]:
            rho=2*R+3
            limit=B*rho
            helds=[False]*(limit+1)
            helds[0]=True
            for i in range(1,limit+1):
                helds[i]=(i>=B and helds[i-B]) or (i>=rho and helds[i-rho])
            assert sum(not z for z in helds[1:])==(B-1)*(rho-1)//2
            totals['semigroup_pairs']+=1
    rng=Random(28102803)
    examples=[]
    for H in [8,16,32]:
        for B in [2,4,8]:
            for R in [2,4]:
                for trial in range(5):
                    cold=rng.randrange(1,R*H,2)
                    rho=2*R+3
                    c=cold*pow(rho-B,-1,H)%H
                    n=8*R*H+37
                    x=list(range(n))
                    if trial==0:
                        x.reverse()
                    else:
                        rng.shuffle(x)
                    old=[R*H]+[R*H+cold*d%(R*H) for d in places(R*H,B)[::-1]]
                    current=[H+c*d%H for d in places(H,B)[::-1]]
                    W=C=S=0
                    for g in old+[H]:
                        pairs,comp,scan=run(x,g)
                        W+=len(pairs); C+=comp; S+=scan
                    for d,g in zip(places(H,B)[::-1],current):
                        pg,U=parent(H,R,B,cold,d)
                        assert pg==g and held(x,B*g) and held(x,rho*g)
                        expected=[]
                        for i in range(n):
                            for j in range(i+g,n,g):
                                if x[i]>x[j]:
                                    expected.append((x[i],x[j]))
                        degree=Counter()
                        for a,b in expected:
                            degree[a]+=1; degree[b]+=1
                        assert max(degree.values(),default=0)<=U
                        pairs,comp,scan=run(x,g)
                        assert set(pairs)==set(expected) and len(pairs)==len(expected)
                        W+=len(pairs); C+=comp; S+=scan
                        totals['actual_parent_and_degree_checks']+=1
                        totals['current_row_moves']+=len(pairs)
                    pairs,comp,scan=run(x,1)
                    W+=len(pairs); C+=comp; S+=scan
                    assert x==list(range(n))
                    T=len(old)+len(current)+2
                    totals.update(histories=1,passes=T,moves=W,comparisons=C,scans=S)
                    examples.append(dict(H=H,B=B,R=R,cold=cold,c=c,n=n,passes=T,moves=W,comparisons=C,scans=S))
    output=dict(scope='RP exact positive integer parents, coprime-semigroup degree, actual acquired old tables and current rotated rows with final1',totals=dict(totals),histories=examples)
    Path('verify_root_oct28_rotated_smaller_parent.json').write_text(json.dumps(output,indent=2),encoding='utf-8')
    print(json.dumps(totals))


if __name__=='__main__':
    main()
