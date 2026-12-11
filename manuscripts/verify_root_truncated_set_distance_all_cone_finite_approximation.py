"""Independent finite truncated-set capacity audit, including disconnected cones.

Literal arrays and full feasible-vector search; no old tools imported.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction
import random
import json


def inv(x):
    if len(x)<2:return list(x),0
    mid=len(x)//2;l,L=inv(x[:mid]);r,R=inv(x[mid:])
    out=[];i=j=0;total=L+R
    while i<len(l) and j<len(r):
        if l[i]<r[j]:out.append(l[i]);i+=1
        else:out.append(r[j]);j+=1;total+=len(l)-i
    return out+l[i:]+r[j:],total


def raw(F,N):
    d=len(F);S=sum(F)
    return [i+d*F[i%d]-S for i in range(N)]


def distance_matrix(d,edges):
    D=[[0 if r==s else 10**9 for s in range(d)] for r in range(d)]
    for s,c in edges:
        for r in range(d):D[r][(r+s)%d]=min(D[r][(r+s)%d],c)
    for k in range(d):
        for r in range(d):
            for s in range(d):D[r][s]=min(D[r][s],D[r][k]+D[k][s])
    return D


def enumerate_vectors(d,edges,cap):
    current=[]
    def visit():
        r=len(current)
        if r==d:
            if min(current)==0:yield tuple(current)
            return
        lo=0;hi=cap
        for s,c in edges:
            target=(r+s)%d;origin=(r-s)%d
            if target<r:hi=min(hi,current[target]+c)
            if origin<r:lo=max(lo,current[origin]-c)
        for v in range(lo,hi+1):
            current.append(v);yield from visit();current.pop()
    yield from visit()


def insertion(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    assert C>=len(a)-g
    return a,W,C


def main():
    cases=[(3,[]),(3,[(1,1)]),(4,[(2,1)]),(4,[(2,0)]),
           (4,[(1,1),(3,1)]),(5,[(1,1),(2,1)]),(6,[(1,1),(5,1)])]
    rows=[];feasible=subsets=medianbounds=inventorybounds=constraints=0
    for d,edges in cases:
        D=distance_matrix(d,edges);diam=max(max(row) for row in D)
        for q in [2,3,4]:
            for b in sorted({0,1,d-1}):
                N=q*d+b;m=(N+d-1)//d;cap=min((d-1)*m,diam)
                family=[]
                for mask in range(1,1<<d):
                    A=[r for r in range(d) if mask>>r&1]
                    P=tuple(min(q,min(D[r][a] for a in A)) for r in range(d))
                    Q=tuple(-min(q,min(D[a][r] for a in A)) for r in range(d))
                    for F in [P,Q]:
                        assert max(F)-min(F)<=q
                        assert all(F[r]-F[(r+s)%d]<=c for s,c in edges for r in range(d))
                        constraints+=d*len(edges);family.append(F);subsets+=1
                values={F:inv(raw(F,N))[1] for F in family}
                bestSet=max(values.values());best=0
                for F in enumerate_vectors(d,edges,cap):
                    feasible+=1;_,I=inv(raw(F,N));best=max(best,I)
                    mu=sorted(F)[d//2]
                    A=[r for r in range(d) if F[r]<=mu];B=[r for r in range(d) if F[r]>=mu]
                    P=tuple(min(q,min(D[r][a] for a in A)) for r in range(d))
                    Q=tuple(-min(q,min(D[a][r] for a in B)) for r in range(d))
                    Gq=sum(min(abs(F[r]-F[s]),q) for r in range(d) for s in range(r+1,d))
                    side=max(inv(raw(P,q*d))[1],inv(raw(Q,q*d))[1])
                    assert 8*side>=(q-1)*Gq;medianbounds+=1
                    assert Fraction(q*(q-1),8*m*m)*I<=max(values[P],values[Q])
                    assert m*m*Gq>=q*I;inventorybounds+=1
                assert bestSet<=best<=36*bestSet
                if b==0:assert best<=16*bestSet
                rows.append(dict(d=d,edges=edges,N=N,q=q,m=m,completeHeightCap=cap,
                                 exactFullConeFiniteOptimum=best,bestTruncatedSet=bestSet,
                                 disconnected=diam==10**9))

    rng=random.Random(382061)
    actual=[];moves=comparisons=passes=inert=held=0
    # Disconnected full-period E has even shifts only; relative components
    # unbounded before truncation, but set distances are finite at cap q.
    for d in [8,16,32]:
        N=3*d+1;q=N//d;M=d-1
        E={d+2,d+4,2*d+2}
        edges=[(g%d,(g-1)//d) for g in E]
        D=distance_matrix(d,edges);A=[r for r in range(d) if r%2==0]
        F=[min(q,min(D[r][a] for a in A)) for r in range(d)]
        assert max(F)==q and min(F)==0
        xraw=raw(F,N);_,I=inv(xraw)
        ranks={v:i for i,v in enumerate(sorted(xraw))};x=[ranks[v] for v in xraw]
        assert all(all(x[i]<x[i+g] for i in range(N-g)) for g in E)
        middle=list(E|{1,2,M});rng.shuffle(middle)
        word=[M]+middle+[min(E),2,1]
        cur=x;W=C=0
        for index,g in enumerate(word):
            cur,w,c=insertion(cur,g)
            if index==0:assert w>0
            if g in E:assert w==0;inert+=1
            for z in E:
                assert all(cur[i]<cur[i+z] for i in range(N-z));held+=1
            W+=w;C+=c;passes+=1
        assert cur==list(range(N)) and (2*M-1)*W>=I
        assert C>=W and C>=sum(N-g for g in word)
        moves+=W;comparisons+=C
        actual.append(dict(N=N,d=d,initialHeight=F,imposedLargeGaps=sorted(E),
                           word=word,inversions=I,moves=W,comparisons=C))
    audit=dict(scope='ALL finite common-cone inventory approximation by capped '
                     'directed set distances; includes disconnected/zero-cost cones. No algorithm upper.',
               leanVerified=False,completeFiniteConeCases=len(rows),
               enumeratedFeasibleFiniteSources=feasible,allSubsetCandidateSources=subsets,
               candidateConstraintChecks=constraints,exactMedianTruncatedBounds=medianbounds,
               allLengthInventoryRatioChecks=inventorybounds,
               actualWholeHistories=len(actual),actualPasses=passes,
               inertLargePasses=inert,heldLargeOrderChecks=held,
               actualMoves=moves,actualComparisons=comparisons,
               coneRows=rows,actualRows=actual)
    Path('scratch-root-truncated-set-distance-all-cone-finite-approximation-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k not in ['coneRows','actualRows']},ensure_ascii=False))


if __name__=='__main__':main()
