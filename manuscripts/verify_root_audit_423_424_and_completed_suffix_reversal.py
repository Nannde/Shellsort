"""Independent user-requested model audit, no frozen imports or writes.

Writes a NEW audit only. Chain inversion ranks/prefix records compute
actual insertion costs without the old shift kernels. A separate swap
kernel checks literal transitions and counts actual key comparisons.
"""
from bisect import bisect_left,insort
from collections import Counter
from itertools import combinations,permutations
from math import comb,gcd
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent

def chain_step(x,g):
    out=list(x);W=C=0
    assert 0<g<len(x)
    for r in range(g):
        chain=x[r::g];seen=[]
        for value in chain:
            k=bisect_left(seen,value)
            W+=len(seen)-k
            C+=len(seen)-k+int(k>0)
            insort(seen,value)
        out[r::g]=seen
    return tuple(out),W,C

def run(x,word):
    W=C=0
    for g in word:
        x,w,c=chain_step(x,g);W+=w;C+=c
    return x,W,C

def literal_swaps(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        j=i
        while j>=g:
            C+=1
            if a[j-g]<a[j]:break
            a[j-g],a[j]=a[j],a[j-g];W+=1;j-=g
    return tuple(a),W,C

def position_reach(N,G):
    # Full physical DAG reachability, independent of coin DP.
    rows=[0]*N
    for i in range(N-1,-1,-1):
        for g in G:
            if i+g<N:rows[i]|=(1<<(i+g))|rows[i+g]
    return rows

def basis(N,H,G):
    rows=position_reach(N,G);q=min(G)
    return tuple(e for e in range(H,H+q) if not (rows[0]>>e)&1)

def held(x,G):
    return all(x[i]<x[i+g] for g in G for i in range(len(x)-g))

def coin_membership(limit,G):
    seen={0}
    for n in range(1,limit+1):
        if any(n>=g and n-g in seen for g in G):seen.add(n)
    return seen

def thresholds(q,G):
    # A shortest nonnegative residue representation can be a simple
    # residue path, so (q-1)*max(G) suffices. No Dijkstra implementation.
    bound=q*max(G);seen=coin_membership(bound,G)
    return [min((v for v in seen if v%q==r),default=None) for r in range(q)]

def source(t,q):
    L=2*t
    return tuple(L*(q-1-i%q)+i//q for i in range(L*q))

def reversed_chains(x,q):
    z=list(x)
    for r in range(q):z[r::q]=list(reversed(z[r::q]))
    return tuple(z)

def inversions(x):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))

def records(x):
    least=len(x)+1;count=0
    for v in x:
        if v<least:least=v;count+=1
    return count

