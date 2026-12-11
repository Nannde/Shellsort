"""Bounded exact normalized rank automata for a cofinite retained image.

No file writes. Positive fixed gaps only. A resource limit returns UNKNOWN
without a price/value. Cyclic prices have exact dual and real cycle checks.
The theorem includes finite endpoint phases; a limiting price alone is NOT
an all-N or growing-parameter complexity estimate for Shellsort.
"""
from collections import deque
from fractions import Fraction
from heapq import heappush, heappop
from math import gcd


class Limit(Exception):
    pass


def _apery(gens):
    q=min(gens); dist=[None]*q; dist[0]=0; heap=[(0,0)]
    while heap:
        d,r=heappop(heap)
        if dist[r]!=d: continue
        for g in gens:
            s=(r+g)%q; z=d+g
            if dist[s] is None or z<dist[s]:
                dist[s]=z; heappush(heap,(z,s))
    assert all(v is not None for v in dist)
    return dist


def _ideal(a, gens):
    q=len(a)
    return all(a[(r+g)%q] <= a[r]+(r+g)//q
               for r in range(q) for g in gens)


def _edge_fee(a, r, word, shift=0):
    """Independent MR2/3 numeric binary-set trajectory, finite high tail.

    Returns smaller-endpoint moves and comparisons. A shift adds exactly
    shift full q-rows of smaller keys; moves do not depend on shift.
    """
    q=len(a)
    B={s+q*j for s in range(q) for j in range(a[s]+shift)}
    z=r+q*(a[r]+shift); W=C=0
    for g in word:
        before=sum(u<z and (z-u)%g==0 for u in B)
        w=z//g-before; W+=w; C+=w+int(before>0)
        groups={}
        for u in B:
            s=u%g; groups[s]=groups.get(s,0)+1
        count=groups.get(z%g,0)
        znew=z%g+g*count
        B={s+g*j for s,c in groups.items() for j in range(c)}
        assert znew not in B
        z=znew
    return W,C


def build_anchored_rank_transfer(generators, word, *, max_chains=16,
                                 max_states=1000, max_window=4096,
                                 max_edge_work=3000000):
    gens=tuple(sorted(set(generators))); word=tuple(word)
    if not gens or any(type(v) is not int or v<=0 for v in gens+word):
        raise ValueError('Retained generators and word require positive integers')
    if any(type(v) is not int or v<0 for v in
           (max_chains,max_states,max_window,max_edge_work)):
        raise ValueError('Limits require nonnegative integers')
    d=0
    for g in gens: d=gcd(d,g)
    if d!=1:
        raise ValueError('Finite normalized theorem requires gcd(generators)=1')
    q=min(gens)
    unknown=lambda why:dict(status='UNKNOWN',reason=why)
    if q>max_chains: return unknown('chain limit')
    ws=_apery(gens); H=(max(ws)+q-1)//q
    window=q*(H+1)
    if window>max_window: return unknown('finite frontier window limit')
    zero=(0,)*q; states=[zero]; index={zero:0}; pending=deque([zero]); edges=[]
    work=0
    if max_states<1: return unknown('state limit')
    try:
        while pending:
            a=pending.popleft(); u=index[a]
            for r in range(q):
                raw=list(a); raw[r]+=1
                if not _ideal(raw,gens): continue
                delta=min(raw); b=tuple(v-delta for v in raw)
                assert min(b)==0 and max(b)<=H
                if b not in index:
                    if len(states)>=max_states: raise Limit('state limit')
                    index[b]=len(states); states.append(b); pending.append(b)
                work+=max(1,len(word))*window
                if work>max_edge_work: raise Limit('edge trajectory work limit')
                W,_=_edge_fee(a,r,word)
                edges.append((u,index[b],r,W))
    except Limit as ex:
        return unknown(str(ex))
    terminals=[]
    for r in range(q):
        a=tuple(int(i<r) for i in range(q))
        assert a in index
        terminals.append(index[a])
    return dict(status='exact',q=q,generators=gens,word=word,apery=ws,
                heightBound=H,frontierWindow=window,states=states,edges=edges,
                start=0,terminalByLengthResidue=terminals,
                scope='ONE fixed retained class and entire fixed suffix, same-input rank paths')


