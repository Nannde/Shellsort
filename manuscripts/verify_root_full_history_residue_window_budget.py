"""Independent ANY-N literal insertion, actual roles and mixed window budget.

Writes456audit only. Full q-chain inputs enumerated independently;
oldlongprefix actually run and all long chains/comparisons retained.
No old mutating driver invoked. Finite evidence not an all-size proof.
"""
from collections import Counter,defaultdict
from itertools import permutations,combinations
from fractions import Fraction as F
from functools import lru_cache
from random import Random
from pathlib import Path
import json
from scratch_root_full_history_residue_window_budget import (
    make_full_history_residue_window_model,full_history_window_energy,
    actual_full_history_window_event,actual_full_history_window_conditional_budget)

ROOT=Path(__file__).resolve().parent;counts=Counter()

def standard(values,gaps,*,logswaps=False):
    a=list(values);W=C=0;log=[]
    for g in gaps:
        for i in range(g,len(a)):
            v=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<=v:break
                if logswaps:log.append((j-g,j,a[j-g],v))
                a[j]=a[j-g];j-=g;W+=1
            a[j]=v
    return tuple(a),W,C,tuple(log)

def chain_inputs(N,q):
    chains=[tuple(range(a,N,q)) for a in range(q)]
    def build(k,remaining,x):
        if k==q-1:
            y=list(x)
            for i,v in zip(chains[k],remaining):y[i]=v
            yield tuple(y);return
        for chosen in combinations(remaining,len(chains[k])):
            select=set(chosen);y=list(x)
            for i,v in zip(chains[k],chosen):y[i]=v
            yield from build(k+1,tuple(v for v in remaining if v not in select),y)
    yield from build(0,tuple(range(N)),[None]*N)

def span_barrier(x,H):return all(x[i]<x[j] for i in range(len(x)) for j in range(i+2*H,len(x)))

@lru_cache(None)
def independent_sorted_reflection_price(local):
    s=len(local)//2;total=0;number=0
    assert all(a<b for side in (local[:s],local[s:]) for a,b in zip(side,side[1:]))
    for word in permutations(range(s)):
        number+=1;_,W,C,log=standard(local,tuple(s+c for c in word));total+=W
    return F(total,number)

def independent_complete_phi(x,U,V):
    L=sorted((x[i] for i in U),reverse=True);R=sorted(x[j] for j in V)
    return sum((F(1,max(i+1,j+1)) for i,a in enumerate(L) for j,b in enumerate(R) if a>b),F(0))

