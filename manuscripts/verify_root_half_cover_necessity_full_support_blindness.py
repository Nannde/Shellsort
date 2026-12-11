"""Independent half-cover arithmetic and complete-support method boundary.

No old kernel/constructor/verifier imported. Closed atoms run literally.
"""
from pathlib import Path
from itertools import permutations,product
from math import comb
from fractions import Fraction
import json


def distance(d,edges):
    D=[None]*d;D[0]=0
    # Exact nonnegative cyclic paths, Bellman-Ford to fixed point.
    changed=True
    while changed:
        changed=False
        for r in range(d):
            if D[r] is None:continue
            for s,c in edges:
                v=(r+s)%d;nxt=D[r]+c
                if D[v] is None or nxt<D[v]:D[v]=nxt;changed=True
    return D


def inv(x):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))


def insertion(x,g,check_adjacent=False):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        j=i
        while j>=g:
            C+=1
            if a[j-g]<a[j]:break
            if check_adjacent:assert a[j-g]==a[j]+1
            a[j-g],a[j]=a[j],a[j-g];j-=g;W+=1
    assert C>=len(a)-g
    return a,W,C


def main():
    representation_checks=cheap_counts=halfcover_cases=arithmetic=finiteperm=0
    for d in range(2,33):
        for edges in [[(1,1)],[(2%d,1)],[(1,1),(d-1,2)],[(s,1) for s in range(1,d)]]:
            edges=[(s,c) for s,c in edges if s]
            if len(edges)>3:
                Bs=[1,2]
            else:Bs=list(range(6))
            D=distance(d,edges)
            for B in Bs:
                reachable={r for r,v in enumerate(D) if v is not None and v<=B}
                costs={}
                for s,c in edges:costs[s]=min(costs.get(s,c),c)
                retained=[(s,c) for s,c in costs.items() if c<=B]
                if len(retained)<=3:
                    count=0;residues=set()
                    for vector in product(range(B+1),repeat=len(retained)):
                        if sum(c*n for (s,c),n in zip(retained,vector))<=B:
                            count+=1;residues.add(sum(s*n for (s,c),n in zip(retained,vector))%d)
                    assert residues==reachable
                    assert len(reachable)<=count<=comb(B+len(retained),len(retained));representation_checks+=1
                else:
                    # Uniform costs1: representation bound is exactly the
                    # ordinary stars-and-bars count of <=B occurrences.
                    assert all(c==1 for s,c in retained)
                    assert len(reachable)<=comb(B+len(retained),len(retained));cheap_counts+=1
                halfcover_cases+=1
            t=1+(d-1).bit_length()
            for q in [2,3,8]:
                for b in [0,1,d-1]:
                    N=q*d+b
                    for L in [0,1,q]:
                        certificate=Fraction(q*d*d*L,128*t*(2*d-3))
                        assert certificate>=Fraction(N*L,384*t)
                        if b==0:assert certificate>=Fraction(N*L,256*t)
                        arithmetic+=1

    for N in range(2,9):
        for x in permutations(range(N)):
            I=inv(x)
            maxspan=max([0]+[j-i for i in range(N) for j in range(i+1,N) if x[i]>x[j]])
            for M in range(max(1,maxspan),N):
                assert all(x[i]<x[i+g] for g in range(M+1,N) for i in range(N-g))
                assert I<=N*M-M*(M+1)//2
                assert Fraction(I,2*M-1)<=N
                finiteperm+=1

    rows=[];moves=comparisons=passes=adjacent=0
    for H in range(1,129):
        N=2*H;x=list(range(1,N,2))+list(range(0,N,2))
        assert inv(x)==H*(H+1)//2
        W=C=0;fees=[]
        for g in range(N-1,0,-1):
            x,w,c=insertion(x,g,check_adjacent=True)
            assert w==(g if g<=H else 0)
            W+=w;C+=c;passes+=1;adjacent+=w
            if H<=8:fees.append([g,w,c])
        assert x==list(range(N)) and W==H*(H+1)//2
        moves+=W;comparisons+=C
        rows.append(dict(N=N,H=H,wholeMoves=W,wholeComparisons=C,
                         initialStaticCertificateUpper=N,actualPassFees=fees))
    audit=dict(scope='All-order weighted half-cover necessity and unavoidable initial-held-large '
                     'Inv/(2M-1) certificate ceiling on complete support; not a universal cost bound.',
               leanVerified=False,weightedRepresentationChecks=representation_checks,
               uniformGeneratorCountChecks=cheap_counts,halfCoverReachabilityCases=halfcover_cases,
               exactNecessaryConstantChecks=arithmetic,heldLargeFinitePermutationChecks=finiteperm,
               descendingFullSupportWholeHistories=len(rows),actualPasses=passes,
               adjacentNumericRankSuccessChecks=adjacent,actualMoves=moves,actualComparisons=comparisons,
               rows=rows)
    Path('scratch-root-half-cover-necessity-full-support-blindness-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