def certify_cycle_price(graph, *, max_cycle_work=5000000, max_cells=1500000):
    if graph.get('status')!='exact': return dict(status='UNKNOWN',reason='graph unavailable')
    V=len(graph['states']); edges=graph['edges']; E=len(edges)
    if V*E>max_cycle_work or V*(V+1)>max_cells:
        return dict(status='UNKNOWN',reason='cycle price resource limit')
    # Karp candidate, subsequently certified independently by a feasible
    # exact reduced-weight potential AND an equality cycle.
    dp=[[0]*V]
    for _ in range(V):
        prev=dp[-1]; nxt=[None]*V
        for u,v,r,w in edges:
            z=prev[u]+w
            if nxt[v] is None or z>nxt[v]: nxt[v]=z
        assert all(v is not None for v in nxt)
        dp.append(nxt)
    rho=max(min(Fraction(dp[V][v]-dp[k][v],V-k) for k in range(V))
            for v in range(V))
    den=rho.denominator; num=rho.numerator
    H=[0]*V
    for _ in range(V-1):
        nxt=H.copy()
        for u,v,r,w in edges:
            nxt[v]=max(nxt[v],H[u]+den*w-num)
        if nxt==H: break
        H=nxt
    assert all(den*w<=num+H[v]-H[u] for u,v,r,w in edges)
    adj=[[] for _ in range(V)]
    for ei,(u,v,r,w) in enumerate(edges):
        if den*w==num+H[v]-H[u]: adj[u].append((v,ei))
    # Iterative DFS extracts one tight directed cycle; this verifies that
    # the dual price is attained rather than merely an upper bound.
    color=[0]*V; parent=[None]*V; cycle=None
    for root in range(V):
        if color[root]: continue
        color[root]=1; stack=[(root,0)]
        while stack and cycle is None:
            u,k=stack[-1]
            if k==len(adj[u]): color[u]=2; stack.pop(); continue
            stack[-1]=(u,k+1); v,ei=adj[u][k]
            if color[v]==0:
                color[v]=1; parent[v]=(u,ei); stack.append((v,0))
            elif color[v]==1:
                path=[]; z=u
                while z!=v:
                    pu,pe=parent[z]; path.append(pe); z=pu
                cycle=list(reversed(path))+[ei]
        if cycle is not None: break
    assert cycle is not None
    assert sum(edges[ei][3] for ei in cycle)*den==num*len(cycle)
    assert len(cycle)%graph['q']==0
    return dict(status='exact',mean=str(rho),numerator=num,denominator=den,
                potentialScaled=H,cycleEdges=cycle,
                cycleLength=len(cycle),cycleFee=sum(edges[ei][3] for ei in cycle),
                scope='Exact maximum normalized cycle price, certified by all-edge dual and an actual rank cycle')


def comparison_transfer(graph, *, max_states=10000, max_window=8192,
                        max_edge_work=5000000):
    """Exact finite comparison graph, including the initial record boundary.

    The capped common minimum is needed for comparisons: move fees alone
    are translation invariant, while early failed comparisons are not.
    """
    if graph.get('status')!='exact': return dict(status='UNKNOWN',reason='graph unavailable')
    q=graph['q']; word=graph['word']; K=(max(word,default=0)+q-1)//q
    V=len(graph['states'])
    if V*(K+1)>max_states:
        return dict(status='UNKNOWN',reason='comparison offset state limit')
    window=q*(K+graph['heightBound']+1)
    if window>max_window:
        return dict(status='UNKNOWN',reason='comparison frontier window limit')
    if len(graph['edges'])*K*max(1,len(word))*window>max_edge_work:
        return dict(status='UNKNOWN',reason='comparison edge work limit')
    states=[(v,c) for c in range(K+1) for v in range(V)]
    edges=[]
    for c in range(K+1):
        for u,v,r,w in graph['edges']:
            a=graph['states'][u]; raw=list(a); raw[r]+=1; delta=min(raw)
            dest=min(K,c+delta)
            if c<K:
                W,C=_edge_fee(a,r,word,c)
                assert W==w
            else:
                C=w+len(word)
            edges.append((c*V+u,dest*V+v,r,C))
    terminals=[[c*V+v for v in graph['terminalByLengthResidue']]
               for c in range(K+1)]
    return dict(status='exact',q=q,states=states,edges=edges,start=graph['start'],
                offsetCap=K,terminalByCappedMinimumAndResidue=terminals,
                objective='comparisons',scope='Exact finite comparisons with capped absolute-count boundary')


def finite_length_maximum(graph, N, *, max_operations=5000000):
    """Exact tropical power entry; UNKNOWN has no objective value.

    Word gaps>=N are no-op passes for moves. Fixed legal full schedules
    additionally require a completing suffix, normally a final gap1.
    """
    if type(N) is not int or N<0: raise ValueError('N must be nonnegative integer')
    if graph.get('status')!='exact': return dict(status='UNKNOWN',reason='graph unavailable')
    V=len(graph['states'])
    if (N.bit_length()+1)*V**3>max_operations:
        return dict(status='UNKNOWN',reason='tropical power operation limit')
    A=[[None]*V for _ in range(V)]
    for u,v,r,w in graph['edges']:
        if A[u][v] is None or w>A[u][v]: A[u][v]=w
    vec=[None]*V; vec[graph['start']]=0
    left=N
    while left:
        if left&1:
            nxt=[None]*V
            for u in range(V):
                if vec[u] is None: continue
                for v in range(V):
                    if A[u][v] is None: continue
                    z=vec[u]+A[u][v]
                    if nxt[v] is None or z>nxt[v]: nxt[v]=z
            vec=nxt
        left>>=1
        if not left: break
        B=[[None]*V for _ in range(V)]
        for u in range(V):
            for v in range(V):
                if A[u][v] is None: continue
                for z in range(V):
                    if A[v][z] is None: continue
                    fee=A[u][v]+A[v][z]
                    if B[u][z] is None or fee>B[u][z]: B[u][z]=fee
        A=B
    q=graph['q']
    if 'offsetCap' in graph:
        cap=min(N//q,graph['offsetCap'])
        terminal=graph['terminalByCappedMinimumAndResidue'][cap][N%q]
    else:
        terminal=graph['terminalByLengthResidue'][N%q]
    assert vec[terminal] is not None
    return dict(status='exact',N=N,value=vec[terminal],terminal=terminal,
                scope='Exact maximum '+graph.get('objective','moves')+' on ALL retained-sorted inputs of this finite length')
