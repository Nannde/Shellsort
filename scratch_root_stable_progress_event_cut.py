"""Future-stable actual chain progress via bad-pair frontiers and event cuts.

Polynomial certificate for ANY old-order interaction graph, but factor-two
is ONLY for the stable-progress WEIGHT optimum. Does not approximate 510's
fiber optimum or 513's unrestricted progress optimum without a new proof.
"""
from itertools import product
from math import prod
from scratch_root_multilevel_chain_fiber_repair import build,compatible,evaluate
from scratch_root_chain_choice_fiber_cut import _cut


def compile_stable(p,compatibility_limit=3000000):
    if p.get('status')!='MULTILEVEL_CHAIN_INSTANCE':return p
    if not isinstance(compatibility_limit,int) or compatibility_limit<1:
        raise ValueError('positive compatibility work budget required')
    lengths=tuple(len(c)-1 for c in p['chains']);events=[];index={};weights=[]
    for r,chain in enumerate(p['chains']):
        for k in range(1,len(chain)):
            index[r,k]=len(events);events.append((r,k))
            inc=chain[k]['cost']-chain[k-1]['cost'];assert inc>=0;weights.append(inc)
    forced=set();covers=set();implications=set();frontiers={};used=0
    unary_thresholds=[]
    for r,chain in enumerate(p['chains']):
        allowed=set(p['domains'][r]);bad=[k for k in range(len(chain)) if k not in allowed]
        threshold=max(bad,default=-1)+1;unary_thresholds.append(threshold)
        if threshold:forced.add(index[r,threshold])
        for k in range(2,len(chain)):implications.add((index[r,k],index[r,k-1]))
    for (r,t),edges in p['edges'].items():
        # Keep coordinatewise-MAXIMAL actual bad pairs. Dominated bad pairs
        # impose no extra upper-orthant restriction and are not duplicated.
        future_max=-1;boundary=[]
        for a in range(lengths[r],-1,-1):
            row_max=-1
            for b in range(lengths[t],-1,-1):
                used+=1+len(edges)
                if used>compatibility_limit:
                    return dict(status='UNKNOWN',value=None,reference=None,
                                reason='stable-frontier compatibility work budget exceeded',work=used)
                if not compatible(p,r,a,t,b):row_max=b;break
            if row_max>future_max:
                boundary.append((a,row_max));future_max=row_max
        assert len(boundary)<=min(lengths[r]+1,lengths[t]+1)
        frontiers[r,t]=tuple(boundary)
        for a,b in boundary:
            # Avoid nonexistent threshold W+1, whose literal is always FALSE.
            R=index.get((r,a+1));T=index.get((t,b+1))
            assert R is not None or T is not None
            if R is None:forced.add(T)
            elif T is None:forced.add(R)
            else:covers.add(tuple(sorted((R,T))))
    return dict(status='STABLE_EVENT_CUT_INSTANCE',progress=p,lengths=lengths,
                events=tuple(events),index=index,weights=tuple(weights),forced=tuple(sorted(forced)),
                covers=tuple(sorted(covers)),implications=tuple(sorted(implications)),
                frontiers=frontiers,unary_thresholds=tuple(unary_thresholds),work=used)


def stable_levels(p,levels):
    if p.get('status')!='STABLE_EVENT_CUT_INSTANCE':raise ValueError('compiled stable instance required')
    if len(levels)!=len(p['lengths']):return False
    if any(not isinstance(k,int) or not p['unary_thresholds'][r]<=k<=p['lengths'][r]
           for r,k in enumerate(levels)):return False
    return all(not(levels[r]<=a and levels[t]<=b)
               for (r,t),boundary in p['frontiers'].items() for a,b in boundary)


def mask_to_levels(p,mask):
    if not isinstance(mask,int) or not 0<=mask<(1<<len(p['events'])):
        raise ValueError('invalid event mask')
    if any(not(mask>>i&1) for i in p['forced']):raise ValueError('forced event absent')
    if any(not((mask>>i&1) or (mask>>j&1)) for i,j in p['covers']):raise ValueError('bad-pair boundary uncovered')
    if any((mask>>i&1) and not(mask>>j&1) for i,j in p['implications']):raise ValueError('event prefix implication violated')
    levels=[0]*len(p['lengths'])
    for i,(r,k) in enumerate(p['events']):
        if mask>>i&1:levels[r]=max(levels[r],k)
    assert sum(levels)==mask.bit_count() and stable_levels(p,levels)
    return tuple(levels)