def main():
    audit=Counter();examples=[]
    # Arithmetic model423: full physical DAG and bounded coin enumeration
    # independently test the min-plus formula and priced basis deletion.
    for q in range(2,9):
        supports=[(q,)]+[(q,a) for a in range(q+1,2*q)]
        for G in supports:
            w=thresholds(q,G)
            for g in range(q,3*q):
                wp=thresholds(q,G+(g,));m=q//gcd(q,g)
                for r in range(q):
                    choices=[k*g+w[(r-k*g)%q] for k in range(m)
                             if w[(r-k*g)%q] is not None]
                    assert wp[r]==(min(choices) if choices else None)
                    audit['independentMinPlusResidues']+=1
                for H in (q,2*q+1,3*q):
                    N=2*H
                    if g>=N or any(a>=N for a in G):continue
                    B=basis(N,H,G);BP=basis(N,H,G+(g,))
                    saving=sum(N-e for e in B)-sum(N-e for e in BP)
                    deleted=[e for e in range(H,H+q)
                             if (w[e%q] is None or e<w[e%q])
                             and wp[e%q] is not None and wp[e%q]<=e]
                    assert saving==sum(N-e for e in deleted)
                    audit['independentPhysicalBasisMarginals']+=1

    # ALL actual held entries for multiple-constraint supports as well
    # as single q; test complete band closure and independent kernels.
    for N in (4,6,8):
        H=N//2
        for q in range(2,H+1):
            supports=[(q,)]+[(q,a) for a in range(q+1,N)]
            for G in supports:
                B=basis(N,H,G)
                for x in permutations(range(N)):
                    if not held(x,G):continue
                    y0,w0,c0=run(x,B)
                    assert held(y0,tuple(range(H,N)))
                    assert c0==sum(N-e for e in B)
                    for g in range(q,N):
                        BP=basis(N,H,G+(g,))
                        y,w,c=chain_step(x,g)
                        assert (y,w,c)==literal_swaps(x,g)
                        y1,w1,c1=run(y,BP)
                        D=sum(N-e for e in B)-sum(N-e for e in BP)
                        assert c+c1-c0==c-D
                        assert held(y1,tuple(range(H,N)))
                        assert held(y,G+(g,))
                        audit['allHeldEntry423Identities']+=1

    # Non-submodularity checked from physical reachability, not Apéry.
    for d in range(1,17):
        N=20*d;H=10*d;q=4*d
        V=[sum(N-e for e in basis(N,H,(q,)+A))
           for A in ((),(6*d,),(7*d,),(6*d,7*d))]
        assert V[0]-V[1]==10*d and V[2]-V[3]==17*d
        audit['independentComplementarityScales']+=1

    # Independent424 lag/record and common-original checks, legal
    # nondegenerate and t1 boundary cases, not just q=2t.
    for t in range(1,11):
        L=2*t
        for q in range(L,3*L+1):
            N=L*q;H=N//2;x=source(t,q);g=q+1
            y,w,c=chain_step(x,g)
            assert (y,w,c)==literal_swaps(x,g)
            assert sorted(x)==list(range(N)) and held(x,(q,))
            assert w==(q-1)*comb(L,2)-comb(L,3)
            assert c-w==comb(L-1,2)
            B=basis(N,H,(q,));BP=basis(N,H,(q,g))
            z=reversed_chains(x,q)
            a,wa,ca=run(z,(q,)+B)
            b,wb,cb=run(z,(q,g)+BP)
            delta=(t-1)*(6*t*q-8*t*t+7*t-6)
            assert 6*(cb-ca)==delta
            assert run(z,(q,))==(x,q*comb(L,2),q*comb(L,2))
            audit['independent424SourceCases']+=1

    # NEW all-size suffix proof tested against both outputs, records,
    # every intermediate two-row stage and the actual full words.
    for t in range(1,33):
        q=2*t;N=q*q;H=N//2;x=source(t,q);z=reversed_chains(x,q)
        B=tuple(H+a for a in range(1,q))
        BP=tuple(H+a for a in range(t+1,q))
        y,w,c=chain_step(x,q+1)
        expected_y=tuple((i//q)*q+q-1-i%q for i in range(N))
        assert y==expected_y
        # Literal chain permutation certificate of antidiagonal reflection.
        for i in range(N):
            k,r=divmod(i,q);j=(q-1-r)*q+q-1-k
            assert x[j]==y[i] and (j-i)%(q+1)==0
            audit['antidiagonalChainPositions']+=1
        yy,wy,cy=run(y,BP);assert yy==y and wy==0
        v,wd,cd=run(x,B)
        expected_v=tuple((0 if i//q<t else H)
                         +t*(q-1-i%q)+(i//q)%t for i in range(N))
        assert v==expected_v
        assert records(y)==records(v)==q
        assert chain_step(y,1)[1]==q*comb(q,2)
        assert chain_step(v,1)[1]==comb(q,2)*t*(t+1)
        endA,WA,CA=run(z,(q,)+B+(1,))
        endB,WB,CB=run(z,(q,q+1)+BP+(1,))
        assert endA==endB==tuple(range(N))
        assert 6*(CB-CA)==(t-1)*(-12*t**3+10*t*t+7*t-6)
        assert 3*(WB-WA)==-t*(t-1)*(2*t-1)*(3*t-1)
        assert 8*WA==q**4+7*q**3-8*q*q
        assert 8*CA==q**4+9*q**3-6*q*q-4*q
        assert 6*WB==q*(q-1)*(8*q-1)
        assert 24*CB==38*q**3-21*q*q-38*q+24
        if t>=2:assert CB<CA and WB<WA
        audit['completeSameOriginalSortingPairs']+=1
        # Verify the two-row induction separately in actual numeric gates.
        Lvals=list(range(2*q-2,-1,-2));Rvals=list(range(2*q-1,0,-2))
        for a in range(1,q):
            swaps=0
            for r in range(q-a):
                if Lvals[r]>Rvals[r+a]:
                    Lvals[r],Rvals[r+a]=Rvals[r+a],Lvals[r];swaps+=1
            assert swaps==q-a
            assert Lvals==[2*(q-1-r)-a if r<q-a else q-1-r for r in range(q)]
            assert Rvals==[2*q-1-r if r<a else 2*q-1-2*r+a for r in range(q)]
            audit['twoRowInductionStages']+=1
        if t<=5:
            examples.append(dict(t=t,q=q,N=N,directW=WA,directC=CA,
                                 acquireW=WB,acquireC=CB,
                                 prefixComparisonDifference=(4*t**3+3*t*t-13*t+6)//6,
                                 fullComparisonDifference=CB-CA))

    result=dict(scope='Independent423/424 model audit plus exact full-sort suffix reversal on the424 source',
                leanVerified=False,verdict423='Valid local equations under stated hypotheses',
                verdict424='Valid prefix equations; complete-sort interpretation reverses on this source',
                **dict(audit),examples=examples)
    (ROOT/'scratch-root-audit-423-424-and-completed-suffix-reversal-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
