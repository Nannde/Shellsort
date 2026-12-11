"""Exact offline selector on original-uniform binary threshold pushforwards.

Production uses the proved SN narrow intervals. Calibration accepts explicit
disjoint intervals but does not claim those toy intervals meet the SN drift.
Resource limits return UNKNOWN without a partially certified word.
"""
from math import factorial
from scratch_root_oct28_strict_narrow_schedule import bands,H


def masks_for_gap(n,g):
    chains=[]
    for r in range(g):
        positions=list(range(r,n,g))
        masks=[0]
        for i in positions:masks.append(masks[-1]|(1<<i))
        chains.append((r,masks[-1],masks))
    return chains


def score(n,states,counts,weights,g):
    chains=masks_for_gap(n,g);value=0
    for state,t,weight in zip(states,counts,weights):
        pos_sum=0
        for r,mask,_ in chains:
            a=(state&mask).bit_count()
            pos_sum+=r*a+g*a*(a-1)//2
        moment=pos_sum-t*(t-1)//2
        assert moment>=0
        value+=2*weight*moment
    return value


def advance(n,states,g):
    chains=masks_for_gap(n,g)
    return [sum(prefixes[(state&mask).bit_count()] for _,mask,prefixes in chains)
            for state in states]


def select_intervals(n,intervals,max_states=1<<18,max_candidates=100000):
    assert n>=1
    if n==1:return dict(status='EXACT',n=1,word=[],trace=[])
    if n>max_states.bit_length()-1 or 1<<n>max_states:
        return dict(status='UNKNOWN',reason='original binary-state budget',n=n)
    count=1<<n
    states=list(range(count));counts=[s.bit_count() for s in states]
    weights=[factorial(t)*factorial(n-t) for t in counts]
    chosen=[];trace=[];evaluated=0;previous_lower=n
    for lo,hi in intervals:
        if not (2<=lo<hi<=n and hi<=previous_lower):
            raise ValueError('Intervals must be disjoint, descending and legal')
        candidates=range(lo|1,hi,2)
        if not candidates:raise ValueError('Empty odd candidate interval')
        evaluated+=len(candidates)
        if evaluated>max_candidates:
            return dict(status='UNKNOWN',reason='candidate budget',n=n)
        scores=[(score(n,states,counts,weights,g),g) for g in candidates]
        best,g=min(scores)
        assert best*len(scores)<=sum(s for s,_ in scores)
        states=advance(n,states,g)
        chosen.append(g)
        trace.append(dict(interval=[lo,hi],chosen=g,energy_numerator=best,
                          denominator=factorial(n),candidate_scores=[[h,s] for s,h in scores]))
        previous_lower=lo
    states=advance(n,states,1);chosen.append(1)
    assert all(s==(1<<t)-1 for s,t in zip(states,counts))
    assert all(a>b for a,b in zip(chosen,chosen[1:]))
    return dict(status='EXACT',n=n,word=chosen,trace=trace,
                binary_originals=count,candidates=evaluated)


def production_select(n,max_states=1<<18,max_candidates=100000):
    if n==1:return dict(status='EXACT_PRODUCTION_BASE',n=n,word=[])
    if (n-1)//2<H:
        return dict(status='EXACT_PRODUCTION_BASE',n=n,word=[1])
    result=select_intervals(n,bands(n),max_states,max_candidates)
    if result['status']=='EXACT':result['status']='EXACT_PRODUCTION'
    return result
