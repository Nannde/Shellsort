"""Independent suffix-orthant feasibility, frontier, and doubled-event cuts."""
from itertools import permutations,product
from math import prod
from pathlib import Path
from random import Random
import json
from scratch_root_multilevel_chain_fiber_repair import build,evaluate,feasible_levels,exact
from scratch_root_stable_progress_event_cut import (
    compile_stable,stable_levels,mask_to_levels,exact_stable,cut_stable,isolated_guard_family)
from scratch_root_retained_fiber_excess_transport import retained_fiber


def literal(x,g):
    a=list(x);W=C=B=0
    for i in range(g,len(a)):
        v=a[i];j=i;B+=1
        while j>=g:
            C+=1
            if a[j-g]<v:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=v
    return tuple(a),W,C,B


def held(x,S):return all(x[i]<x[i+s] for s in S for i in range(len(x)-s))


def independent_y(p,levels):
    a=list(p['canonical'])
    for r,k in enumerate(levels):a[r::p['g']]=p['chains'][r][k]['reference']
    return tuple(a)


def weight(p,levels):return sum(p['chains'][r][k]['cost'] for r,k in enumerate(levels))


def brute_double(p):
    N=len(p['events']);best=None
    for L in range(1<<N):
        for R in range(1<<N):
            if any(not(L>>i&1) or not(R>>i&1) for i in p['forced']):continue
            if any(not((L>>i&1) or (R>>j&1)) or not((L>>j&1) or (R>>i&1)) for i,j in p['covers']):continue
            if any(((L>>i&1) and not(L>>j&1)) or ((R>>i&1) and not(R>>j&1)) for i,j in p['implications']):continue
            cost=sum(w*((L>>i&1)+(R>>i&1)) for i,w in enumerate(p['weights']))
            best=cost if best is None else min(best,cost)
    assert best is not None
    return best


