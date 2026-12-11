"""Exact finite-boundary deficits and pumpable ordinary rank-path witnesses.

No writes. Input is an exact430 retained-rank graph and certified move
cycle price. Standard nonnegative reduced-cost shortest paths, not a
generic Shellsort complexity bound. Resource limits return UNKNOWN
without deficit/witness values. Boundary deficits are never dropped.
"""
from fractions import Fraction as F
from heapq import heappush,heappop


def _validate(graph,certificate):
    if graph.get('status')!='exact' or certificate.get('status')!='exact':raise ValueError('Exact graph and move-price certificate required')
    if graph.get('objective','moves')!='moves':raise ValueError('This interface requires translation-invariant MOVES graph, not capped comparison boundary graph')
    states=graph['states'];edges=graph['edges'];q=graph['q'];V=len(states)
    H=tuple(certificate['potentialScaled']);den=certificate['denominator'];num=certificate['numerator']
    if len(H)!=V or type(den) is not int or den<=0:raise ValueError('Exact scaled all-edge potential required')
    if F(num,den)!=F(certificate['mean']):raise ValueError('Cycle price fields disagree')
    reduced=[]
    for u,v,r,w in edges:
        cost=num+H[v]-H[u]-den*w
        if cost<0:raise ValueError('Potential violates a REAL graph edge')
        if (sum(states[v])-sum(states[u])-1)%q:raise ValueError('Graph lacks actual rank-count phase consistency')
        reduced.append(cost)
    cycle=tuple(certificate['cycleEdges'])
    if not cycle or any(not 0<=e<len(edges) for e in cycle):raise ValueError('Actual tight cycle required')
    if any(edges[cycle[i]][1]!=edges[cycle[(i+1)%len(cycle)]][0] for i in range(len(cycle))):raise ValueError('Cycle is not a closed real edge walk')
    if any(reduced[e]!=0 for e in cycle) or len(cycle)%q:raise ValueError('Cycle must be tight with legal q-phase')
    return H,num,den,tuple(reduced),cycle


def rank_path_ordinary_input(graph,path_edges,*,max_length=100000):
    path=tuple(path_edges);N=len(path)
    if graph.get('status')!='exact':raise ValueError('Exact original rank graph required')
    if type(max_length) is not int or max_length<0:raise ValueError('Nonnegative output length limit required')
    if N>max_length:return dict(status='UNKNOWN',reason='explicit ordinary input length limit')
    q=graph['q'];counts=[0]*q;values=[None]*N;vertex=graph['start'];fee=0
    for rank,ei in enumerate(path):
        if type(ei) is not int or not 0<=ei<len(graph['edges']):raise ValueError('Real edge index required')
        u,v,r,w=graph['edges'][ei]
        if u!=vertex:raise ValueError('Path must start at zero and be consecutive')
        site=r+q*counts[r]
        if not 0<=site<N or values[site] is not None:raise ValueError('Path does not close at actual finite capacity')
        assert tuple(c-min(counts) for c in counts)==graph['states'][u]
        values[site]=rank;counts[r]+=1;vertex=v;fee+=w
    if vertex!=graph['terminalByLengthResidue'][N%q] or any(v is None for v in values):
        raise ValueError('Actual finite terminal endpoint required')
    return dict(status='exact_ordinary_input',values=tuple(values),actualWholeWordMoves=fee,length=N,
                scope='ONE ordinary retained input from a REAL zero-to-finite-terminal rank path. Not a new independent stage source')


def finite_boundary_deficits(graph,certificate,*,max_product_states=1000000,max_product_edges=5000000):
    H,num,den,reduced,cycle=_validate(graph,certificate)
    if any(type(v) is not int or v<0 for v in (max_product_states,max_product_edges)):raise ValueError('Nonnegative graph limits required')
    V=len(graph['states']);q=graph['q']
    if 2*V>max_product_states or 2*len(graph['edges'])>max_product_edges:
        return dict(status='UNKNOWN',reason='explicit nonempty-path product limit')
    adj=[[] for _ in range(V)]
    for ei,(u,v,r,w) in enumerate(graph['edges']):adj[u].append((v,ei,reduced[ei]))
    start=graph['start'];dist={(start,False):(0,0)};parent={};heap=[(0,0,start,False)]
    while heap:
        cost,length,u,used=heappop(heap);key=(u,used)
        if dist.get(key)!=(cost,length):continue
        for v,ei,w in adj[u]:
            dest=(v,True);candidate=(cost+w,length+1)
            if dest not in dist or candidate<dist[dest]:
                dist[dest]=candidate;parent[dest]=(key,ei);heappush(heap,(*candidate,v,True))
    def recover(key):
        path=[]
        while key!=(start,False):key,ei=parent[key];path.append(ei)
        return tuple(reversed(path))
    rows=[]
    for r,t in enumerate(graph['terminalByLengthResidue']):
        key=(t,True);cost,length=dist[key];delta=F(cost-H[t]+H[start],den);path=recover(key)
        assert delta>=0 and len(path)==length and length%q==r
        fee=sum(graph['edges'][e][3] for e in path)
        assert delta==F(num*length,den)-fee
        rows.append(dict(lengthResidue=r,deficit=delta,witnessLength=length,witnessMoves=fee,
                         witnessEdges=path,reducedPathCost=cost))
    minimum=min(row['deficit'] for row in rows)
    return dict(status='exact_ALLN_boundary_deficits',price=F(num,den),deficits=tuple(rows),
                minimumPositiveLengthDeficit=minimum,finiteDensityAttained=(minimum==0),
                nonemptyDistanceScaled=tuple(dist[v,True][0] for v in range(V)),
                shortestNonemptyPathLength=tuple(dist[v,True][1] for v in range(V)),
                scope='For EVERY N>=1: B_Q(N)<=rho*N-delta_(N mod q); delta_r is exact minimum over ALL positive lengths in that residue, with ordinary witness. No fixed finite window may omit it')


