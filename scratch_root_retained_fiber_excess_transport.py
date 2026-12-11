"""Retained-order compatible fiber optimum and sharp rank-excess repair.

The next-rank color is prescribed by a fixed g-sorted TARGET. Actual
retained position-order ideals are never reset. The exact state count may
be large; work exhaustion returns UNKNOWN, with no guessed value/witness.
"""
from functools import lru_cache
from math import prod
from scratch_root_chain_fiber_grammar_envelope import complete_pass,validate
from scratch_root_coherent_word_grammar_potential import distance


class WorkLimit(Exception):pass


def retained_fiber(x,z,g,held=(),alpha=1,beta=0,distance_price=None,state_limit=200000):
    """Exact min_(y held,F_gy=z) [alpha W_g(y)+beta C_g(y)+lambda d(x,y)].

    lambda defaults to alpha+beta. The nonnegative correction above 509's
    unconstrained baseline is bounded by actual source excess + records.
    q=min nonvacuous held gap, or q=n if no held gap. At most prod(ell_q+1)
    position ideals, each with at most q eligible next sites.
    """
    x=validate(x);z=validate(z);n=len(x)
    if len(z)!=n or not isinstance(g,int) or g<1:raise ValueError('same length, positive integer g required')
    held=tuple(sorted(set(held)))
    if any(not isinstance(s,int) or s<1 for s in held):raise ValueError('positive integer retained gaps required')
    if any(not isinstance(v,int) or v<0 for v in (alpha,beta)) or alpha+beta==0:
        raise ValueError('nonnegative integer fee weights with positive sum required')
    lam=alpha+beta if distance_price is None else distance_price
    if not isinstance(lam,int) or lam<alpha+beta:raise ValueError('integer distance price >= alpha+beta required')
    if not isinstance(state_limit,int) or state_limit<1:raise ValueError('positive integer state limit required')
    if any(z[i]>z[i+s] for s in held+(g,) for i in range(n-s)):
        raise ValueError('target must hold ALL retained orders and g-order')
    nonvacuous=tuple(s for s in held if s<n);q=min(nonvacuous,default=n)
    full=(1<<n)-1
    positions=[0]*n
    for i,r in enumerate(z):positions[r]=i
    colors=tuple(i%g for i in positions)
    pred=tuple(sum(1<<(i-s) for s in nonvacuous if s<=i) for i in range(n))
    chains=tuple(sum(1<<i for i in range(r,n,q)) for r in range(q))
    lower=tuple(sum(1<<j for j in range(n) if x[j]<x[i]) for i in range(n))
    before=tuple(sum(1<<j for j in range(i%g,i,g)) for i in range(n))
    lengths=tuple(len(range(r,n,q)) for r in range(q))
    ideal_bound=prod(a+1 for a in lengths);used=edges=dead=0;choices={}

    @lru_cache(None)
    def solve(I):
        nonlocal used,edges,dead
        used+=1
        if used>state_limit:raise WorkLimit
        if I==full:return 0
        t=I.bit_count();best=None;bestsite=None
        for chain in chains:
            rest=chain&~I
            if not rest:continue
            bit=rest&-rest;i=bit.bit_length()-1
            if i%g!=colors[t] or pred[i]&~I:continue
            remaining=full^(I|bit)
            w=(before[i]&remaining).bit_count()
            c=w+bool(before[i]&I)
            d=(lower[i]&remaining).bit_count()
            tail=solve(I|bit);edges+=1
            if tail is None:continue
            value=alpha*w+beta*c+lam*d+tail
            if best is None or value<best:best=value;bestsite=i
        if best is None:dead+=1
        else:choices[I]=bestsite
        return best
    try:value=solve(0)
    except (WorkLimit,RecursionError) as err:
        return dict(status='UNKNOWN',value=None,reference=None,explored=used,
                    ideal_state_bound=ideal_bound,reason=type(err).__name__+'; no guessed correction')
    assert value is not None # z itself is a feasible preimage, so root is live.
    y=[None]*n;I=0
    for rank in range(n):
        i=choices[I];y[i]=rank;I|=1<<i
    y=tuple(y);out,w,c,B=complete_pass(x,g);yy,wy,cy,By=complete_pass(y,g)
    assert yy==z and B==By
    assert all(y[i]<y[i+s] for s in held for i in range(n-s))
    d=distance(x,y);baseline=alpha*w+beta*c+lam*distance(out,z)
    assert value==alpha*wy+beta*cy+lam*d
    Qx=sum((a-i)**2 for i,a in enumerate(x));Qu=sum((a-i)**2 for i,a in enumerate(out))
    assert (Qx-Qu)%(2*g)==0
    span=(Qx-Qu)//(2*g);excess=span-w;record_refund=w+B-c
    correction=value-baseline
    bound=2*lam*excess+(lam-alpha-beta)*w+beta*record_refund
    assert 0<=correction<=bound and used<=ideal_bound
    return dict(status='EXACT_RETAINED_FIBER_OPTIMUM',value=value,reference=y,
                reference_moves=wy,reference_comparisons=cy,distance=d,
                baseline=baseline,correction=correction,correction_upper=bound,
                source_moves=w,source_comparisons=c,source_rank_excess=excess,
                source_nonroot_records=record_refund,states=used,edges=edges,
                dead_states=dead,q=q,ideal_state_bound=ideal_bound,
                alpha=alpha,beta=beta,distance_price=lam,
                source_holds=all(x[i]<x[i+s] for s in held for i in range(n-s)),
                scope='exact old-order compatible correction; no global small-budget claim')
