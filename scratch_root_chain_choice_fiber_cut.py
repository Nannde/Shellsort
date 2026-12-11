"""Joint old-order repair by full-chain choices and a doubled min-cut.

Exact boolean model, exact 2^g optimum only under an explicit limit, and a
polynomial certified factor-two feasible chain-weight solution otherwise.
This optimizes a CHAIN-WEIGHT UPPER, not the unrestricted fiber objective.
"""
from collections import deque
from scratch_root_chain_fiber_grammar_envelope import validate,canonical_lift,complete_pass
from scratch_root_coherent_word_grammar_potential import distance


def instance(x,z,g,held=(),alpha=1,beta=0,distance_price=None):
    x=validate(x);z=validate(z);n=len(x);held=tuple(sorted(set(held)))
    if len(z)!=n or not isinstance(g,int) or g<1:raise ValueError('same size and positive gap required')
    if any(not isinstance(s,int) or s<1 for s in held):raise ValueError('positive integer old generators required')
    if any(not isinstance(a,int) or a<0 for a in (alpha,beta)) or alpha+beta==0:
        raise ValueError('nonnegative integer fee weights, positive sum required')
    lam=alpha+beta if distance_price is None else distance_price
    if not isinstance(lam,int) or lam<alpha+beta:raise ValueError('integer distance price >= alpha+beta required')
    if any(z[i]>z[i+s] for s in held+(g,) for i in range(n-s)):
        raise ValueError('target must hold ALL old orders and g')
    canonical=canonical_lift(x,z,g);k=min(g,n);chain_data=[];weights=[]
    for r in range(k):
        values=x[r::g];W=H=0;records=0;low=None
        for i,a in enumerate(values):
            if low is None or a<low:records+=1;low=a
            for b in values[i+1:]:
                if a>b:W+=1;H+=a-b-1
        R=records-1;weight=2*lam*H+(lam-alpha-beta)*W+beta*R
        chain_data.append(dict(W=W,H=H,R=R));weights.append(weight)
    forced=set();covers=set();implications=set();oldedges=0
    for s in held:
        for i in range(n-s):
            j=i+s;r=i%g;t=j%g;oldedges+=1
            if r==t:
                if canonical[i]>canonical[j]:forced.add(r)
                continue
            if canonical[i]>canonical[j]:covers.add(tuple(sorted((r,t))))
            if z[i]>canonical[j]:implications.add((r,t))
            if canonical[i]>z[j]:implications.add((t,r))
    return dict(x=x,z=z,g=g,held=held,alpha=alpha,beta=beta,lam=lam,
                canonical=canonical,weights=tuple(weights),chain_data=tuple(chain_data),
                forced=tuple(sorted(forced)),covers=tuple(sorted(covers)),
                implications=tuple(sorted(implications)),old_edges=oldedges)


def feasible_mask(p,mask):
    k=len(p['weights'])
    return (isinstance(mask,int) and 0<=mask<(1<<k)
            and all(mask>>r&1 for r in p['forced'])
            and all((mask>>r&1) or (mask>>t&1) for r,t in p['covers'])
            and all(not(mask>>r&1) or (mask>>t&1) for r,t in p['implications']))


def mask_weight(p,mask):
    return sum(w for r,w in enumerate(p['weights']) if mask>>r&1)


def evaluate(p,mask):
    if not feasible_mask(p,mask):raise ValueError('mask violates joint retained-order constraints')
    x=p['x'];z=p['z'];g=p['g'];n=len(x);a=p['alpha'];b=p['beta'];lam=p['lam']
    X=list(x);Y=list(p['canonical']);E=W=R=0
    for r,data in enumerate(p['chain_data']):
        if mask>>r&1:
            X[r::g]=sorted(X[r::g]);Y[r::g]=z[r::g]
            E+=data['H'];W+=data['W'];R+=data['R']
    X=tuple(X);Y=tuple(Y)
    u,w,c,B=complete_pass(x,g);target,wy,cy,_=complete_pass(Y,g)
    assert target==z and all(Y[i]<Y[i+s] for s in p['held'] for i in range(n-s))
    assert distance(X,Y)==distance(u,z)
    assert wy==w-W and cy==c-W+R
    baseline=a*w+b*c+lam*distance(u,z)
    value=a*wy+b*cy+lam*distance(x,Y);upper=mask_weight(p,mask)
    coarse=sum(p['weights'])
    assert 0<=value-baseline<=upper<=coarse
    return dict(status='PROVED_CHAIN_CHOICE_UPPER',mask=mask,reference=Y,
                candidate_value=value,baseline=baseline,candidate_correction=value-baseline,
                selected_weight=upper,coarse_weight=coarse,unused_chain_weight=coarse-upper,
                selected_moves=W,selected_rank_excess=E,selected_record_drop=R,
                reference_moves=wy,reference_comparisons=cy)