def pumpable_boundary_witnesses(graph,certificate,*,max_product_states=1000000,max_product_edges=5000000):
    H,num,den,reduced,cycle=_validate(graph,certificate)
    if any(type(v) is not int or v<0 for v in (max_product_states,max_product_edges)):raise ValueError('Nonnegative graph limits required')
    V=len(graph['states']);p=len(cycle);q=graph['q'];E=len(graph['edges'])
    if 4*V*p>max_product_states or 4*E*p>max_product_edges:
        return dict(status='UNKNOWN',reason='explicit cycle-phase/visited product limit')
    adj=[[] for _ in range(V)]
    for ei,(u,v,r,w) in enumerate(graph['edges']):adj[u].append((v,ei,reduced[ei]))
    critical={graph['edges'][ei][0] for ei in cycle};start=graph['start']
    root=(start,0,False,start in critical);dist={root:(0,0)};parent={};heap=[(0,0,*root)]
    while heap:
        cost,length,u,phase,used,seen=heappop(heap);key=(u,phase,used,seen)
        if dist.get(key)!=(cost,length):continue
        for v,ei,w in adj[u]:
            dest=(v,(phase+1)%p,True,seen or v in critical);candidate=(cost+w,length+1)
            if dest not in dist or candidate<dist[dest]:
                dist[dest]=candidate;parent[dest]=(key,ei);heappush(heap,(*candidate,*dest))
    def recover(key):
        path=[]
        while key!=root:key,ei=parent[key];path.append(ei)
        return tuple(reversed(path))
    rows=[]
    for phase in range(p):
        t=graph['terminalByLengthResidue'][phase%q];key=(t,phase,True,True)
        cost,length=dist[key];path=recover(key);delta=F(cost-H[t]+H[start],den)
        vertices=[start]+[graph['edges'][e][1] for e in path]
        insertion=next(i for i,v in enumerate(vertices) if v in critical);vertex=vertices[insertion]
        rotation=next(i for i,ei in enumerate(cycle) if graph['edges'][ei][0]==vertex)
        rotated=cycle[rotation:]+cycle[:rotation]
        assert length%p==phase and sum(reduced[e] for e in rotated)==0
        rows.append(dict(lengthPhase=phase,baseLength=length,deficit=delta,baseEdges=path,
                         cycleEdges=rotated,insertionEdgeIndex=insertion,
                         baseMoves=sum(graph['edges'][e][3] for e in path)))
    return dict(status='exact_pumpable_ordinary_sources',price=F(num,den),period=p,phases=tuple(rows),
                distanceLabels=tuple((*key,cost,length) for key,(cost,length) in sorted(dist.items())),
                scope='For N=baseLength+t*period,t>=0, insert REAL tight cycle to get ordinary input with W=rho*N-deficit. Completes actual finite endpoint, not raw infinite truncation')


def pumped_ordinary_source(graph,phase_certificate,repeats,*,max_length=100000):
    if type(repeats) is not int or repeats<0:raise ValueError('Nonnegative repeat count required')
    if type(max_length) is not int or max_length<0:raise ValueError('Nonnegative output limit required')
    base=tuple(phase_certificate['baseEdges']);cycle=tuple(phase_certificate['cycleEdges']);at=phase_certificate['insertionEdgeIndex']
    N=len(base)+repeats*len(cycle)
    if N>max_length:return dict(status='UNKNOWN',reason='explicit pumped input length limit')
    return rank_path_ordinary_input(graph,base[:at]+cycle*repeats+base[at:],max_length=max_length)


def cutoff6_two_pass_exact_maximum(N):
    """Exact ALL-N move maximum for retained all gaps>=6 and suffix(4,1).

    All-size certificate: 192-state dual/nonempty distance labels plus
    six real pumpable boundary paths. Not an empirical extrapolation.
    """
    if type(N) is not int or N<1:raise ValueError('Positive integer N required')
    delta=(F(1),F(11,6),F(2,3),F(5,2),F(4,3),F(13,6))
    value=F(11*N,6)-delta[N%6]
    if N==2:value=F(1)
    assert value.denominator==1
    return dict(status='exact_stated_retained_tail_ALLN',N=N,maximumMoves=int(value),
                leadingPrice=F(11,6),positiveLengthBoundaryDeficit=F(11*N,6)-value,
                scope='ALL ordinary inputs holding EVERY gap>=6, actual complete suffix(4,1). Price11/6 is attained by NO finite input density; not original unrestricted optimum')


def cutoff6_finite_window_density(window_limit):
    if type(window_limit) is not int or window_limit<1:raise ValueError('Positive finite window limit required')
    if window_limit<8:
        n=max(range(1,window_limit+1),key=lambda t:F(cutoff6_two_pass_exact_maximum(t)['maximumMoves'],t))
    else:n=6*((window_limit-2)//6)+2
    beta=F(cutoff6_two_pass_exact_maximum(n)['maximumMoves'],n)
    return dict(status='exact_finite_window_density',windowLimit=window_limit,witnessLength=n,
                maximumFiniteDensity=beta,missedLeadingPrice=F(11,6)-beta,
                scope='max_(1<=N<=windowLimit)B_(cutoff6,(4,1))(N)/N; strictly below11/6 for EVERY finite window. ALLwindow>=8 gap=2/(3largestN_2mod6)')
