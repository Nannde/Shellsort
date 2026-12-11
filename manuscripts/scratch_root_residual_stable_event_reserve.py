"""Same-pass residual stable repair reservation, with explicit refunds.

Uses ONE original actual-event graph. Past event capacities are set to zero;
the hard constraints stay fixed. Exact residual optimum is a reserve clock,
and persistent rounded plans give certified feasible upper reserves without
re-purchasing the initial stock. Not a multi-pass asymptotic bound.
"""
from itertools import product
from math import prod
from scratch_root_stable_progress_event_cut import stable_levels,mask_to_levels
from scratch_root_multilevel_chain_fiber_repair import evaluate
from scratch_root_chain_choice_fiber_cut import _cut
from scratch_root_chain_fiber_grammar_envelope import complete_pass
from scratch_root_coherent_word_grammar_potential import distance


def levels_mask(s,levels):
    if s.get('status')!='STABLE_EVENT_CUT_INSTANCE':raise ValueError('compiled stable instance required')
    levels=tuple(levels)
    if len(levels)!=len(s['lengths']) or any(not isinstance(k,int) or not 0<=k<=s['lengths'][r]
                                          for r,k in enumerate(levels)):
        raise ValueError('valid actual chain progress required')
    return sum(1<<i for i,(r,k) in enumerate(s['events']) if k<=levels[r])


def future_cost(s,plan,past):
    return sum(w for i,w in enumerate(s['weights']) if plan>>i&1 and not(past>>i&1))


def current_arrays(s,levels):
    p=s['progress'];X=list(p['x']);Y=list(p['canonical'])
    for r,k in enumerate(levels):
        state=p['chains'][r][k];X[r::p['g']]=state['source'];Y[r::p['g']]=state['reference']
    return tuple(X),tuple(Y)


def exact_residual(s,levels,combination_limit=1000000):
    past=levels_mask(s,levels);count=prod(w+1 for w in s['lengths'])
    if count>combination_limit:
        return dict(status='UNKNOWN',value=None,reference=None,reason='exact residual progress limit exceeded')
    best=None;arg=None
    for candidate in product(*(range(w+1) for w in s['lengths'])):
        if stable_levels(s,candidate):
            plan=levels_mask(s,candidate);val=future_cost(s,plan,past)
            if best is None or val<best:best=val;arg=plan|past
    assert arg is not None
    result=plan_certificate(s,levels,arg)
    assert result['remaining_weight']==best
    result.update(status='EXACT_RESIDUAL_STABLE_RESERVE',value=best,
                  scope='exact residual stable-weight optimum, not exact retained fiber optimum')
    return result


def plan_certificate(s,levels,plan):
    past=levels_mask(s,levels);joined=plan|past
    target_levels=mask_to_levels(s,joined)
    X,Y=current_arrays(s,levels);p=s['progress'];g=p['g']
    target=evaluate(p,target_levels)['reference']
    u,w,c,B=complete_pass(X,g);z,wy,cy,_=complete_pass(target,g)
    assert z==p['z'] and distance(X,Y)==distance(u,z)
    a=p['alpha'];b=p['beta'];lam=p['lam']
    baseline=a*w+b*c+lam*distance(u,z)
    value=a*wy+b*cy+lam*distance(X,target)
    remaining=future_cost(s,joined,past)
    assert 0<=value-baseline<=remaining
    total=sum(w for i,w in enumerate(s['weights']) if not(past>>i&1))
    assert remaining<=total
    return dict(status='PROVED_RESIDUAL_PLAN_UPPER',levels=tuple(levels),plan_mask=joined,
                reference=target,current_source=X,baseline=baseline,candidate_value=value,
                candidate_correction=value-baseline,remaining_weight=remaining,
                remaining_full_stock=total,reference_moves=wy,reference_comparisons=cy,
                scope='same original event prices, only future selected events charged')


