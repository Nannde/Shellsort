"""Independent all-threshold support and explicit-character source audit.

No constructor/kernel/old-verifier imports. Writes only its own audit.
Analytic proof supplies unbounded parameters; finite checks are scoped.
"""
from pathlib import Path
from math import prod
from fractions import Fraction
import random
import json


def support(R, J):
    return {1} | {R**k + r for k in range(1, J-1) for r in range(1, 2*k+1)}


def inversion_count(x):
    if len(x)<2:
        return list(x), 0
    mid=len(x)//2
    l,L=inversion_count(x[:mid]); r,R=inversion_count(x[mid:])
    out=[];i=j=0;total=L+R
    while i<len(l) and j<len(r):
        if l[i]<r[j]:out.append(l[i]);i+=1
        else:out.append(r[j]);j+=1;total+=len(l)-i
    return out+l[i:]+r[j:],total


def insertion(x, g):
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
    thresholds=phase_checks=parameter_checks=exponent_checks=0
    product_rows=[]
    for R,J in [(16,4),(16,6),(17,4),(17,6),(32,4),(64,4),(256,4)]:
        N=R**J;A=R*R;S=support(R,J)
        assert len(S)==1+(J-2)*(J-1)
        assert all(1<=g<N and 2*g<=N for g in S)
        B=sum(N-g for g in S)
        assert 2*B>=N*len(S) and B<=N*len(S)
        min_ratio=None
        for d in range(16,N//A+1):
            j=1;h=R
            while h<d:j+=1;h*=R
            assert j<=J-2 and 2*j<d and h<=R*d
            cluster=[h+r for r in range(1,2*j+1)]
            effective=[g for g in cluster if g%d]
            assert len(effective)>=2*j-1
            cluster_product=1
            for g in effective:
                c=(g-1)//d
                b=(A+c-1)//c
                assert 1<=c<=R and c<A//2 and b>=R
                cluster_product*=b
            bins=[(A+(g-1)//d-1)//((g-1)//d) for g in S
                  if 1<=(g-1)//d<A//2 and g%d]
            L=prod(bins)
            assert L>=cluster_product>=R**(2*j-1)>=h>=d
            assert 16*L>d
            ratio=(16*L,d)
            if min_ratio is None or ratio[0]*min_ratio[1]<min_ratio[0]*ratio[1]:
                min_ratio=ratio
            thresholds+=1
        product_rows.append(dict(R=R,J=J,N=N,A=A,distinctGaps=len(S),
                                 thresholdCount=N//A-15,
                                 minSixteenProductOverD=min_ratio,
                                 scope='EVERY integer threshold at these bounded supports'))

    for R in [16,17,32,64,256,1024]:
        for J in range(4,130,2):
            j=J//2;d=R**j;N=d*d;T=d//(2*j)
            assert d>=256 and T>=32 and d*T<=N and 4*j-4<d
            assert T*4*j>=d
            assert R**(j-1)+2*(j-1)<d
            assert 2*R**(J-2)<=N//2
            parameter_checks+=1
            for k in range(j,J-1):
                for r in [1,2*k]:
                    g=R**k+r;c=(g-1)//d
                    assert g%d==r and c==R**(k-j)
                    bound=(T*r+d-1)//d
                    ceil_ratio=(k+j-1)//j
                    assert bound<=ceil_ratio<=c
                    phase_checks+=1
    for s in range(3,13):
        K=2**s;R=2**K;A=R*R;J=A//K
        assert J%2==0 and K*J==A
        assert J==2**(2*K-s)
        assert A==R*R and A>=65536
        # log2(N)=A is an exact integer identity. N is NOT materialized.
        exponent_checks+=1

    rng=random.Random(374061)
    generator_cases=generator_budget_checks=generator_gap_checks=0
    generator_rows=[]
    for experiment in range(6):
        d=1024+256*experiment;T=32;B=[8,8];L=prod(B)
        h=[rng.randrange(1,d),rng.randrange(1,d)]
        representations={}
        for a in [-1,0,1]:
            for b in [-1,0,1]:
                r=(a*h[0]+b*h[1])%d
                if not r:continue
                c=8+experiment%4
                g=c*d+r
                representations[g]=(a,b)
                assert T*sum(Fraction(abs(v),base) for v,base in zip((a,b),B))<=c
                assert (a*h[0]+b*h[1]-g)%d==0
                generator_budget_checks+=1
        assert 16*L<=d
        seen={}
        for z in range(L+1):
            box=tuple(base*((z*gen)%d)//d for gen,base in zip(h,B))
            if box in seen:
                u=z-seen[box];break
            seen[box]=z
        else:raise AssertionError('Missing generator-box collision')
        assert 1<=u<=L
        for gen,base in zip(h,B):
            assert base*min(u*gen%d,d-u*gen%d)<d
        E=set(representations)|{d,(T//2)*d+1}
        F=[T*min(u*r%d,d-u*r%d)//d for r in range(d)]
        for g in E:
            c=(g-1)//d
            assert all(F[r]-F[(r+g)%d]<=c for r in range(d))
            generator_gap_checks+=1
        N=d*T;offset=sum(F)
        raw=[i+d*F[i%d]-offset for i in range(N)]
        assert len(set(raw))==N
        _,I=inversion_count(raw)
        assert 8192*I>=N*d*T
        generator_cases+=1
        generator_rows.append(dict(d=d,T=T,generators=h,bins=B,character=u,
                                   admittedGaps=sorted(E),inversions=I,
                                   scope='Literal finite source; no full sorting history here'))
    actual_rows=[];Wtotal=Ctotal=passes=held=inert=0
    for R,J,full_length in [(16,4,True),(17,4,False),(32,4,False)]:
        S=support(R,J);j=J//2;d=R**j;T=d//(2*j)
        N=R**J if full_length else d*T
        E={g for g in S if g>=d}
        F=[T*min(r,d-r)//d for r in range(d)];offset=sum(F)
        raw=[i+d*F[i%d]-offset for i in range(N)]
        assert len(set(raw))==N
        ranks={v:i for i,v in enumerate(sorted(raw))}
        x=[ranks[v] for v in raw]
        _,I=inversion_count(x)
        assert 8192*I>=N*d*T
        for g in E:
            assert all(x[i]<x[i+g] for i in range(N-g))
        middle=sorted(S-{1,R+1});rng.shuffle(middle)
        word=[R+1]+middle+[d+1,R+2,1]
        cur=x;W=C=0
        for index,g in enumerate(word):
            cur,w,c=insertion(cur,g)
            if index==0:assert w>0
            if g>=d:assert w==0;inert+=1
            for q in E:
                assert all(cur[i]<cur[i+q] for i in range(N-q));held+=1
            W+=w;C+=c;passes+=1
        assert cur==list(range(N)) and (2*d-3)*W>=I
        assert 8192*(2*d-3)*W>=N*d*T
        assert C>=sum(N-g for g in word)
        if full_length:
            assert 32768*J*W>=N*d
        Wtotal+=W;Ctotal+=C
        actual_rows.append(dict(R=R,J=J,N=N,d=d,T=T,fullTheoremLength=full_length,
                                word=word,inversions=I,moves=W,comparisons=C))

    audit=dict(scope='All-threshold certificate failure plus explicit same-input move '
                     'lower for clustered supports. No upper or average move lower.',
               leanVerified=False,allIntegerThresholdChecks=thresholds,
               sourceParameterChecks=parameter_checks,explicitPhaseChecks=phase_checks,
               infiniteSubsequenceExponentChecks=exponent_checks,
               actualWholeHistories=len(actual_rows),actualPasses=passes,
               heldLargeOrderChecks=held,inertLargePasses=inert,
               actualMoves=Wtotal,actualComparisons=Ctotal,
               weightedGeneratorCases=generator_cases,
               weightedGeneratorBudgetChecks=generator_budget_checks,
               weightedGeneratorGapChecks=generator_gap_checks,
               productRows=product_rows,actualRows=actual_rows,generatorRows=generator_rows)
    Path('scratch-root-clustered-support-product-gate-failure-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k not in ['productRows','actualRows','generatorRows']},
                     ensure_ascii=False))


if __name__=='__main__':main()
