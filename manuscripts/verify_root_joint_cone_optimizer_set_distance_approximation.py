"""Independent literal/exhaustive joint-source and set-distance audit.

Reads new solver output as DATA; imports no optimizer/kernel/old verifier.
Only independently tractable reports are called cross-exhausted.
"""
from pathlib import Path
from itertools import product
import random
import json


def raw(F,N):
    d=len(F);total=sum(F)
    return [i+d*F[i%d]-total for i in range(N)]


def inv(x):
    if len(x)<2:return list(x),0
    m=len(x)//2;l,L=inv(x[:m]);r,R=inv(x[m:])
    out=[];i=j=0;total=L+R
    while i<len(l) and j<len(r):
        if l[i]<r[j]:out.append(l[i]);i+=1
        else:out.append(r[j]);j+=1;total+=len(l)-i
    return out+l[i:]+r[j:],total


def G(F):
    return sum(abs(F[r]-F[s]) for r in range(len(F)) for s in range(r+1,len(F)))


def matrix(d,steps):
    D=[[0 if r==s else 10**9 for s in range(d)] for r in range(d)]
    for r in range(d):
        for s,c in steps:D[r][(r+s)%d]=min(D[r][(r+s)%d],c)
    for k in range(d):
        for r in range(d):
            for s in range(d):D[r][s]=min(D[r][s],D[r][k]+D[k][s])
    assert all(v<10**9 for row in D for v in row)
    return D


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


def feasible_vectors(d,steps,diameter):
    """Independent complete depth-first height enumeration, pruning only
    constraints whose endpoints have already been assigned."""
    current=[]
    def visit():
        r=len(current)
        if r==d:
            if min(current)==0:yield tuple(current)
            return
        lo=0;hi=diameter
        for s,c in steps:
            target=(r+s)%d
            if target<r:hi=min(hi,current[target]+c)
            origin=(r-s)%d
            if origin<r:lo=max(lo,current[origin]-c)
        for value in range(lo,hi+1):
            current.append(value)
            yield from visit()
            current.pop()
    yield from visit()