def main():
    rng=Random(51420261016)
    count=dict(allFutureOrthantEquivalences=0,exactStableOptima=0,eventMaskBijections=0,
               independentCopyMinima=0,twoApproxCertificates=0,copyAgreementExactness=0,
               ordinaryFeasibleReplays=0,exactFiberUpperIntervals=0,
               arbitraryMultiOldGraphCases=0,strictStableVersusOrdinaryGaps=0,
               positiveBoundaryCoverClauses=0,positiveForcedThresholds=0,
               eventPrefixImplications=0,actualPaidHistories=0,
               continuedReferenceOrderChecks=0,unknownCompileBudgets=0,
               unknownExactBudgets=0,guardFamilyCertificates=0)
    for n in range(2,9):
        P=tuple(permutations(range(n)))
        sets=[(),(2,),(n-1,),tuple(sorted({2,n-1})),tuple(sorted({3,n-2}))]
        sets=[tuple(s for s in S if 1<=s<n) for S in sets]
        for S in dict.fromkeys(sets):
            valid=[x for x in P if held(x,S)]
            for g in range(1,n+2):
                for _ in range(3):
                    x=rng.choice(valid);z=literal(rng.choice(valid),g)[0]
                    for a,b,lam in ((1,0,1),(0,1,1),(1,1,2),(2,3,7)):
                        p=build(x,z,g,S,a,b,lam);s=compile_stable(p)
                        assert s['status']=='STABLE_EVENT_CUT_INSTANCE'
                        count['positiveBoundaryCoverClauses']+=len(s['covers'])
                        count['positiveForcedThresholds']+=len(s['forced'])
                        count['eventPrefixImplications']+=len(s['implications'])
                        levels=tuple(product(*(range(w+1) for w in s['lengths'])))
                        literal_feas={k:held(independent_y(p,k),S) for k in levels}
                        best=None;ordinary=None
                        for k in levels:
                            direct=all(literal_feas[l] for l in levels if all(i<=j for i,j in zip(k,l)))
                            assert direct==stable_levels(s,k)
                            if direct:
                                val=weight(p,k);best=val if best is None else min(best,val)
                            if literal_feas[k]:ordinary=weight(p,k) if ordinary is None else min(ordinary,weight(p,k))
                            count['allFutureOrthantEquivalences']+=1
                        v=exact_stable(s);cut=cut_stable(s)
                        assert v['value']==best and ordinary<=best<=cut['selected_weight']<=cut['cut_value']<=2*best
                        count['strictStableVersusOrdinaryGaps']+=ordinary<best
                        count['exactStableOptima']+=1;count['twoApproxCertificates']+=1
                        if cut['exact_copy_agreement']:
                            assert cut['selected_weight']==best and cut['cut_value']==2*best
                            count['copyAgreementExactness']+=1
                        if len(s['events'])<=4:
                            assert brute_double(s)==cut['cut_value'];count['independentCopyMinima']+=1
                        if len(s['events'])<=8:
                            for mask in range(1<<len(s['events'])):
                                # Independent truth assignment evaluation.
                                ok=(all(mask>>i&1 for i in s['forced']) and
                                    all((mask>>i&1) or (mask>>j&1) for i,j in s['covers']) and
                                    all(not(mask>>i&1) or (mask>>j&1) for i,j in s['implications']))
                                if ok:
                                    k=mask_to_levels(s,mask)
                                    assert stable_levels(s,k)
                                    assert sum(w for i,w in enumerate(s['weights']) if mask>>i&1)==weight(p,k)
                                count['eventMaskBijections']+=1
                        Y=cut['reference'];out,w,c,_=literal(Y,g)
                        assert out==z and held(Y,S) and w==cut['reference_moves'] and c==cut['reference_comparisons']
                        count['ordinaryFeasibleReplays']+=1
                        opt=retained_fiber(x,z,g,S,a,b,lam)
                        assert opt['baseline']<=opt['value']<=cut['candidate_value']
                        count['exactFiberUpperIntervals']+=1
    # Explicit holes: an ordinary allowed row is not one interval, so the
    # proof must use suffix bad-pair frontiers rather than assume convexity.
    x=(0,5,1,3,6,2,4);z=(0,2,1,3,4,5,6);p=build(x,z,2,(3,6))
    from scratch_root_multilevel_chain_fiber_repair import compatible
    assert [compatible(p,0,0,1,k) for k in range(4)]==[True,False,True,True]
    # Robustness costs more in some real retained-source instances.
    x=(4,0,5,1,6,2,7,3);z=(1,0,2,4,3,5,7,6)
    p=build(x,z,3,(2,4));s=compile_stable(p)
    assert exact(p)['value']==0 and exact_stable(s)['value']==12
    count['strictStableVersusOrdinaryGaps']+=1
    for n in (24,41,65,96,160):
        for _ in range(7):
            S=tuple(sorted(set((rng.randrange(max(2,n//4),max(3,n//2)),
                                rng.randrange(max(2,n//3),n),rng.randrange(2,n)))))
            g=rng.randrange(max(2,n//7),max(3,n//3))
            x=tuple(rng.sample(range(n),n));z=tuple(rng.sample(range(n),n))
            for old in S:x=literal(x,old)[0];z=literal(z,old)[0]
            z=literal(z,g)[0];p=build(x,z,g,S);s=compile_stable(p)
            assert s['status']=='STABLE_EVENT_CUT_INSTANCE'
            cut=cut_stable(s);assert stable_levels(s,cut['levels'])
            assert held(cut['reference'],S) and literal(cut['reference'],g)[0]==z
            # Continue random local progress at arbitrary chain speeds; all
            # old orders must remain true in the SAME reference trajectory.
            k=list(cut['levels'])
            for _ in range(30):
                r=rng.randrange(len(k));k[r]=rng.randrange(k[r],s['lengths'][r]+1)
                assert held(independent_y(p,k),S)
                count['continuedReferenceOrderChecks']+=1
            count['arbitraryMultiOldGraphCases']+=1
    for n in range(8,18):
        for _ in range(3):
            x=tuple(rng.sample(range(n),n));S=();Q=tuple(rng.randrange(1,n) for _ in range(4))+(1,)
            corrections=weights=coarse=0
            for g in Q:
                z=tuple(rng.sample(range(n),n))
                for old in S:z=literal(z,old)[0]
                z=literal(z,g)[0];p=build(x,z,g,S);s=compile_stable(p);v=cut_stable(s)
                corrections+=v['candidate_correction'];weights+=v['selected_weight'];coarse+=v['coarse_weight']
                x=literal(x,g)[0];S=tuple(dict.fromkeys(S+(g,)))
            assert corrections<=weights<=coarse
            count['actualPaidHistories']+=1
    fixtures=[]
    for q in (2,3,4,8,16,32,64,128):
        x,z=isolated_guard_family(q);p=build(x,z,2*q,(3*q,));s=compile_stable(p);cut=cut_stable(s)
        assert cut['cut_value']==4 and cut['selected_weight']==cut['candidate_correction']==2
        assert cut['coarse_weight']==2+4*(q-1)*(q-2)
        assert held(cut['reference'],(3*q,)) and literal(cut['reference'],2*q)[0]==z
        if q<=4:assert exact_stable(s)['value']==2
        count['guardFamilyCertificates']+=1
        fixtures.append(dict(n=4*q,q=q,eventVariables=len(s['events']),cutValue=4,
                             selectedStableWeight=2,coarseWeight=cut['coarse_weight']))
    p=build(*isolated_guard_family(8),16,(24,));unknown=compile_stable(p,compatibility_limit=1)
    assert unknown['status']=='UNKNOWN' and unknown['value'] is None and unknown['reference'] is None
    count['unknownCompileBudgets']+=1
    s=compile_stable(p);unknown=exact_stable(s,combination_limit=1)
    assert unknown['status']=='UNKNOWN' and unknown['value'] is None and unknown['reference'] is None
    count['unknownExactBudgets']+=1
    assert count['positiveBoundaryCoverClauses'] and count['positiveForcedThresholds'] and count['eventPrefixImplications']
    data=dict(status='passed',**count,isolatedGuardFamily=fixtures,
              scope='all-old-order future-stable progress weight two-approx, not unrestricted progress/fiber optimum; goal open')
    Path('scratch-root-stable-progress-event-cut-audit.json').write_text(
        json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(data,ensure_ascii=False))


if __name__=='__main__':main()