def exact_stable(p,combination_limit=1000000):
    if p.get('status')!='STABLE_EVENT_CUT_INSTANCE':return p
    if not isinstance(combination_limit,int) or combination_limit<1:
        raise ValueError('positive Cartesian comparison limit required')
    count=prod(w+1 for w in p['lengths'])
    if count>combination_limit:
        return dict(status='UNKNOWN',value=None,reference=None,
                    reason='exact stable-progress Cartesian limit exceeded',combinations=count)
    best=None;arg=None
    for levels in product(*(range(w+1) for w in p['lengths'])):
        if stable_levels(p,levels):
            weight=sum(p['progress']['chains'][r][k]['cost'] for r,k in enumerate(levels))
            if best is None or weight<best:best=weight;arg=levels
    assert arg is not None
    result=evaluate(p['progress'],arg)
    result.update(status='EXACT_STABLE_PROGRESS_WEIGHT_OPTIMUM',value=best,
                  scope='stable-progress weight optimum, NOT original progress or fiber optimum')
    return result


def cut_stable(p):
    if p.get('status')!='STABLE_EVENT_CUT_INSTANCE':return p
    weights=p['weights'];N=len(weights);source=2*N;sink=source+1
    INF=2*sum(weights)+1;arcs=[]
    for i,w in enumerate(weights):arcs.extend(((source,i,w),(N+i,sink,w)))
    for i in p['forced']:arcs.extend(((i,sink,INF),(source,N+i,INF)))
    for i,j in p['covers']:arcs.extend(((i,N+j,INF),(j,N+i,INF)))
    for i,j in p['implications']:arcs.extend(((j,i,INF),(N+i,N+j,INF)))
    flow,reached=_cut(2*N+2,arcs,source,sink)
    left=sum(1<<i for i in range(N) if i not in reached)
    right=sum(1<<i for i in range(N) if N+i in reached)
    mask=left|right;levels=mask_to_levels(p,mask)
    result=evaluate(p['progress'],levels)
    cost=sum(weights[i] for i in range(N) if mask>>i&1)
    assert result['selected_weight']==cost<=flow
    assert sum(weights[i] for i in range(N) if left>>i&1)+sum(weights[i] for i in range(N) if right>>i&1)==flow
    assert sum(c for u,v,c in arcs if u in reached and v not in reached)==flow
    result.update(status='CERTIFIED_STABLE_PROGRESS_TWO_APPROX_UPPER',event_mask=mask,
                  left_copy_mask=left,right_copy_mask=right,cut_value=flow,
                  stable_optimum_lower_numerator=flow,stable_optimum_lower_denominator=2,
                  exact_copy_agreement=left==right,event_nodes=N,cut_nodes=2*N+2,cut_arcs=len(arcs),
                  scope='factor two ONLY for future-stable progress weight; actual candidate is a feasible fiber upper')
    return result


def isolated_guard_family(q):
    """Old 3q/new 2q, a local real conflict plus always-safe costly chains."""
    if not isinstance(q,int) or q<2:raise ValueError('integer q>=2 required')
    n=4*q;x=[None]*n;z=[None]*n
    base=(0,3,2,1);target=(1,0,2,3)
    for k in range(4):x[k*q]=base[k];z[k*q]=target[k]
    # The first/third-quarter chains use LOW rank interval, second/fourth
    # use HIGH interval. Every old edge on these residues is therefore safe
    # in all independent future states, despite quadratic actual excess.
    low=4;high=4+2*(q-1)
    for r in range(1,q):
        x[r]=low+(q-1)+(r-1);x[2*q+r]=low+(r-1)
        x[q+r]=high+(q-1)+(r-1);x[3*q+r]=high+(r-1)
        z[r]=x[2*q+r];z[2*q+r]=x[r]
        z[q+r]=x[3*q+r];z[3*q+r]=x[q+r]
    assert sorted(x)==sorted(z)==list(range(n))
    return tuple(x),tuple(z)