def main():
    rng=random.Random(381061)
    configs=[(3,[1]),(4,[1,3]),(5,[1,2]),(6,[1,5]),(6,list(range(1,6))),
             (7,[1,2]),(8,[1,3]),(8,list(range(1,8))),(10,[1,4])]
    feasible_count=median_checks=subsets=finitebounds=literalcounts=0
    known={};rows=[]
    for d,shifts in configs:
        steps=[(s,1) for s in shifts];D=matrix(d,steps);diam=max(max(row) for row in D)
        family=[]
        for mask in range(1,1<<d):
            A=[r for r in range(d) if mask>>r&1]
            P=[min(D[r][a] for a in A) for r in range(d)]
            Q=[-min(D[a][r] for a in A) for r in range(d)]
            for F in [P,Q]:
                assert max(F)-min(F)<=diam
                assert all(F[r]-F[(r+s)%d]<=c for s,c in steps for r in range(d))
                family.append(F);subsets+=1
        maxG=maxInv4=maxInvlong=0
        q=diam+1;N=q*d
        vectors=list(feasible_vectors(d,steps,diam))
        if d<=6:
            brute={F for F in product(range(diam+1),repeat=d) if min(F)==0 and
                   all(F[r]-F[(r+s)%d]<=c for s,c in steps for r in range(d))}
            assert set(vectors)==brute
        for F in vectors:
            assert min(F)==0 and all(F[r]-F[(r+s)%d]<=c for s,c in steps for r in range(d))
            feasible_count+=1;gini=G(F);maxG=max(maxG,gini)
            mu=sorted(F)[d//2]
            A=[r for r in range(d) if F[r]<=mu];B=[r for r in range(d) if F[r]>=mu]
            P=[min(D[r][a] for a in A) for r in range(d)]
            Q=[-min(D[b][r] for b in B) for r in range(d)]
            assert 2*len(A)>=d and 2*len(B)>=d
            assert all(P[r]>=max(0,F[r]-mu) and -Q[r]>=max(0,mu-F[r]) for r in range(d))
            assert 4*max(G(P),G(Q))>=gini;median_checks+=1
            _,I=inv(raw(F,N));assert 2*I>=q*gini and I<=q*gini
            maxInvlong=max(maxInvlong,I);finitebounds+=1
            _,I4=inv(raw(F,4*d));maxInv4=max(maxInv4,I4);literalcounts+=2
        subsetG=max(map(G,family))
        subsetInv=max(inv(raw(F,N))[1] for F in family)
        assert subsetG<=maxG<=4*subsetG
        assert subsetInv<=maxInvlong<=8*subsetInv
        known[(d,tuple(shifts))]=maxInv4
        rows.append(dict(d=d,shifts=shifts,directedDiameter=diam,
                         exactMaxGini=maxG,exactMaxFiniteInvAt4d=maxInv4,
                         longN=N,exactMaxFiniteInvLong=maxInvlong,
                         bestSubsetGini=subsetG,bestSubsetFiniteInvLong=subsetInv,
                         scope='ALL normalized feasible heights exhausted using proved diameter bound'))

    # Disconnected d8/gaps10,14: exact component decomposition plus380 cap.
    d=8;N=32;cap=(d-1)*4
    local=[F for F in product(range(3),repeat=4)
           if min(F)==0 and all(abs(F[r]-F[(r+1)%4])<=1 for r in range(4))]
    bestDisc=0;disc_cases=0
    for A in local:
        for B in local:
            for offset in range(-cap,cap+1):
                F=[A[r//2] if r%2==0 else B[r//2]+offset for r in range(d)]
                if max(F)-min(F)>cap:continue
                assert all(abs(F[r]-F[(r+2)%d])<=1 for r in range(d))
                _,I=inv(raw(F,N));bestDisc=max(bestDisc,I);disc_cases+=1
    known[(8,(2,6))]=bestDisc

    binary_cases=0
    for d in range(2,65):
        for q in [1,2,4]:
            a=d//2;F=[1]*a+[0]*(d-a);_,I=inv(raw(F,q*d))
            assert I==q*(d*d//4) and G(F)==d*d//4
            if d<=16:
                centerInv=max(inv(raw([int(r!=b) for r in range(d)],q*d))[1] for b in range(d))
                assert centerInv==q*(d-1)
            binary_cases+=1
        if d<=12:
            best=max(inv(raw(F,4*d))[1] for F in product([0,1],repeat=d))
            assert best==4*(d*d//4)
    reports=json.loads(Path('scratch-root-joint-finite-cone-optimizer-lab.json').read_text())['rows']
    exact_reports=independent_reports=unknown_reports=0
    for report in reports:
        if not report.get('exact'):
            assert report['status']=='unknown' or report.get('exact')==False
            unknown_reports+=1;continue
        exact_reports+=1
        F=report['witness'];d=report['d'];N=report['N']
        if N<=10000:
            _,I=inv(raw(F,N))
        else:
            assert N%d==0 and report['gaps']==list(range(d+1,2*d))
            assert min(F)==0 and max(F)<=1
            a=sum(F)
            backward=sum(F[r]==0 and F[s]==1 for r in range(d) for s in range(r+1,d))
            I=(N//d)*a*(d-a)-backward
        assert I==report['optimum']
        assert all(F[r]-F[(r+g)%d]<=(g-1)//d for g in report['gaps'] for r in range(d))
        key=(d,tuple(g-d for g in report['gaps']))
        if key in known and N==4*d:
            assert known[key]==I;independent_reports+=1
        elif report['gaps']==list(range(d+1,2*d)):
            assert I==(N//d)*(d*d//4);independent_reports+=1

    actual=[];moves=comparisons=passes=inert=held=0
    for d in [8,16,32]:
        N=8*d;a=d//2;F=[1]*a+[0]*(d-a);xraw=raw(F,N)
        ranks={v:i for i,v in enumerate(sorted(xraw))};x=[ranks[v] for v in xraw]
        _,I=inv(x);assert I==8*a*(d-a)
        E=set(range(d+1,2*d));M=d-1
        mid=list(E|{1,2,M});rng.shuffle(mid)
        word=[M]+mid+[min(E),2,1]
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
        actual.append(dict(d=d,N=N,source=F,inversions=I,word=word,moves=W,comparisons=C))
    audit=dict(scope='Exact bounded joint source optimization; independent exhaustive '
                     'and median/set-distance comparisons, not all-input algorithm cost bounds.',
               leanVerified=False,exhaustedConnectedCones=len(configs),
               feasibleCommonSources=feasible_count,medianApproximationChecks=median_checks,
               directedSetDistanceSources=subsets,longArrayFiniteBounds=finitebounds,
               directFiniteInventoryCounts=literalcounts,disconnectedFiniteCases=disc_cases,
               disconnectedExactOptimum=bestDisc,binaryFamilyWitnessCases=binary_cases,
               exactSolverReports=exact_reports,independentlyOptimalReports=independent_reports,
               excludedUnknownSolverReports=unknown_reports,
               actualWholeHistories=len(actual),actualPasses=passes,
               inertLargePasses=inert,heldLargeOrderChecks=held,
               actualMoves=moves,actualComparisons=comparisons,
               coneRows=rows,actualRows=actual)
    Path('scratch-root-joint-cone-optimizer-set-distance-approximation-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k not in ['coneRows','actualRows']},ensure_ascii=False))


if __name__=='__main__':main()
