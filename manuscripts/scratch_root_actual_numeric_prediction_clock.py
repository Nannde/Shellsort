"""Exact SAME-input numeric future prediction, proper-color fixed-role graph.

No writes. Exponential diagnostic oracle, not a general linear budget.
All ranks/background numeric swaps retained in ONE shared-word recursion.
Limits return UNKNOWN without energy or cost fields.
"""
from fractions import Fraction as F
from functools import lru_cache
from time import monotonic


class _Limit(Exception):pass


def actual_numeric_prediction_clock(values,left_count,edges,*,max_states=5000,
                                    max_coordinates=8192,timeout_seconds=15):
    x=tuple(values);P=left_count;N=len(x);E=tuple(tuple(e) for e in edges)
    if type(P) is not int or not 0<P<N or any(type(v) is not int for v in x) or len(set(x))!=N:
        raise ValueError('Distinct integer numeric keys on two nonempty fixed sides required')
    if any(len(e)!=3 or any(type(v) is not int for v in e) or not 0<=e[0]<P<=e[1]<N for e in E):
        raise ValueError('Physical integer bipartite colored edges required')
    if len({(i,j) for i,j,c in E})!=len(E):raise ValueError('Distinct physical edges required')
    batches={}
    for k,(i,j,c) in enumerate(E):batches.setdefault(c,[]).append(k)
    for batch in batches.values():
        sites=[v for k in batch for v in E[k][:2]]
        if len(sites)!=len(set(sites)):raise ValueError('Each color must be a physical matching')
    if any(type(v) is not int or v<0 for v in (max_states,max_coordinates)) or timeout_seconds<=0:
        raise ValueError('Nonnegative finite limits required')
    dim=N*len(E)
    if dim>max_coordinates:return dict(status='UNKNOWN',reason='joint rank-edge coordinate limit')
    ranks={v:k for k,v in enumerate(sorted(x))};x=tuple(ranks[v] for v in x)
    start=monotonic();states=transitions=0
    def component_count(a):
        adj={}
        for i,j,c in E:
            if a[i]>a[j]:adj.setdefault(i,set()).add(j);adj.setdefault(j,set()).add(i)
        seen=set();count=0
        for v in adj:
            if v in seen:continue
            count+=1;seen.add(v);todo=[v]
            while todo:
                for u in adj[todo.pop()]-seen:seen.add(u);todo.append(u)
        return count
    @lru_cache(None)
    def solve(a):
        nonlocal states,transitions
        states+=1
        if states>max_states or monotonic()-start>timeout_seconds:raise _Limit()
        c=component_count(a);events=[]
        for batch in batches.values():
            if not any(a[E[k][0]]>a[E[k][1]] for k in batch):continue
            nxt=list(a);delta=[F(0)]*dim;fee=0
            for k in batch:
                i,j,_=E[k];hi,lo=a[i],a[j]
                if hi>lo:
                    delta[hi*len(E)+k]=F(1);delta[lo*len(E)+k]=F(-1)
                    nxt[i],nxt[j]=lo,hi;fee+=1
            assert sum(nxt[:P])<sum(a[:P])
            child=solve(tuple(nxt));transitions+=1
            clock=fee+child[6]-c
            assert clock>=0
            events.append((tuple(delta),fee,child,clock))
        if not events:return ((F(0),)*dim,F(0),F(0),F(0),F(0),F(0),0,F(0),F(0))
        count=len(events)
        u=tuple(sum((d[k]+ch[0][k] for d,fee,ch,clock in events),F(0))/count for k in range(dim))
        S=sum((v*v for v in u),F(0));defect=S-2*c
        gamma=sum((sum(((d[k]+ch[0][k]-u[k])**2 for k in range(dim)),F(0)) for d,fee,ch,clock in events),F(0))/count
        W=sum((fee+ch[1] for d,fee,ch,clock in events),F(0))/count
        V=gamma+sum((ch[2] for d,fee,ch,clock in events),F(0))/count
        componentclock=sum((clock for d,fee,ch,clock in events),F(0))/count
        defectdrift=sum((ch[5] for d,fee,ch,clock in events),F(0))/count-defect
        assert 2*W==S+V and gamma==2*componentclock+defectdrift
        return u,W,V,gamma,S,defect,c,componentclock,defectdrift
    try:u,W,V,gamma,S,defect,c,clock,drift=solve(x)
    except _Limit:return dict(status='UNKNOWN',reason='explicit state/time limit',states=states,transitions=transitions)
    return dict(status='exact',meanSignedFutureRankEdgeMatrix=tuple(tuple(u[a*len(E):(a+1)*len(E)]) for a in range(N)),
                actualExpectedMoves=W,rootMeanSquaredTrace=S,jointSharedWordInnovationEnergy=V,
                firstGlobalActiveInnovation=gamma,activeComponentCount=c,componentDefect=defect,
                expectedFirstComponentClock=clock,expectedFirstDefectDrift=drift,
                states=states,transitions=transitions,
                scope='ONE numeric input, uniform GLOBAL color permutation; arbitrary properly colored fixed-role graph. Exponential exact identity, NOT an ALL-input cost upper; scans separately paid')


def connected_two_color_path_calibration(H):
    """All-H actual FULL macro family, other H-2 colors genuinely inert."""
    if type(H) is not int or H<1:raise ValueError('Positive H required')
    return dict(H=H,activeComponents=1,rootMeanSquaredTrace=F(3*H+1,2),
                actualExpectedMoves=F(3*H-1,2),jointSharedWordInnovationEnergy=F(3*(H-1),2),
                componentDefect=F(3*(H-1),2),
                premise='FULL macro H..2H-1 on rank-standardization of L_i=2i+3,R_j=2j; only offsets0,1 active; H1 sole gap')