def exact_choice(p,max_chains=22):
    k=len(p['weights'])
    if k>max_chains:
        return dict(status='UNKNOWN',mask=None,value=None,reason='exact chain-choice enumeration limit exceeded')
    best=None;bestmask=None
    for mask in range(1<<k):
        if feasible_mask(p,mask):
            w=mask_weight(p,mask)
            if best is None or w<best:best=w;bestmask=mask
    assert bestmask is not None
    return dict(status='EXACT_CHAIN_WEIGHT_OPTIMUM',mask=bestmask,value=best)


def _cut(node_count,arcs,source,sink):
    """Edmonds-Karp, exact integer capacities, no recursive DFS limits."""
    adj=[[] for _ in range(node_count)]
    for u,v,cap in arcs:
        a=[v,cap,len(adj[v])];b=[u,0,len(adj[u])]
        adj[u].append(a);adj[v].append(b)
    flow=0
    while True:
        parent=[None]*node_count;parent[source]=(-1,-1);q=deque((source,))
        while q and parent[sink] is None:
            u=q.popleft()
            for j,e in enumerate(adj[u]):
                v,cap,_=e
                if cap and parent[v] is None:parent[v]=(u,j);q.append(v)
        if parent[sink] is None:break
        delta=None;v=sink
        while v!=source:
            u,j=parent[v];cap=adj[u][j][1];delta=cap if delta is None else min(delta,cap);v=u
        v=sink
        while v!=source:
            u,j=parent[v];e=adj[u][j];e[1]-=delta;adj[v][e[2]][1]+=delta;v=u
        flow+=delta
    reached={source};q=deque((source,))
    while q:
        u=q.popleft()
        for v,cap,_ in adj[u]:
            if cap and v not in reached:reached.add(v);q.append(v)
    return flow,reached


def doubled_cut_choice(p):
    """Certified chain-weight lower/upper interval and factor-two rounding.

    Each old-order clause is present in one joint cut network. The lower
    may be half-integral; expose numerator/denominator, never round upward.
    """
    k=len(p['weights']);source=2*k;sink=source+1;INF=2*sum(p['weights'])+1
    arcs=[]
    for r,w in enumerate(p['weights']):
        arcs.extend(((source,r,w),(k+r,sink,w)))
    for r in p['forced']:arcs.extend(((r,sink,INF),(source,k+r,INF)))
    for r,t in p['covers']:arcs.extend(((r,k+t,INF),(t,k+r,INF)))
    for r,t in p['implications']:arcs.extend(((t,r,INF),(k+r,k+t,INF)))
    flow,reached=_cut(2*k+2,arcs,source,sink)
    left=sum(1<<r for r in range(k) if r not in reached)
    right=sum(1<<r for r in range(k) if k+r in reached)
    mask=left|right
    assert feasible_mask(p,mask)
    weight=mask_weight(p,mask)
    assert weight<=flow and flow<=2*sum(p['weights'])
    assert sum(cap for u,v,cap in arcs if u in reached and v not in reached)==flow
    assert mask_weight(p,left)+mask_weight(p,right)==flow
    result=evaluate(p,mask)
    result.update(status='CERTIFIED_TWO_APPROX_CHAIN_WEIGHT_UPPER',
                  cut_value=flow,chain_optimum_lower_numerator=flow,
                  chain_optimum_lower_denominator=2,left_copy_mask=left,right_copy_mask=right,
                  two_copy_agreement=left==right,cut_nodes=2*k+2,cut_arcs=len(arcs),
                  scope='factor-two for chain-weight optimum, NOT factor-two for exact retained-fiber correction')
    return result


def delayed_conflict_family(m):
    """Old gap 6/new gap 4; expensive payload precedes a late local conflict."""
    if not isinstance(m,int) or m<1:raise ValueError('positive integer payload row count required')
    L=3*m+4
    a=tuple(r*m+u for u in range(m) for r in range(3))+tuple(range(3*m,L))
    b=tuple(range(3*m))+tuple(3*m+r for r in (0,3,2,1))
    az=complete_pass(a,2)[0]
    bz=tuple(range(3*m))+tuple(3*m+r for r in (1,0,2,3))
    x=tuple(v for i in range(L) for v in (a[i],L+b[i]))
    z=tuple(v for i in range(L) for v in (az[i],L+bz[i]))
    return x,z
