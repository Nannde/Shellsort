"""All masks, independent doubled cuts, retained-fiber intervals, actual histories."""
from itertools import permutations
from pathlib import Path
from random import Random
import json
from scratch_root_chain_choice_fiber_cut import (
    instance,feasible_mask,mask_weight,evaluate,exact_choice,doubled_cut_choice,
    delayed_conflict_family)
from scratch_root_chain_fiber_grammar_envelope import canonical_lift
from scratch_root_retained_fiber_excess_transport import retained_fiber
from scratch_root_stopped_coupled_fiber_repair import repair as prefix_repair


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


def dist(x,y):
    return sum((x[i]-x[j])*(y[i]-y[j])<0 for i in range(len(x)) for j in range(i+1,len(x)))


def independent_hybrid(p,mask):
    z=p['z'];g=p['g'];canonical=canonical_lift(p['x'],z,g)
    y=list(canonical)
    for i in range(len(y)):
        if mask>>(i%g)&1:y[i]=z[i]
    return tuple(y)


def independent_double_min(p):
    """Exhaustive 2-copy boolean objective, independent from graph/flow code."""
    k=len(p['weights']);best=None
    for left in range(1<<k):
        for right in range(1<<k):
            if any(not(left>>r&1) or not(right>>r&1) for r in p['forced']):continue
            if any(not((left>>r&1) or (right>>t&1)) or
                   not((left>>t&1) or (right>>r&1)) for r,t in p['covers']):continue
            if any(((left>>r&1) and not(left>>t&1)) or
                   ((right>>r&1) and not(right>>t&1)) for r,t in p['implications']):continue
            w=mask_weight(p,left)+mask_weight(p,right)
            if best is None or w<best:best=w
    return best


