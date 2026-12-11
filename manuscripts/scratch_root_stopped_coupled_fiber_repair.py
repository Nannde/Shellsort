"""Constructive retained-fiber upper via a stopped coupled real insertion pass.

Returns a FEASIBLE UPPER, never a claim of the exact constrained optimum.
Both arrays follow the source's successful g-adjacent exchanges. The first
reference checkpoint satisfying every old order stops the repair ledger;
unused excess and record stock are refunded. No global small-budget claim.
"""
from scratch_root_chain_fiber_grammar_envelope import validate,complete_pass,canonical_lift
from scratch_root_coherent_word_grammar_potential import distance


def repair(x,z,g,held=(),alpha=1,beta=0,distance_price=None,work_limit=1000000):
    x=validate(x);z=validate(z);n=len(x);held=tuple(sorted(set(held)))
    if len(z)!=n or not isinstance(g,int) or g<1:raise ValueError('same length and positive integer gap required')
    if any(not isinstance(s,int) or s<1 for s in held):raise ValueError('positive integer retained generators required')
    if any(not isinstance(a,int) or a<0 for a in (alpha,beta)) or alpha+beta==0:
        raise ValueError('nonnegative integer fee weights with positive sum required')
    lam=alpha+beta if distance_price is None else distance_price
    if not isinstance(lam,int) or lam<alpha+beta:raise ValueError('distance price >= alpha+beta required')
    if not isinstance(work_limit,int) or work_limit<1:raise ValueError('positive integer work limit required')
    if any(z[i]>z[i+s] for s in held+(g,) for i in range(n-s)):
        raise ValueError('target must hold ALL old generators and g')
    generators=tuple(s for s in held if s<n)
    X=list(x);Y=list(canonical_lift(x,z,g))
    edges=[(i,i+s) for s in generators for i in range(n-s)]
    incident=[set() for _ in range(n)]
    for k,(i,j) in enumerate(edges):incident[i].add(k);incident[j].add(k)
    bad={k for k,(i,j) in enumerate(edges) if Y[i]>Y[j]}
    initial_bad=len(bad);k=E=rho=work=tests=0;trace=[];stop=not bad
    for i in range(g,n):
        if stop:break
        j=i
        while j>=g:
            work+=1
            if work>work_limit:
                return dict(status='UNKNOWN',candidate_value=None,reference=None,
                            comparisons_processed=work,reason='repair work limit exceeded; no guessed upper')
            # The canonical chain pattern and all subsequent COMMON site
            # swaps preserve the success/failure pattern in both arrays.
            assert (X[j-g]>X[j])==(Y[j-g]>Y[j])
            if X[j-g]<X[j]:break
            a=j-g;b=j;A=X[a];B=X[b]
            affected=incident[a]|incident[b]
            for e in affected:bad.discard(e)
            X[a],X[b]=X[b],X[a];Y[a],Y[b]=Y[b],Y[a]
            for e in affected:
                u,v=edges[e]
                if Y[u]>Y[v]:bad.add(e)
            k+=1;E+=A-B-1;rho+=a<g;tests+=len(affected)
            trace.append(dict(left=a,right=b,high=A,low=B,rank_excess=A-B-1,
                              root_reach=a<g,remaining_violations=len(bad)))
            j-=g
            if not bad:stop=True;break
    assert stop and all(Y[i]<Y[i+s] for s in held for i in range(n-s))
    Y=tuple(Y);X=tuple(X)
    out,w,c,b=complete_pass(x,g);target,wy,cy,bb=complete_pass(Y,g)
    partial,wx,cx,_=complete_pass(X,g)
    assert target==z and partial==out and bb==b
    assert wy==wx==w-k and cy==cx==c-k+rho
    D=distance(out,z)
    assert distance(X,Y)==D
    baseline=alpha*w+beta*c+lam*D
    candidate=alpha*wy+beta*cy+lam*distance(x,Y)
    selected_bound=2*lam*E+(lam-alpha-beta)*k+beta*rho
    gap=candidate-baseline
    Qx=sum((v-i)**2 for i,v in enumerate(x));Qu=sum((v-i)**2 for i,v in enumerate(out))
    Qpartial=sum((v-i)**2 for i,v in enumerate(X))
    H=(Qx-Qu)//(2*g)-w;remaining_H=(Qpartial-Qu)//(2*g)-wx
    R=w+b-c
    coarse=2*lam*H+(lam-alpha-beta)*w+beta*R
    refund=2*lam*remaining_H+(lam-alpha-beta)*(w-k)+beta*(R-rho)
    assert H==E+remaining_H and 0<=rho<=R
    assert 0<=gap<=selected_bound<=coarse and coarse-selected_bound==refund
    return dict(status='PROVED_STOPPED_REPAIR_UPPER',candidate_value=candidate,
                baseline=baseline,candidate_correction=gap,selective_upper=selected_bound,
                coarse_510_upper=coarse,unused_stock_refund=refund,reference=Y,
                source_partial=X,reference_moves=wy,reference_comparisons=cy,
                selected_moves=k,selected_rank_excess=E,selected_record_drop=rho,
                remaining_rank_excess=remaining_H,initial_rank_excess=H,
                initial_nonroot_records=R,initial_violations=initial_bad,
                incident_edge_tests=tests,comparisons_processed=work,trace=trace,
                source_holds=all(x[i]<x[i+s] for s in held for i in range(n-s)),
                scope='feasible certified upper, not exact optimum; partial states are conceptual exchange checkpoints')


def payload_family(m):
    if not isinstance(m,int) or m<1:raise ValueError('positive payload row count required')
    payload=tuple(r*m+u for u in range(m) for r in range(3))
    post=complete_pass(payload,2)[0]
    x=(0,3,2,1)+tuple(4+a for a in payload)
    z=(1,0,2,3)+tuple(4+a for a in post)
    return x,z
