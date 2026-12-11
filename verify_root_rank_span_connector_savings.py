"""Independent finite whole-input rank-Lipschitz and paid-prefix audits.

No optimization, search, or old kernel imported. General theorem is analytic.
Audit overwrites JSON until registration; registered bytes then freeze.
"""
from itertools import permutations
from math import gcd
from fractions import Fraction as F
from pathlib import Path
import json


def execute(x,word):
    a=list(x)
    moves=cost=span=0
    all_adjacent=True
    for q in word:
        for i in range(q,len(a)):
            j=i
            while j>=q:
                cost+=1
                if a[j-q]<a[j]:
                    break
                gap=a[j-q]-a[j]
                assert gap>=1
                span+=gap
                all_adjacent &= gap==1
                a[j-q],a[j]=a[j],a[j-q]
                j-=q
                moves+=1
    return tuple(a),moves,cost,span,all_adjacent


def swap_labels(x,a,b):
    return tuple(b if z==a else a if z==b else z for z in x)


def words(n):
    return sorted(set([(),(1,),(2,1),(3,2,1),(2,3,1),(1,2,1),
                       (2,2,1),(3,1,2),(n-1,2,1),(n-1,n-1,1),
                       tuple(range(n-1,0,-1)),(n+1,2,1)]))


def direct_step(v,q):
    d=len(v)
    if all(q+v[(a+q) % d]-v[a]>0 for a in range(d)):
        return v[:],0
    g=gcd(q,d)
    length=d//g
    period=q*length
    output=[None]*d
    count=0
    for root in range(g):
        phases=[(root+j*q) % d for j in range(length)]
        y=[v[a]+q*j for j,a in enumerate(phases)]
        count+=sum(abs((y[j]-y[i])//period) for i in range(length)
                   for j in range(i+1,length))
        residues=sorted(z % period for z in y)
        assert len(set(residues))==length
        total=sum(y)-sum(residues)
        assert total % period==0
        offset,rotation=divmod(total//period,length)
        z=residues[rotation:]+[r+period for r in residues[:rotation]]
        for j,a in enumerate(phases):
            output[a]=z[j]+offset*period-q*j
    assert sum(output)==sum(v)==0
    assert all(q+output[(a+q) % d]-output[a]>0 for a in range(d))
    return output,count


def main():
    root=Path(__file__).resolve().parent
    adjacent_checks=transposition_checks=prefix_checks=adjacent_prefix_cases=0
    decomposition_checks=0
    for n in range(2,7):
        identity=tuple(range(n))
        for low in range(n):
            for high in range(low+1,n):
                x=identity
                generators=list(range(low,high))+list(range(high-2,low-1,-1))
                assert len(generators)==2*(high-low)-1
                for r in generators:
                    x=swap_labels(x,r,r+1)
                assert x==swap_labels(identity,low,high)
                decomposition_checks+=1
        qs=words(n)
        table={(x,q):execute(x,q) for x in permutations(range(n)) for q in qs}
        for original in permutations(range(n)):
            for q in qs:
                _,w,c,_,_=table[original,q]
                for rank in range(n-1):
                    y=swap_labels(original,rank,rank+1)
                    _,wy,cy,_,_=table[y,q]
                    assert abs(w-wy)<=1 and abs(c-cy)<=1
                    adjacent_checks+=1
                for low in range(n):
                    for high in range(low+1,n):
                        y=swap_labels(original,low,high)
                        _,wy,cy,_,_=table[y,q]
                        assert abs(w-wy)<=2*(high-low)-1
                        assert abs(c-cy)<=2*(high-low)-1
                        transposition_checks+=1
            for p in qs:
                y,wp,cp,ap,adjacent=table[original,p]
                assert ap>=wp and cp>=wp
                for q in qs:
                    _,oldw,oldc,_,_=table[original,q]
                    _,neww,newc,_,_=table[y,q]
                    assert oldw-2*(ap-wp)<=wp+neww<=oldw+2*ap
                    assert oldc-(2*ap-wp-cp)<=cp+newc
                    if adjacent:
                        assert wp+neww>=oldw
                        assert cp+newc>=oldc+cp-wp>=oldc
                        adjacent_prefix_cases+=1
                    prefix_checks+=1
    sharp=[]
    for n in [3,4,5,8,16,32,64,127,256]:
        x=tuple(range(n-1,-1,-1))
        q=n-1
        y,wp,cp,ap,adjacent=execute(x,(q,))
        _,before,_,_,_=execute(x,(1,))
        _,after,_,_,_=execute(y,(1,))
        assert (wp,ap)==(1,q)
        assert before-(wp+after)==2*(ap-wp)==2*(n-2)
        sharp.append(dict(n=n,prefix=(q,),oldSuffixMoves=before,
                          wholePaidMoves=wp+after,exactSaving=2*(n-2)))
    prior=json.loads((root/'scratch-root-arity256-cycle-witness.json').read_text())
    k=prior['k']
    counts=prior['originalRankState']
    v=prior['initialAffineWindow']
    height=max(counts[(r-1) % k]-counts[r] for r in range(k))
    q=height*k-1
    assert (height,q)==(7,1791)
    hits=[r for r in range(k) if counts[(r-1) % k]-counts[r]==height]
    assert hits==[59]
    differences=[q+v[(r+q) % k]-v[r] for r in range(k)]
    assert differences[59]==-1 and min(z for r,z in enumerate(differences) if r!=59)>=k-1
    after,connector=direct_step(v,q)
    assert connector==1
    old=v[:]
    baseline=0
    suffix_moves=[]
    for g in prior['word']:
        old,w=direct_step(old,g)
        baseline+=w
        after,neww=direct_step(after,g)
        suffix_moves.append(neww)
    assert old==after==[0]*k
    assert baseline==74576 and sum(suffix_moves)==74577
    sigma=[1+int(r==k-1)+counts[r]-counts[(r+1) % k] for r in range(k)]
    prefix=[0]
    for z in sigma+sigma:
        prefix.append(prefix[-1]+z)
    quotient,length=divmod(q,k)
    weak=[r for r in range(k) if prefix[r+length]-prefix[r]<length-quotient]
    tight=[r for r in range(k) if prefix[r+length]-prefix[r]<length+(r+length)//k-quotient]
    assert weak==[] and tight==[59]
    finite=[]
    for n in [2048,4096,8192,16384]:
        raw=[i+v[i % k] for i in range(n)]
        order={z:r for r,z in enumerate(sorted(raw))}
        assert len(order)==n
        x=tuple(order[z] for z in raw)
        assert all(x[i]<x[i+g] for g in [k,k+1] for i in range(n-g))
        y,wp,cp,ap,all_adjacent=execute(x,(q,))
        predicted=sum(i % k==59 for i in range(n-q))
        assert wp==ap==predicted and all_adjacent
        oldout,oldw,oldc,_,_=execute(x,prior['word'])
        newout,neww,newc,_,_=execute(y,prior['word'])
        assert oldout==newout==tuple(range(n))
        assert wp+neww>=oldw and cp+newc>=oldc+cp-wp
        finite.append(dict(n=n,connectorMoves=wp,connectorRankSpan=ap,
                           oldSuffixMoves=oldw,newSuffixMoves=neww,
                           wholePaidMoves=wp+neww,extraMoves=wp+neww-oldw,
                           oldSuffixComparisons=oldc,wholePaidComparisons=cp+newc))
    witness=dict(k=k,connectorGap=q,word=prior['word'],initialAffineWindow=v,
                 singleBadResidue=59,initialWeakGuardViolations=weak,
                 completeRankCycleGuardViolations=tight,connectorPeriodMoves=1,
                 connectorPeriodRankSpan=1,oldSuffixPeriodMoves=baseline,
                 newSuffixPeriodMoves=sum(suffix_moves),wholePaidPeriodMoves=1+sum(suffix_moves),
                 newSuffixPassPeriodMoves=suffix_moves,
                 scope='One coherent source; rejecting its old cycle does not reduce its paid whole-word moves.')
    (root/'scratch-root-rank-span-connector-witness.json').write_text(
        json.dumps(witness,indent=2),encoding='utf-8')
    audit=dict(scope='Universal paid-prefix sensitivity plus one honest circuit-admission counterexample; not final complexity.',
               adjacentLabelCostChecks=adjacent_checks,transpositionCostChecks=transposition_checks,
               rankTranspositionDecompositions=decomposition_checks,paidPrefixChecks=prefix_checks,
               allAdjacentPrefixCases=adjacent_prefix_cases,sharpSavingFamilies=sharp,
               directPeriodicPassChecks=2*len(prior['word'])+1,
               coherentCyclePeriodMovesBefore=baseline,coherentCyclePeriodMovesAfter=1+sum(suffix_moves),
               finiteConnectorFamilies=finite)
    (root/'scratch-root-rank-span-connector-savings-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit))


if __name__=='__main__':main()