def independent_adjacent_blocks(model,x):
    H=model['H'];q=model['q'];M=model['paddedN'];rows=[]
    for cell in range(M//H-1):
        start=cell*H
        for a in range(q):
            U=tuple(start+i for i in range(a,H,q))
            for b in range(q):
                V=tuple(start+H+j for j in range(b,H,q))
                shift=int(a>b);s=min(len(U),len(V)-shift)
                if s<=0:continue
                left=U[:s];right=V[shift:shift+s]
                local=tuple(x[i] for i in left)+tuple(x[j] for j in right)
                rows.append((left,right,independent_sorted_reflection_price(local)))
    return tuple(rows)

def audit_event(model,x,g,*,independent_blocks):
    N=model['N'];M=model['paddedN'];H=model['H'];q=model['q']
    out,fee,C,log=standard(x[:N],(g,),logswaps=True)
    padded=out+tuple(range(N,M));cert=actual_full_history_window_event(model,x,g)
    assert cert['status']=='exact_actual_window_event'
    assert cert['valuesAfter']==padded and cert['actualMoves']==fee
    sites=[v for i,j,hi,lo in log for v in (i,j)]
    assert len(sites)==len(set(sites))
    assert all(i in model['sourceSites'] and j in model['sinkSites'] for i,j,hi,lo in log)
    assert all(j//H-i//H in (1,2) for i,j,hi,lo in log)
    assert all(out[i]<out[i+q] for i in range(N-q)) and span_barrier(out,H)
    assert C<=fee+N-g
    counts['actualCompleteLongChainFixedRolePassChecks']+=1
    if M>N:counts['nonmultipleLengthPaddedProjectionPassChecks']+=1
    if any(i+2*g<N for i in range(g)):counts['actualLongerThanTwoInsertionChains']+=1
    if independent_blocks:
        before=independent_adjacent_blocks(model,x);after=independent_adjacent_blocks(model,padded)
        loss=F(0)
        for (U,V,phi),(u,v,postphi) in zip(before,after):
            us=set(U);vs=set(V);mid=list(x)
            for i,j,hi,lo in log:
                if i in us and j in vs:mid[i],mid[j]=x[j],x[i]
            value=independent_sorted_reflection_price(tuple(mid[i] for i in U)+tuple(mid[j] for j in V))
            assert value>=postphi;loss+=value-postphi
            # Opposite-role endpoint updates can occur; their whole
            # local available row/column is genuinely permanently ordered.
            for i,j,hi,lo in log:
                if i in vs or j in us:
                    counts['realOppositeOrientationInactiveEndpointUpdates']+=1
            counts['independentOwnThenExternalReflectionWindowChecks']+=1
        assert loss==cert['adjacentExternalLoss']
        adjacent=sum((v for U,V,v in before),F(0));far=F(0);rebate=F(0);external=F(0)
        for U,V in model['farBlocks']:
            price=independent_complete_phi(x,U,V);far+=price
            internal=[(i,j) for i,j,hi,lo in log if i in U and j in V]
            middle=list(x);single_drops=F(0)
            for i,j in internal:
                one=list(x);one[i],one[j]=x[j],x[i]
                single_drops+=price-independent_complete_phi(one,U,V)
                middle[i],middle[j]=x[j],x[i]
            internal_price=independent_complete_phi(middle,U,V)
            rebate+=price-internal_price-single_drops
            external+=internal_price-independent_complete_phi(padded,U,V)
            counts['independentFarWindowCoverAndBatchRebateChecks']+=1
        assert adjacent+far==cert['energyBefore']
        assert rebate==cert['farBatchRebate'] and external==cert['farExternalLoss']
    return padded,cert

def whole_case(x,H,q,*,all_words=True,independent_blocks=True,conditional=True):
    model=make_full_history_residue_window_model(x,H,q)
    assert model['status']=='exact_actual_band_model'
    N=len(x);M=model['paddedN']
    assert model['entryEnergy']<=2*(M-H)*(q-1)+model['farEndpointCount']<=(2*q-1)*N
    endpoints=[v for U,V in model['farBlocks'] for v in U+V]
    assert len(set(endpoints))==len(endpoints) and model['farEndpointCount']==len(endpoints)
    assert all(x[i]<x[j] for i,j,g in ((i,j,j-i) for U,V in model['farBlocks'] for i in U for j in V) if g>=2*H)
    words=tuple(permutations(range(H,2*H)))
    if not all_words:words=words[:1]+words[-1:]
    sumW=0;sumD=F(0);matrix_sums=defaultdict(int)
    for word in words:
        a=model['initialValues'];W=0;D=F(0);C=0
        for t,g in enumerate(word):
            if conditional:
                budget=actual_full_history_window_conditional_budget(model,a,word[t:])
                assert budget['status']=='exact_actual_global_conditional_window_budget'
                assert sum((row['martingaleIncrement'] for row in budget['events']),F(0))==0
                counts['ONEGlobalRemainingColorConditionalBudgets']+=1
            a,event=audit_event(model,a,g,independent_blocks=independent_blocks)
            W+=event['actualMoves'];D+=event['totalDissipation']
        assert full_history_window_energy(model,a)['energy']==0
        direct,dw,dc,log=standard(x,word,logswaps=True)
        assert direct==a[:N] and dw==W
        assert dc<=W+sum(N-g for g in word)
        joint=defaultdict(int)
        for i,j,hi,lo in log:
            joint[hi,i,j]+=1;joint[lo,i,j]-=1
        assert sum(v*v for v in joint.values())==2*W
        for k,v in joint.items():matrix_sums[k]+=v
        counts['literalWholeNumericRankEdgeMatrixNormChecks']+=1
        sumW+=W;sumD+=D
        counts['actualSameInputWholeBandHistories']+=1
    if all_words:
        assert F(sumW,len(words))+sumD/len(words)==model['entryEnergy']
        counts['independentWholeHistoryExpectedMovePlusDissipationIdentities']+=1
        static=sum((F(v,len(words))**2 for v in matrix_sums.values()),F(0))
        innovation=F(2*sumW,len(words))-static
        assert static>=0 and innovation>=0
        assert static+innovation<=model['combinedStaticAndInnovationUpper']<=2*(2*q-1)*N
        counts['ALLNJointRankStaticAndInnovationBudgetChecks']+=1
    counts['actualRetainedSpanBarrierEntryCases']+=1
    return model

def main():
    rng=Random(456);reports=[]
    # EVERY q-sorted entrance holding the real span barrier in these
    # finite models, all full band words, genuine insertion arrays.
    for N,H,q in ((5,2,2),(6,2,2),(7,2,2),(8,3,2),(7,3,3),(8,3,3)):
        for x in chain_inputs(N,q):
            if not span_barrier(x,H):continue
            whole_case(x,H,q,independent_blocks=True,conditional=True)
            counts['ALLSmallRetainedAndOldLongHeldOrdinaryInputs']+=1
    # Actual acquisition prefixes run completely before using entry.
    for N,H,q in ((9,3,2),(10,3,3),(13,4,2),(15,4,3),(19,5,4),(23,6,5),(26,8,3)):
        for trial in range(3):
            original=tuple(rng.sample(range(N),N))
            prefix=(q,)+tuple(range(N-1,2*H-1,-1))
            entry,pw,pc,log=standard(original,prefix,logswaps=True)
            assert span_barrier(entry,H) and all(entry[i]<entry[i+q] for i in range(N-q))
            model=whole_case(entry,H,q,all_words=H<=4,independent_blocks=H<=4,conditional=H<=4)
            word=list(range(H,2*H));rng.shuffle(word)
            output,bw,bc,log=standard(entry,word,logswaps=True)
            direct,tw,tc,log=standard(original,prefix+tuple(word),logswaps=True)
            assert direct==output and tw==pw+bw and tc==pc+bc
            assert all(output[i]<output[i+g] for g in range(H,N) for i in range(N-g))
            counts['fullyPaidActualPrefixBandCostTransfers']+=1
    # Ordinary growing2sorted examples with MANY cells, far successes,
    # and actual swaps in long chains. Fixed-role source replay always literal.
    for H,N in ((2,15),(3,20),(4,25),(5,33),(6,43),(8,57),(12,85)):
        q=2;x=list(range(N))
        for _ in range(4):
            rng.shuffle(x)
            x,_,_,_=standard(x,(q,)+tuple(range(N-1,2*H-1,-1)))
            model=make_full_history_residue_window_model(x,H,q)
            assert model['status']=='exact_actual_band_model'
            a=model['initialValues'];word=list(range(H,2*H));rng.shuffle(word)
            for g in word:a,_=audit_event(model,a,g,independent_blocks=H<=4)
            assert full_history_window_energy(model,a)['energy']==0
            counts['manyCellGrowing2SortedActualHistories']+=1
            x=list(x)
    for bad in ((tuple(reversed(range(8))),2,2),((4,0,5,1,6,2,7,3),2,2)):
        assert make_full_history_residue_window_model(*bad)['status']=='NOT_APPLICABLE'
        counts['actualEntrancePremiseRejections']+=1
    source=(2,0,3,1,4,5,6,7);model=make_full_history_residue_window_model(source,2,2)
    assert model['status']=='exact_actual_band_model'
    assert actual_full_history_window_conditional_budget(model,model['initialValues'],())['status']=='NOT_APPLICABLE'
    counts['trueRemainingColorPremiseRejections']+=1
    # An initialized model is not licensed to analyze an arbitrary
    # later array with new inversions or lost span barrier.
    altered=(4,0,5,1,6,2,7,3)
    assert actual_full_history_window_event(model,altered,2)['status']=='NOT_APPLICABLE'
    counts['currentActualHistoryDomainRejections']+=1
    for limits in (dict(max_sites=0),dict(max_blocks=0)):
        result=make_full_history_residue_window_model(source,2,2,**limits)
        assert result['status']=='UNKNOWN' and 'entryEnergy' not in result and 'uniformMeanMovesUpper' not in result
        counts['unknownWithoutCostEnergyOrModel']+=1
    for badargs in ((source,0,1),(source,2,3)):
        try:make_full_history_residue_window_model(*badargs)
        except ValueError:counts['invalidModelRejections']+=1
        else:raise AssertionError('Invalid actual window geometry accepted')
    result=dict(section=456,counts=dict(counts),scope='ANY-N q-sorted entry and true invspan<2H: global full-band EW+dissipation=adjacentReflection+farCoveredPhi <=(2q-1)N; actual insertion/scans paid. Not final matching or uniformINPUT theorem, not Lean-verified')
    (ROOT/'scratch-root-full-history-residue-window-budget-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
