"""Independent retained-fiber enumeration, weighted repair, and sharpness."""
from collections import defaultdict
from itertools import permutations
from pathlib import Path
from random import Random
import json
from scratch_root_retained_fiber_excess_transport import retained_fiber
from scratch_root_chain_fiber_grammar_envelope import canonical_lift


def literal(x,g):
    x=list(x);W=C=B=0
    for i in range(g,len(x)):
        a=x[i];j=i;B+=1
        while j>=g:
            C+=1
            if x[j-g]<a:break
            x[j]=x[j-g];j-=g;W+=1
        x[j]=a
    return tuple(x),W,C,B


def run(x,P):
    W=C=B=0
    for g in P:
        x,w,c,b=literal(x,g);W+=w;C+=c;B+=b
    return tuple(x),W,C,B


def held(x,S):return all(x[i]<x[i+s] for s in S for i in range(len(x)-s))


def d(x,y):
    return sum((x[i]-x[j])*(y[i]-y[j])<0 for i in range(len(x)) for j in range(i+1,len(x)))


def excess(x,g):
    return sum(x[i]-x[j]-1 for i in range(len(x)) for j in range(i+g,len(x),g) if x[i]>x[j])


def main():
    rng=Random(51020261016)
    count=dict(fullFeasibleFiberMinima=0,weightedComparisonMinima=0,
               literalReferenceReplays=0,positiveCorrections=0,
               zeroExcessMoveExactness=0,idealStateBounds=0,
               emptyConstraintExactness=0,divisibleConstraintExactness=0,
               fixedQPolynomialCases=0,actualOldPrefixEntries=0,
               positiveRecordOnlyCorrections=0,unknownBoundaries=0,
               targetConstraintRejections=0,canonicalFeasibilityFailures=0,
               jointTargetPriceMinima=0,actualHistoryCorrectionLedgers=0)
    # Independent incoming poset AND target fiber filtering by all permutations.
    for n in range(2,8):
        P=tuple(permutations(range(n)))
        sets=[(),(1,),(2,),(n-1,),tuple(sorted({2,n-1})),tuple(sorted({3,n-2}))]
        sets=[tuple(s for s in S if 1<=s<n) for S in sets]
        for S in dict.fromkeys(sets):
            inputs=[x for x in P if held(x,S)]
            for g in range(1,n+2):
                group=defaultdict(list)
                for y in inputs:
                    z,w,c,b=literal(y,g);assert held(z,S)
                    group[z].append((y,w,c))
                sources=inputs if n<=4 else rng.sample(inputs,min(7,len(inputs)))
                targets=list(group)
                if n>=5:targets=rng.sample(targets,min(9,len(targets)))
                for x in sources:
                    u,w,c,B=literal(x,g);H=excess(x,g);R=w+B-c
                    assert d(x,u)<=w+2*H
                    for z in targets:
                        candidates=[(y,wy,cy,d(x,y)) for y,wy,cy in group[z]]
                        for a,beta,lam in ((1,0,1),(0,1,1),(1,1,2),(2,3,7)):
                            exact=min(a*wy+beta*cy+lam*dd for y,wy,cy,dd in candidates)
                            dp=retained_fiber(x,z,g,S,a,beta,lam)
                            assert dp['status']=='EXACT_RETAINED_FIBER_OPTIMUM'
                            assert dp['value']==exact
                            assert held(dp['reference'],S)
                            zz,wy,cy,bb=literal(dp['reference'],g)
                            assert zz==z and exact==a*wy+beta*cy+lam*d(x,dp['reference'])
                            baseline=a*w+beta*c+lam*d(u,z)
                            gap=exact-baseline
                            assert 0<=gap<=2*lam*H+(lam-a-beta)*w+beta*R
                            assert dp['source_rank_excess']==H and dp['source_nonroot_records']==R
                            assert dp['states']<=dp['ideal_state_bound']
                            count['fullFeasibleFiberMinima']+=1
                            count['weightedComparisonMinima']+=beta>0
                            count['literalReferenceReplays']+=1
                            count['positiveCorrections']+=gap>0
                            count['idealStateBounds']+=1
                            if a==1 and beta==0 and H==0:
                                assert gap==0;count['zeroExcessMoveExactness']+=1
                            if not S:
                                assert gap==0;count['emptyConstraintExactness']+=1
                            if all(s%g==0 for s in S):
                                assert gap==0;count['divisibleConstraintExactness']+=1
                            if H==0 and gap>0 and beta:
                                count['positiveRecordOnlyCorrections']+=1
    # Fixed-q old images, larger actual arrays. All source/target entries
    # are produced by literal held prefixes whose W/C/scans are recorded.
    for n in (17,28,41,64,80):
        for S,g in (((2,),3),((3,7),5),((2,5),7)):
            x0=tuple(rng.sample(range(n),n));z0=tuple(rng.sample(range(n),n))
            x,wp,cp,bp=run(x0,S);v,wq,cq,bq=run(z0,S)
            z,_,_,_=literal(v,g)
            assert held(x,S) and held(z,S+(g,))
            dp=retained_fiber(x,z,g,S)
            assert dp['status']=='EXACT_RETAINED_FIBER_OPTIMUM'
            assert literal(dp['reference'],g)[0]==z and held(dp['reference'],S)
            assert dp['value']<=d(x,z)
            assert dp['q']==min(S) and dp['ideal_state_bound']<=(n//min(S)+2)**min(S)
            assert wp<=cp<=wp+bp and wq<=cq<=wq+bq
            count['fixedQPolynomialCases']+=1;count['actualOldPrefixEntries']+=2
    # All subsets of a legal multi-target output family, including signed
    # finite target prices; do NOT add independently attained target minima.
    x=(0,3,2,1);S=(3,);g=2;u,w,c,B=literal(x,g)
    candidates=[y for y in permutations(range(4)) if held(y,S)]
    targets=sorted({literal(y,g)[0] for y in candidates})
    prices={z:(sum((i+1)*a for i,a in enumerate(z))%7)-3 for z in targets}
    for a,beta in ((1,0),(0,1),(1,1)):
        lam=a+beta
        cache={z:retained_fiber(x,z,g,S,a,beta)['value'] for z in targets}
        for mask in range(1,1<<len(targets)):
            A={z for j,z in enumerate(targets) if mask>>j&1}
            exact=min(a*literal(y,g)[1]+beta*literal(y,g)[2]+lam*d(x,y)+prices[literal(y,g)[0]]
                      for y in candidates if literal(y,g)[0] in A)
            result=min(cache[z]+prices[z] for z in A)
            baseline=a*w+beta*c+min(prices[z]+lam*d(u,z) for z in A)
            assert result==exact and 0<=result-baseline<=2*lam*excess(x,g)+beta*(w+B-c)
            count['jointTargetPriceMinima']+=1
    # Actual incoming retained set grows in ONE chronological input history.
    # The sum is charged to actual activated excess, not per-old-order maxima.
    for n in range(4,14):
        for _ in range(4):
            x=tuple(rng.sample(range(n),n));entry_orders=()
            Q=tuple(rng.randrange(1,n) for _ in range(5))+(1,)
            total_gap=total_excess=0
            for g in Q:
                # An actual independently constructed held target; all of the
                # incoming constraints are paid before its final g-pass.
                target0=tuple(rng.sample(range(n),n))
                target=run(target0,entry_orders+(g,))[0]
                out=retained_fiber(x,target,g,entry_orders)
                assert out['source_holds'] and out['status']=='EXACT_RETAINED_FIBER_OPTIMUM'
                total_gap+=out['correction'];total_excess+=excess(x,g)
                x=literal(x,g)[0];entry_orders=tuple(dict.fromkeys(entry_orders+(g,)))
                assert held(x,entry_orders)
            assert total_gap<=2*total_excess
            count['actualHistoryCorrectionLedgers']+=1
    # Sharp constant and record term: q independent four-slot actual components,
    # rank intervals disjoint, physical residues interlaced, all holds 3q.
    fixtures=[]
    for q in (1,2,3,5,10,20,32):
        x=[0]*(4*q);z=[0]*(4*q)
        for r in range(q):
            for k in range(4):
                x[k*q+r]=4*r+(0,3,2,1)[k]
                z[k*q+r]=4*r+(1,0,2,3)[k]
        assert held(x,(3*q,)) and held(z,(2*q,3*q))
        for a,beta in ((1,0),(0,1),(1,1),(2,3)):
            dp=retained_fiber(x,z,2*q,(3*q,),a,beta)
            assert dp['correction']==dp['correction_upper']==q*(2*a+3*beta)
            assert dp['states']==5*q+1
        moves=retained_fiber(x,z,2*q,(3*q,))
        comparison=retained_fiber(x,z,2*q,(3*q,),0,1)
        fixtures.append(dict(n=4*q,oldGap=3*q,g=2*q,sourceExcess=q,
                             moveBaseline=moves['baseline'],moveExact=moves['value'],
                             moveCorrection=moves['correction'],comparisonCorrection=comparison['correction'],
                             states=moves['states']))
        canonical=canonical_lift(x,z,2*q)
        assert not held(canonical,(3*q,));count['canonicalFeasibilityFailures']+=1
    # Hg1=0 makes the MOVE correction vanish; actual comparisons still may
    # need the nonroot-record term. This exercises both sides of the boundary.
    x=(0,2,3,1);z=(1,0,2,3)
    wm=retained_fiber(x,z,2,(3,));wc=retained_fiber(x,z,2,(3,),0,1)
    assert wm['source_rank_excess']==0 and wm['correction']==0
    assert wc['correction']==wc['correction_upper']==wc['source_nonroot_records']==1
    count['positiveRecordOnlyCorrections']+=1
    unknown=retained_fiber((0,3,2,1),(1,0,2,3),2,(3,),state_limit=1)
    assert unknown['status']=='UNKNOWN' and unknown['value'] is None and unknown['reference'] is None
    count['unknownBoundaries']+=1
    try:retained_fiber((0,3,2,1),(3,0,2,1),2,(3,))
    except ValueError:count['targetConstraintRejections']+=1
    assert count['targetConstraintRejections']==1 and count['positiveCorrections']
    data=dict(status='passed',**count,sharpInterlacedFamily=fixtures,
              scope='positive exact retained-fiber repair with sharp actual excess/record payment; goal open')
    Path('scratch-root-retained-fiber-excess-transport-audit.json').write_text(
        json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(data,ensure_ascii=False))


if __name__=='__main__':main()
