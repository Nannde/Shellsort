"""Independent exhaustive capacities/seed probabilities for384 selector.

Imports the NEW wrapper under test, with its documented383 dependency.
References exhaust finite heights and all seed sets using literal arrays.
"""
from pathlib import Path
from fractions import Fraction
import random
import json
from scratch_root_cayley_density_grid_source_selector import select_density_grid


def matrix(d,edges):
    inf=10**9
    D=[[0 if r==s else inf for s in range(d)] for r in range(d)]
    for s,c in edges:
        for r in range(d):D[r][(r+s)%d]=min(D[r][(r+s)%d],c)
    for k in range(d):
        for r in range(d):
            for s in range(d):D[r][s]=min(D[r][s],D[r][k]+D[k][s])
    return [[None if v==inf else v for v in row] for row in D]


def feasible_vectors(d,edges,cap):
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


def source(D,A,q):
    return [min([q]+[D[r][v] for v in A if D[r][v] is not None]) for r in range(len(D))]


def raw(F,N):
    d=len(F);S=sum(F)
    return [i+d*F[i%d]-S for i in range(N)]


def inverse_count(x):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))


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
           (4,[(1,1),(3,1)]),(5,[(1,1),(2,1)]),(6,[(1,1),(5,1)]),
           (4,[(1,0)])]
    rows=[];vectors=probabilities=ballpairs=densitylevels=diameters=collapsed=0
    for d,edges in cases:
        D=matrix(d,edges);finiteD=[v for row in D for v in row if v is not None]
        connected=len(finiteD)==d*d;diam=max(finiteD)
        for q in [2,3,4]:
            for b in sorted({0,1,d-1}):
                N=q*d+b;m=(N+d-1)//d;t=1+(d-1).bit_length()
                cap=min((d-1)*m,diam) if connected else (d-1)*m
                best=0
                for F in feasible_vectors(d,edges,cap):
                    best=max(best,inverse_count(raw(F,N)));vectors+=1
                balls={h:[{v for v in range(d) if D[r][v] is not None and D[r][v]<h}
                           for r in range(d)] for h in range(1,q+1)}
                sizes=[len(balls[h][0]) for h in range(1,q+1)]
                L=sum(2*s<=d for s in sizes)
                for h,Balls in balls.items():
                    size=len(Balls[0]);assert all(len(B)==size for B in Balls)
                    total=sum(len(Balls[s]-Balls[r]) for r in range(d) for s in range(r+1,d))
                    assert 2*total==d*size*(d-size);ballpairs+=d*(d-1)//2
                    if size<=d//2:
                        power=1
                        while power<size:power*=2
                        p=Fraction(1,2*power);a=1-p
                        level=sum(2*a**size*(1-a**len(Balls[s]-Balls[r]))
                                  for r in range(d) for s in range(r+1,d))
                        assert level>=Fraction(d*d,32);densitylevels+=1
                if L==0:
                    assert connected and diam==0 and best==0;collapsed+=1
                elif L<q:
                    assert connected and diam<=2*L
                    assert best<=m*d*d*L;diameters+=1
                mean_reports=[]
                for j in range(t):
                    p=Fraction(1,2*(1<<j));mean=Fraction(0)
                    for mask in range(1<<d):
                        A={r for r in range(d) if mask>>r&1};k=len(A)
                        F=source(D,A,q)
                        mean+=p**k*(1-p)**(d-k)*inverse_count(raw(F,N));probabilities+=1
                    mean_reports.append(mean)
                selected=select_density_grid(D,N);F=selected['selection']['source']
                value=inverse_count(raw(F,N))
                assert value==selected['selection']['inventory']
                assert selected['halfCoverCappedRadius']==L
                assert max(mean_reports)==max(Fraction(r['mean']) for r in selected['densityExpectations'])
                assert max(mean_reports)>=Fraction(q*d*d*L,128*t)
                assert best<=192*t*value and value<=best
                if b==0:assert best<=128*t*value
                assert all(F[r]-F[(r+s)%d]<=c for s,c in edges for r in range(d))
                rows.append(dict(d=d,N=N,edges=edges,halfCoverRadius=L,densityCount=t,
                                 exactConeFiniteOptimum=best,selectedInventory=value,
                                 bestEnsembleMean=str(max(mean_reports)),selection=selected))

    # Physical huge-N calibration uses all binary inputs at the small period,
    # exact closed pair identity, no materialized N-element array.
    huge=[]
    for d in [4,8]:
        N=10**12*d;D=matrix(d,[(s,1) for s in range(1,d)])
        report=select_density_grid(D,N);F=report['selection']['source']
        a=sum(F);backward=sum(F[r]==0 and F[s]==1 for r in range(d) for s in range(r+1,d))
        value=(N//d)*a*(d-a)-backward
        optimum=(N//d)*(d*d//4)
        assert value==report['selection']['inventory'] and 192*report['densityCount']*value>=optimum
        huge.append(dict(N=N,d=d,exactBinaryOptimum=optimum,selection=report))

    rng=random.Random(384061);histories=[];moves=comparisons=passes=inert=held=0
    for d,steps in [(8,[1,3]),(12,[2,4]),(16,list(range(1,16)))]:
        N=4*d+1;M=d-1;E={d+s for s in steps}
        D=matrix(d,[(g%d,(g-1)//d) for g in E]);report=select_density_grid(D,N)
        F=report['selection']['source'];xraw=raw(F,N);I=inverse_count(xraw)
        lookup={v:i for i,v in enumerate(sorted(xraw))};x=[lookup[v] for v in xraw]
        mid=list(E|{1,2,M});rng.shuffle(mid);word=[M]+mid+[min(E),2,1]
        cur=x;W=C=0
        for g in word:
            cur,w,c=insertion(cur,g)
            if g in E:assert w==0;inert+=1
            for z in E:
                assert all(cur[i]<cur[i+z] for i in range(N-z));held+=1
            W+=w;C+=c;passes+=1
        assert cur==list(range(N)) and (2*M-1)*W>=I
        assert C>=W and C>=sum(N-g for g in word)
        moves+=W;comparisons+=C
        histories.append(dict(N=N,d=d,word=word,inversions=I,moves=W,comparisons=C,selection=report))
    audit=dict(scope='Polynomial density-grid selection logarithmically approximates COMPLETE '
                     'finite common Cayley-cone inventory. Not an actual algorithm cost upper.',
               leanVerified=False,completeFiniteConeCases=len(rows),
               independentlyEnumeratedFeasibleSources=vectors,
               fullSeedSetProbabilityChecks=probabilities,translatedBallPairCounts=ballpairs,
               dyadicLevelExpectationBounds=densitylevels,halfCoverDiameterChecks=diameters,
               zeroCostCollapseChecks=collapsed,hugeNExactBinaryCases=len(huge),
               actualWholeHistories=len(histories),actualPasses=passes,
               inertLargePasses=inert,heldLargeOrderChecks=held,
               actualMoves=moves,actualComparisons=comparisons,
               coneRows=rows,hugeRows=huge,actualRows=histories)
    Path('scratch-root-cayley-density-grid-finite-source-approximation-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k not in ['coneRows','hugeRows','actualRows']},ensure_ascii=False))


if __name__=='__main__':main()
