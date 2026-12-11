"""Independent full-subset literal checks of new distance-ball selector.

Imports ONLY the new algorithm under test; all reference expectations use
direct full-set enumeration and literal arrays, not its tail expression.
"""
from pathlib import Path
from fractions import Fraction
import random
import json
from scratch_root_distance_ball_source_selection import (
    expected_inventory,expected_gini,select_source)


def distances(d,edges):
    D=[[0 if r==s else 100000 for s in range(d)] for r in range(d)]
    for s,c in edges:
        for r in range(d):D[r][(r+s)%d]=min(D[r][(r+s)%d],c)
    for k in range(d):
        for r in range(d):
            for s in range(d):D[r][s]=min(D[r][s],D[r][k]+D[k][s])
    return [[None if v==100000 else v for v in row] for row in D]


def source(D,A,q,reverse):
    d=len(D);F=[]
    for r in range(d):
        values=[D[v][r] if reverse else D[r][v] for v in A]
        minimum=min([q]+[x for x in values if x is not None])
        F.append(-minimum if reverse else minimum)
    return F


def raw(F,N):
    d=len(F);S=sum(F)
    return [i+d*F[i%d]-S for i in range(N)]


def literal_inv(x):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))


def subset_reference(D,N,p,reverse,I=frozenset(),Z=frozenset()):
    d=len(D);undecided=[v for v in range(d) if v not in I|Z]
    total=Fraction(0);gini=Fraction(0);best=0
    for mask in range(1<<len(undecided)):
        A=I|{v for r,v in enumerate(undecided) if mask>>r&1}
        k=mask.bit_count();weight=p**k*(1-p)**(len(undecided)-k)
        F=source(D,A,N//d,reverse);value=literal_inv(raw(F,N))
        total+=weight*value;best=max(best,value)
        gini+=weight*sum(abs(F[r]-F[s]) for r in range(d) for s in range(r+1,d))
    return total,gini,best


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
    rng=random.Random(383061);unconditional=conditional=selectors=orders=0
    cases=[(3,[]),(3,[(1,1)]),(4,[(2,0)]),(4,[(2,1)]),
           (5,[(1,1),(2,1)]),(6,[(1,1),(5,1)]),(6,[(s,1) for s in range(1,6)])]
    diagnostic=[]
    for d,edges in cases:
        D=distances(d,edges)
        for N in [2*d,2*d+1,4*d-1]:
            for p in [Fraction(1,4),Fraction(1,2),Fraction(3,4)]:
                for reverse in [False,True]:
                    mean,ginimean,best=subset_reference(D,N,p,reverse)
                    assert expected_inventory(D,N,p,reverse=reverse)==mean
                    assert expected_gini(D,N//d,p,reverse=reverse)==ginimean
                    unconditional+=1
                    I=frozenset({rng.randrange(d)});Z=frozenset({(next(iter(I))+1)%d})
                    ref,_,_=subset_reference(D,N,p,reverse,I,Z)
                    assert expected_inventory(D,N,p,I,Z,reverse)==ref;conditional+=1
                    report=select_source(D,N,p,reverse)
                    F=report['source'];literal=literal_inv(raw(F,N))
                    assert literal==report['inventory'] and mean<=literal<=best
                    assert all(F[r]-F[(r+s)%d]<=c for s,c in edges for r in range(d))
                    orders+=d*len(edges);selectors+=1
                    diagnostic.append(dict(d=d,edges=edges,N=N,p=str(p),reverse=reverse,
                                           ensembleMean=str(mean),completeSubsetBest=best,
                                           selectedInventory=literal,
                                           scope='Exact selected ensemble, no general optimum ratio guarantee'))

    # Verify every finite conditioning pattern on a small directed graph.
    d=3;D=distances(d,[(1,1)]);N=7;p=Fraction(1,3)
    ternary=0
    for code in range(3**d):
        state=[];v=code
        for r in range(d):state.append(v%3);v//=3
        I=frozenset(r for r,s in enumerate(state) if s==1)
        Z=frozenset(r for r,s in enumerate(state) if s==2)
        for reverse in [False,True]:
            mean,_,_=subset_reference(D,N,p,reverse,I,Z)
            assert expected_inventory(D,N,p,I,Z,reverse)==mean;ternary+=1

    dense=0;huge=[]
    for d in [3,5,8]:
        D=distances(d,[(s,1) for s in range(1,d)])
        for q in [2,4,10**12]:
            N=q*d
            for p in [Fraction(1,4),Fraction(1,2)]:
                target=(2*q-1)*(d*(d-1)//2)*p*(1-p)
                assert expected_inventory(D,N,p)==target
                result=select_source(D,N,p)
                F=result['source'];a=sum(F)
                backward=sum(F[r]==0 and F[s]==1 for r in range(d) for s in range(r+1,d))
                exact=q*a*(d-a)-backward
                assert result['inventory']==exact>=target
                dense+=1
                if q==10**12:huge.append(dict(d=d,N=N,p=str(p),mean=str(target),selection=result))

    fixed_density_failures=scale_repairs=0
    for k in range(2,9):
        d=2*k;N=2*d;q=2
        D=distances(d,[(2,0)])
        even=[q if r%2==0 else 0 for r in range(d)]
        odd=[q if r%2 else 0 for r in range(d)]
        Iplus=literal_inv(raw(even,N));Iminus=literal_inv(raw(odd,N))
        best=max(Iplus,Iminus)
        for p in [Fraction(1,2),Fraction(1,k)]:
            b=(1-p)**k
            mean=b*(1-b)*(Iplus+Iminus)
            assert expected_inventory(D,N,p)==mean
            if p==Fraction(1,2):
                assert mean<=Fraction(2,2**k)*best;fixed_density_failures+=1
            if p==Fraction(1,k):
                assert Fraction(1,4)<=b<Fraction(1,2)
                assert mean>=Fraction(3,16)*best;scale_repairs+=1

    actual=[];moves=comparisons=passes=inert=held=0
    for d,steps in [(8,[1,3]),(12,[2,4]),(16,list(range(1,16)))]:
        N=4*d+1;E={d+s for s in steps};M=d-1
        D=distances(d,[(g%d,(g-1)//d) for g in E])
        report=select_source(D,N,Fraction(1,2));F=report['source']
        xraw=raw(F,N);I=literal_inv(xraw)
        ranks={v:i for i,v in enumerate(sorted(xraw))};x=[ranks[v] for v in xraw]
        assert I==report['inventory'] and I>0
        mid=list(E|{1,2,M});rng.shuffle(mid)
        word=[M]+mid+[min(E),2,1];cur=x;W=C=0
        for g in word:
            cur,w,c=insertion(cur,g)
            if g in E:assert w==0;inert+=1
            for z in E:
                assert all(cur[i]<cur[i+z] for i in range(N-z));held+=1
            W+=w;C+=c;passes+=1
        assert cur==list(range(N)) and (2*M-1)*W>=I
        assert C>=W and C>=sum(N-g for g in word)
        moves+=W;comparisons+=C
        actual.append(dict(N=N,d=d,word=word,inversions=I,moves=W,comparisons=C,selection=report))

    audit=dict(scope='Exact Bernoulli source expectations and deterministic attained '
                     'inventory. No approximation of best subset/full cone or average-input theorem.',
               leanVerified=False,fullSubsetUnconditionalExpectations=unconditional,
               fullSubsetConditionalExpectations=conditional,
               allSmallTernaryConditioningChecks=ternary,
               deterministicSelectionsChecked=selectors,selectedSourceConstraintChecks=orders,
               denseConeAllParameterCalibrations=dense,
               fixedDensityDegenerationChecks=fixed_density_failures,
               componentScaleSamplingRepairChecks=scale_repairs,
               actualWholeHistories=len(actual),actualPasses=passes,inertLargePasses=inert,
               heldLargeOrderChecks=held,actualMoves=moves,actualComparisons=comparisons,
               diagnosticRows=diagnostic,hugeArrayRows=huge,actualRows=actual)
    Path('scratch-root-distance-ball-expectation-deterministic-source-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k not in ['diagnosticRows','hugeArrayRows','actualRows']},ensure_ascii=False))


if __name__=='__main__':main()