def residual_cut(s,levels):
    past=levels_mask(s,levels);N=len(s['events']);source=2*N;sink=source+1
    weights=tuple(0 if past>>i&1 else w for i,w in enumerate(s['weights']))
    INF=2*sum(weights)+1;arcs=[]
    for i,w in enumerate(weights):arcs.extend(((source,i,w),(N+i,sink,w)))
    for i in s['forced']:arcs.extend(((i,sink,INF),(source,N+i,INF)))
    for i,j in s['covers']:arcs.extend(((i,N+j,INF),(j,N+i,INF)))
    for i,j in s['implications']:arcs.extend(((j,i,INF),(N+i,N+j,INF)))
    D,reached=_cut(2*N+2,arcs,source,sink)
    left=sum(1<<i for i in range(N) if i not in reached)
    right=sum(1<<i for i in range(N) if N+i in reached)
    assert sum(w*((left>>i&1)+(right>>i&1)) for i,w in enumerate(weights))==D
    assert sum(c for u,v,c in arcs if u in reached and v not in reached)==D
    # Both original copied assignments may be completed by the already-past
    # prefix at zero cost. OR then remains a valid actual event prefix.
    left|=past;right|=past;plan=left|right
    result=plan_certificate(s,levels,plan)
    assert result['remaining_weight']<=D<=2*result['remaining_full_stock']
    result.update(status='CERTIFIED_RESIDUAL_STABLE_CUT',cut_value=D,
                  residual_optimum_lower_numerator=D,residual_optimum_lower_denominator=2,
                  left_copy_mask=left,right_copy_mask=right,
                  scope='factor two only for residual stable-weight optimum; fixed hard graph')
    return result


def event_history(s,reoptimize=True):
    """Run literal source g-insertion and carry an initial feasible plan.

    Budget physical depletion and reoptimization refunds separately. Adding
    a cheaper feasible plan can only release reserve, never require a new
    purchase. The actual source pass W/C/scans is recorded independently.
    """
    p=s['progress'];g=p['g'];X=list(p['x']);n=len(X);levels=[0]*len(s['lengths'])
    initial=residual_cut(s,levels);plans=[initial['plan_mask']]
    reserve=initial['remaining_weight'];initial_reserve=reserve
    rows=[dict(levels=tuple(levels),reserve=reserve,remaining_stock=initial['remaining_full_stock'],
               cut_value=initial['cut_value'],physical_depletion=0,reoptimization_refund=0,
               selected_plan_mask=initial['plan_mask'],new_plan_mask=initial['plan_mask'])]
    paid=refund=0;actualW=actualC=actualB=0
    for i in range(g,n):
        j=i;actualB+=1
        while j>=g:
            actualC+=1
            if X[j-g]<X[j]:break
            r=j%g;event=s['index'][r,levels[r]+1];increment=s['weights'][event]
            X[j-g],X[j]=X[j],X[j-g];j-=g;levels[r]+=1;actualW+=1
            past=levels_mask(s,levels)
            carried=min(future_cost(s,plan,past) for plan in plans)
            physical=reserve-carried
            assert 0<=physical<=increment
            cut=residual_cut(s,levels)
            if reoptimize:plans.append(cut['plan_mask'])
            now=min(future_cost(s,plan,past) for plan in plans)
            saving=carried-now
            assert saving>=0
            if reoptimize:assert now<=cut['cut_value']
            paid+=physical;refund+=saving;reserve=now
            bestplan=min(plans,key=lambda plan:future_cost(s,plan,past))
            cert=plan_certificate(s,levels,bestplan)
            assert cert['remaining_weight']==reserve and cert['current_source']==tuple(X)
            assert initial_reserve==paid+refund+reserve
            rows.append(dict(levels=tuple(levels),event=event,event_weight=increment,
                             reserve=reserve,remaining_stock=cut['remaining_full_stock'],cut_value=cut['cut_value'],
                             physical_depletion=physical,reoptimization_refund=saving,
                             selected_plan_mask=bestplan,
                             new_plan_mask=cut['plan_mask'] if reoptimize else None,
                             candidate_correction=cert['candidate_correction']))
    assert tuple(X)==complete_pass(p['x'],g)[0]
    assert (tuple(X),actualW,actualC,actualB)==complete_pass(p['x'],g)
    assert reserve==0 and initial_reserve==paid+refund
    return dict(status='PROVED_PREPAID_RESERVE_HISTORY',initial_reserve=initial_reserve,
                initial_plan_mask=initial['plan_mask'],
                physical_depletion=paid,reoptimization_refunds=refund,terminal_reserve=reserve,
                actual_source_moves=actualW,actual_source_comparisons=actualC,actual_source_scans=actualB,
                rows=rows,reoptimized=reoptimize,
                scope='one actual complete pass; no global cross-pass occupation theorem')
