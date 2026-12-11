"""Exact shared-WORD matching-difference innovations, no writes.

ONE marked rank on a fixed properly colored fixed-role graph. Exact
vector DP keeps every background batch. Exponential state growth;
limits return UNKNOWN with no fee/energy value. Martingale identity
is not a general linear budget or a Shellsort complexity certificate.
"""
from fractions import Fraction as F
from functools import lru_cache
from time import monotonic


class _Limit(Exception):pass


def shared_word_innovation(left_count,right_count,edges,code,*,max_states=50000,
                           max_edges=256,timeout_seconds=15):
    """Mean final signed edge difference and exact dynamic energy.

    edges=(physicalLeft,physicalRight,color), all right sites offsetP.
    code0 LOW,1 unique marker,2 HIGH. D=M_lower-M_upper.
    Current ternary min/max history determines future GLOBAL active
    colors; processed colors are permanently inert (392). No marker-
    only resampling or independent protocols. Signed vector u is
    expected FUTURE D, not its absolute directional recourse.
    """
    P=left_count;Q=right_count
    if any(type(n) is not int or n<1 for n in (P,Q)):raise ValueError('Positive side sizes required')
    E=tuple(tuple(e) for e in edges);x=tuple(code);N=P+Q
    if len(x)!=N or x.count(1)!=1 or any(v not in (0,1,2) for v in x):
        raise ValueError('One ternary marker on all physical sites required')
    if any(len(e)!=3 or any(type(v) is not int for v in e) or not 0<=e[0]<P or not P<=e[1]<N for e in E):
        raise ValueError('Proper physical bipartite edges with integer colors required')
    if len({e[:2] for e in E})!=len(E):raise ValueError('Physical edges must be distinct')
    colors={}
    for index,(i,j,c) in enumerate(E):colors.setdefault(c,[]).append(index)
    for batch in colors.values():
        sites=[v for k in batch for v in E[k][:2]]
        if len(set(sites))!=len(sites):raise ValueError('Each color must be a physical matching')
    if any(type(v) is not int or v<0 for v in (max_states,max_edges)) or timeout_seconds<=0:
        raise ValueError('Nonnegative finite resource limits required')
    if len(E)>max_edges:return dict(status='UNKNOWN',reason='edge vector limit')
    start=monotonic();states=transitions=0;dim=len(E)
    batches=tuple(colors.values())
    @lru_cache(None)
    def solve(state):
        nonlocal states,transitions
        states+=1
        if states>max_states or monotonic()-start>timeout_seconds:raise _Limit()
        events=[];pool=sum(v>0 for v in state[:P])+sum(v<2 for v in state[P:])
        for batch in batches:
            if not any(state[E[k][0]]>state[E[k][1]] for k in batch):continue
            nxt=list(state);delta=[F(0)]*dim
            for k in batch:
                i,j,_=E[k];a,b=state[i],state[j]
                if a>b:
                    if (a,b)==(1,0):delta[k]=F(1)
                    elif (a,b)==(2,1):delta[k]=F(-1)
                    else:assert (a,b)==(2,0) # BOTH genuine background
                    nxt[i],nxt[j]=b,a
            assert nxt.count(1)==1
            after=sum(v>0 for v in nxt[:P])+sum(v<2 for v in nxt[P:])
            assert after<pool
            child=solve(tuple(nxt));events.append((tuple(delta),child));transitions+=1
        if not events:return ((F(0),)*dim,F(0),F(0),F(0),F(0),F(0))
        count=len(events)
        u=tuple(sum((delta[k]+child[0][k] for delta,child in events),F(0))/count for k in range(dim))
        gamma=sum((sum(((delta[k]+child[0][k]-u[k])**2 for k in range(dim)),F(0)) for delta,child in events),F(0))/count
        alpha=sum((sum(d>0 for d in delta)+child[1] for delta,child in events),F(0))/count
        beta=sum((sum(d<0 for d in delta)+child[2] for delta,child in events),F(0))/count
        variance=gamma+sum((child[3] for delta,child in events),F(0))/count
        norm=sum((v*v for v in u),F(0))
        assert alpha+beta==norm+variance
        return (u,alpha,beta,variance,gamma,norm)
    try:
        u,alpha,beta,V,gamma,norm=solve(x)
    except _Limit:
        return dict(status='UNKNOWN',reason='explicit state/time limit',states=states,transitions=transitions)
    return dict(status='exact',meanSignedFutureDifference=u,largerCredit=alpha,smallerCredit=beta,
                centeredCredit=(alpha+beta)/2,meanVectorSquaredNorm=norm,
                accumulatedInnovationEnergy=V,firstGlobalActiveInnovation=gamma,
                states=states,transitions=transitions,
                scope='ONE actual ternary state; identity 2r=||meanD||^2+expected cumulative shared-word innovations; no ALL-input linear bound')


def complete_edge_future_mean(P,Q,code):
    """Closed signed future means on a complete graph with UNIQUE colors.

    Lower/upper current unmatched pools are complete; each edge has
    future matching probability1/max(sourceCount,sinkCount). This
    does not replace the COMMON-word coupling by independent matchings.
    """
    x=tuple(code)
    if len(x)!=P+Q or x.count(1)!=1:raise ValueError('One marked complete-graph state required')
    a=[i for i in range(P) if x[i]>0];b=[j for j in range(P,P+Q) if x[j]==0]
    aa=[i for i in range(P) if x[i]==2];bb=[j for j in range(P,P+Q) if x[j]<2]
    lower=max(len(a),len(b));upper=max(len(aa),len(bb));u=[]
    for i in range(P):
        for j in range(P,P+Q):
            lp=F(1,lower) if i in a and j in b else F(0)
            up=F(1,upper) if i in aa and j in bb else F(0)
            u.append(lp-up)
    return tuple(u)


def balanced_complete_innovation_law(k,role):
    if type(k) is not int or k<1 or role not in ('L','R'):raise ValueError('k>=1 and roleL/R required')
    harmonic=sum((F(1,j) for j in range(1,k+1)),F(0))
    if role=='L':
        norm=F(1,k);gamma=F(0) if k==1 else F(k+1,k*k)
    else:
        norm=F(1,k+1);gamma=F(1,2) if k==1 else F(1,k)
    return dict(role=role,k=k,centeredCredit=harmonic/2,meanVectorSquaredNorm=norm,
                firstEventInnovation=gamma,accumulatedInnovationEnergy=harmonic-norm,
                premise='Unique-edge-color actual complete pools: L_k lower(k,k)/upper(k-1,k), R_k lower(k,k)/upper(k,k+1)',
                scope='Structured all-k calibration only, not general proper-color input bound')
