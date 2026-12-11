"""Turn a real retained-rank cycle into an explicit affine spatial source.

No writes. Supports every closed legal edge walk in430's fixed graph,
not only one-turn cycles. An independently priced periodic pass is
provided for arbitrary moving residue maps. Not a global optimum solver.
"""
from math import gcd


def cycle_spatial_source(graph,cycle_edges):
    if graph.get('status')!='exact':
        raise ValueError('An exact retained graph is required')
    eis=tuple(cycle_edges)
    if not eis or any(type(i) is not int or not 0<=i<len(graph['edges']) for i in eis):
        raise ValueError('Require a nonempty sequence of legal edge indices')
    es=[graph['edges'][i] for i in eis];q=graph['q'];p=len(es)
    if any(es[i][1]!=es[(i+1)%p][0] for i in range(p)):
        raise ValueError('Edges must form one consecutive closed walk')
    if p%q:raise ValueError('Closed rank cycle length must be divisible by q')
    h=p//q;a=graph['states'][es[0][0]];used=[0]*q;window=[None]*p
    counts=list(a)
    for k,(u,v,r,w) in enumerate(es):
        norm=tuple(t-min(counts) for t in counts)
        assert norm==graph['states'][u]
        site=r+q*(a[r]+used[r]);used[r]+=1;counts[r]+=1
        t,s=divmod(site,p)
        assert window[s] is None
        window[s]=k-t*p
        assert tuple(t-min(counts) for t in counts)==graph['states'][v]
    assert used==[h]*q and counts==[z+h for z in a]
    assert all(v is not None for v in window)
    assert len({v%p for v in window})==p
    mean=sum(window[i]-i for i in range(p))
    assert mean%p==0
    center=mean//p;window=[v-center for v in window]
    assert center==-sum(a)
    assert sum(window)==p*(p-1)//2
    primitive=p
    for d in range(1,p+1):
        if p%d:continue
        if all(window[(i+d)%p]+p*((i+d)//p)==window[i]+d for i in range(p)):
            primitive=d;break
    short=window[:primitive]
    assert len({v%primitive for v in short})==primitive
    assert sum(short)==primitive*(primitive-1)//2
    for g in graph['generators']:
        assert all(window[(i+g)%p]+p*((i+g)//p)>window[i] for i in range(p))
    return dict(period=p,primitivePeriod=primitive,window=window,
                primitiveWindow=short,oldModulus=q,cycleLength=p,
                cycleColors=[e[2] for e in es],cycleFee=sum(e[3] for e in es),
                originalStartCounts=a,displacementBound=max(abs(window[i]-i) for i in range(p)),
                scope='Explicit affine source X[i+p]=X[i]+p for one actual rank cycle')


def periodic_complete_pass(window,gap):
    """Exact one-period move count and moving affine output window.

    Uses the classical affine inversion formula already used332/341.
    Keeps arbitrary numerical residue permutations; not common shifts.
    """
    x=tuple(window);p=len(x)
    if p<1 or any(type(v) is not int for v in x):
        raise ValueError('A nonempty integer window is required')
    if type(gap) is not int or gap<1:
        raise ValueError('Gap must be a positive integer')
    if len({v%p for v in x})!=p:
        raise ValueError('Window must define an affine bijection')
    v=[x[i]-i for i in range(p)];d=gcd(p,gap);L=p//d;T=L*gap
    out=[None]*p;W=0
    for root in range(d):
        colors=[(root+j*gap)%p for j in range(L)]
        lifts=[v[r]+j*gap for j,r in enumerate(colors)]
        W+=sum(abs((lifts[j]-lifts[i])//T) for i in range(L) for j in range(i+1,L))
        residues=sorted(z%T for z in lifts)
        assert len(set(residues))==L
        mass=sum(lifts)-sum(residues);assert mass%T==0
        shift,rotation=divmod(mass//T,L)
        keys=residues[rotation:]+[z+T for z in residues[:rotation]]
        for j,r in enumerate(colors):out[r]=r+keys[j]+shift*T-j*gap
    assert len({z%p for z in out})==p and sum(out)==sum(x)
    assert all(out[(i+gap)%p]+p*((i+gap)//p)>out[i] for i in range(p))
    return tuple(out),W


def periodic_word(window,word):
    a=tuple(window);stages=[];W=0
    for g in word:
        a,w=periodic_complete_pass(a,g);W+=w
        stages.append(dict(gap=g,movesPerPeriod=w,outputWindow=a))
    return dict(totalMovesPerPeriod=W,outputWindow=a,stages=stages)


def finite_restriction(window,N):
    if type(N) is not int or N<0:raise ValueError('N must be nonnegative')
    p=len(window)
    if not p:raise ValueError('Window must be nonempty')
    raw=[window[i%p]+p*(i//p) for i in range(N)]
    rank={v:i for i,v in enumerate(sorted(raw))}
    assert len(rank)==N
    return tuple(rank[v] for v in raw)


def finite_cycle_rank_source(source,N,*,max_length=100000):
    """430's real prefix/cycles/ascending holes, in the explicit window.

    For N>=q*max(startCounts), differs from the raw spatial restriction
    ONLY by permutations of bounded bottom/top rank intervals.
    """
    if type(N) is not int or N<0:raise ValueError('Length must be nonnegative')
    q=source['oldModulus'];a=source['originalStartCounts'];p=source['cycleLength']
    T=max(a);A=sum(a)
    if N<q*T:return dict(status='UNKNOWN',reason='N below complete initial ideal window')
    if N>max_length:return dict(status='UNKNOWN',reason='explicit finite input length limit')
    repeats=(N-q*T)//p
    out=[None]*N;counts=list(a);key=0
    for i in sorted(r+q*j for r in range(q) for j in range(a[r])):
        out[i]=key;key+=1
    for _ in range(repeats):
        for r in source['cycleColors']:
            site=r+q*counts[r]
            assert site<N and out[site] is None
            out[site]=key;key+=1;counts[r]+=1
    middleEnd=key
    for i in range(N):
        if out[i] is None:out[i]=key;key+=1
    assert key==N
    small=A;large=N-middleEnd
    return dict(status='exact',input=tuple(out),cycleRepeats=repeats,
                lowBoundaryRanks=small,highBoundaryRanks=large,
                middleRankInterval=(A,middleEnd),
                adjacentLabelDistanceBound=small*(small-1)//2+large*(large-1)//2)