def main():
    rng=Random(51220261016)
    count=dict(booleanMaskEquivalences=0,allFeasibleMaskBounds=0,
               exactChainOptima=0,polynomialCutCertificates=0,
               independentDoubledCutMinima=0,exactCopyAgreementCertificates=0,
               oldFiberOptimumIntervals=0,actualPaidHistories=0,
               historySelectiveBounds=0,nonemptyConflictInstances=0,
               forcedClauses=0,coverClauses=0,implicationClauses=0,
               exactEnumerationUnknowns=0,zeroWeightInstances=0,
               deliberatelyNonoptimalChainCandidates=0)
    for n in range(2,9):
        P=tuple(permutations(range(n)))
        sets=[(),(2,),(n-1,),tuple(sorted({2,n-1})),tuple(sorted({3,n-2}))]
        sets=[tuple(s for s in S if 1<=s<n) for S in sets]
        for S in dict.fromkeys(sets):
            valid=[x for x in P if held(x,S)]
            for g in range(1,n+2):
                for _ in range(5):
                    x=rng.choice(valid);z=literal(rng.choice(valid),g)[0]
                    for a,b,lam in ((1,0,1),(0,1,1),(1,1,2),(2,3,7)):
                        p=instance(x,z,g,S,a,b,lam)
                        count['forcedClauses']+=len(p['forced'])
                        count['coverClauses']+=len(p['covers'])
                        count['implicationClauses']+=len(p['implications'])
                        count['nonemptyConflictInstances']+=bool(p['forced'] or p['covers'] or p['implications'])
                        count['zeroWeightInstances']+=not any(p['weights'])
                        best=None
                        for mask in range(1<<min(g,n)):
                            y=independent_hybrid(p,mask);feasible=held(y,S)
                            assert feasible==feasible_mask(p,mask)
                            assert literal(y,g)[0]==z
                            count['booleanMaskEquivalences']+=1
                            if feasible:
                                r=evaluate(p,mask);u,w,c,B=literal(x,g);yy,wy,cy,_=literal(y,g)
                                value=a*wy+b*cy+lam*dist(x,y)
                                assert value==r['candidate_value']
                                assert 0<=value-r['baseline']<=mask_weight(p,mask)
                                weight=mask_weight(p,mask)
                                best=weight if best is None else min(best,weight)
                                count['allFeasibleMaskBounds']+=1
                        e=exact_choice(p,max_chains=n);cut=doubled_cut_choice(p)
                        assert e['value']==best
                        assert cut['cut_value']<=2*best
                        assert best<=cut['selected_weight']<=cut['cut_value']<=2*best
                        if cut['two_copy_agreement']:
                            assert cut['selected_weight']==best and cut['cut_value']==2*best
                            count['exactCopyAgreementCertificates']+=1
                        if min(g,n)<=4:
                            assert cut['cut_value']==independent_double_min(p)
                            count['independentDoubledCutMinima']+=1
                        count['exactChainOptima']+=1;count['polynomialCutCertificates']+=1
                        if n<=7:
                            opt=retained_fiber(x,z,g,S,a,b,lam)
                            assert cut['baseline']<=opt['value']<=cut['candidate_value']
                            count['deliberatelyNonoptimalChainCandidates']+=cut['candidate_value']>opt['value']
                            count['oldFiberOptimumIntervals']+=1
    for n in (13,25,41,80):
        for _ in range(8):
            x=tuple(rng.sample(range(n),n));S=()
            Q=tuple(rng.randrange(1,n) for _ in range(5))+(1,)
            actualcorr=selected=coarse=0
            for g in Q:
                z=tuple(rng.sample(range(n),n))
                for s in S:z=literal(z,s)[0]
                z=literal(z,g)[0]
                p=instance(x,z,g,S);cut=doubled_cut_choice(p)
                assert held(cut['reference'],S) and literal(cut['reference'],g)[0]==z
                actualcorr+=cut['candidate_correction'];selected+=cut['selected_weight'];coarse+=cut['coarse_weight']
                x=literal(x,g)[0];S=tuple(dict.fromkeys(S+(g,)))
            assert actualcorr<=selected<=coarse
            count['actualPaidHistories']+=1;count['historySelectiveBounds']+=1
    # Abstract edge with equal positive weights exercises the factor-two
    # rounding bound. No claim that all abstract instances are Shellsort fibers.
    toy=dict(weights=(1,1),forced=(),covers=((0,1),),implications=())
    optimum=min(mask_weight(toy,m) for m in range(4) if feasible_mask(toy,m))
    # doubled_cut_choice also constructs actual references, so use the same
    # exact network helper only for this separately labeled combinatorial test.
    from scratch_root_chain_choice_fiber_cut import _cut
    flow,reached=_cut(6,((4,0,1),(4,1,1),(2,5,1),(3,5,1),(0,3,5),(1,2,5)),4,5)
    left=sum(1<<r for r in range(2) if r not in reached)
    right=sum(1<<r for r in range(2) if 2+r in reached)
    assert optimum==1 and flow==2 and mask_weight(toy,left|right)==2
    # Same-chain old edges never force a change when the SOURCE really holds
    # them: canonical preserves that entire chain pattern. The model also
    # accepts arbitrary sources, so exercise its genuine unary-force branch.
    fp=instance((3,2,1,0),(0,1,2,3),1,(3,))
    assert fp['forced']==(0,)
    for mask in range(2):
        assert feasible_mask(fp,mask)==held(independent_hybrid(fp,mask),(3,))
        count['booleanMaskEquivalences']+=1
    fc=doubled_cut_choice(fp);fe=exact_choice(fp)
    assert fc['mask']==1 and fc['selected_weight']==fe['value']
    count['forcedClauses']+=len(fp['forced'])
    count['polynomialCutCertificates']+=1;count['exactChainOptima']+=1
    fixtures=[]
    for m in (2,4,8,16,32,64,128):
        x,z=delayed_conflict_family(m)
        assert held(x,(6,)) and held(z,(4,6))
        p=instance(x,z,4,(6,));e=exact_choice(p);cut=doubled_cut_choice(p)
        prefix=prefix_repair(x,z,4,(6,))
        assert e['value']==cut['selected_weight']==2
        assert evaluate(p,1<<3)['candidate_correction']==2
        assert cut['candidate_correction']==2
        assert p['chain_data'][3]==dict(W=1,H=1,R=0)
        assert prefix['selected_rank_excess']==sum(d['H'] for d in p['chain_data'])
        assert prefix['selective_upper']==2*sum(d['H'] for d in p['chain_data'])
        if m>=8:assert 32*(prefix['selective_upper']-2)>=m**3
        if m<=8:
            opt=retained_fiber(x,z,4,(6,))
            assert opt['correction']<=cut['candidate_correction']
        fixtures.append(dict(payloadRows=m,n=len(x),oldGap=6,g=4,
                             exactChainWeight=e['value'],cutSelectedWeight=cut['selected_weight'],
                             stoppedPrefixWeight=prefix['selective_upper'],
                             unusedChainWeight=cut['unused_chain_weight'],cutMask=cut['mask']))
    p=instance(*delayed_conflict_family(4),4,(6,))
    unknown=exact_choice(p,max_chains=2)
    assert unknown['status']=='UNKNOWN' and unknown['value'] is None and unknown['mask'] is None
    count['exactEnumerationUnknowns']+=1
    assert count['coverClauses'] and count['implicationClauses'] and count['deliberatelyNonoptimalChainCandidates']
    data=dict(status='passed',**count,delayedConflictFamily=fixtures,
              abstractRoundingFactorTwo=True,
              scope='exact chain-choice model and polynomial two-approx for its weight; full fiber optimum/global budget open')
    Path('scratch-root-chain-choice-fiber-cut-audit.json').write_text(
        json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(data,ensure_ascii=False))


if __name__=='__main__':main()
