"""Exact current FULL-band active geometry certificates, no writes.

This does NOT certify a cost bound. Span barrier is checked explicitly;
support is the complete [m,2m) band. Sparse support must not be passed
as if its inverse graph obeyed the complete-band conclusion.
"""


def full_band_nested_elimination(values,m,*,left_roles=None,right_roles=None,
                                 max_pairs=2000000):
    x=tuple(values);N=len(x)
    if type(m) is not int or m<=0:raise ValueError('Positive integer band minimum required')
    if len(set(x))!=N:raise ValueError('Distinct keys required')
    if type(max_pairs) is not int or max_pairs<0:raise ValueError('Nonnegative pair limit required')
    if N*(N-1)//2>max_pairs:
        return dict(status='UNKNOWN',reason='pair verification limit')
    edges=[]
    for i in range(N):
        for j in range(i+1,N):
            if x[i]>x[j]:
                if j-i>=2*m:
                    return dict(status='NOT_APPLICABLE',reason='actual long-span inversion',pair=(i,j))
                if j-i>=m:edges.append((i,j))
    inferredL={i for i,j in edges};inferredR={j for i,j in edges}
    assert not inferredL.intersection(inferredR)
    if (left_roles is None)!=(right_roles is None):
        raise ValueError('Provide both fixed role sets or neither')
    L=inferredL if left_roles is None else set(left_roles)
    R=inferredR if right_roles is None else set(right_roles)
    if L.intersection(R) or not inferredL<=L or not inferredR<=R:
        raise ValueError('Disjoint fixed roles must contain every actual active endpoint')
    if not all(type(i) is int and 0<=i<N for i in L|R):
        raise ValueError('Role sites must be valid input positions')
    edge_set=set(edges);remaining=set(L);rows=[]
    for p in sorted(L,reverse=True):
        neighbors=sorted((r for r in R if (p,r) in edge_set),key=lambda r:x[r])
        chains=[]
        for r in neighbors:
            actual={l for l in remaining if (l,r) in edge_set}
            threshold={l for l in remaining if x[l]>x[r]}
            assert actual==threshold
            chains.append(actual)
        assert all(a>=b for a,b in zip(chains,chains[1:]))
        biclique=None
        if neighbors:
            r=neighbors[-1];A=chains[-1];B=set(neighbors)
            assert all((a,b) in edge_set for a in A for b in B)
            biclique=dict(left=sorted(A),right=sorted(B),bisimplicialEdge=(p,r))
        rows.append(dict(leftPivot=p,rightNeighborsByIncreasingKey=neighbors,
                         nestedLeftNeighborhoods=[sorted(a) for a in chains],
                         coveredBiclique=biclique))
        remaining.remove(p)
    return dict(status='exact',bandMinimum=m,positions=N,leftRoles=sorted(L),rightRoles=sorted(R),
                edges=edges,leftEliminationOrder=sorted(L,reverse=True),steps=rows,
                graphConclusion='Every induced subgraph has rightmost-left weakly simplicial vertex; no induced cycle of length >=6',
                scope='CURRENT actual FULL-band active inverse graph, not arbitrary sparse colored graph and not a move/comparison budget')


def sparse_record_induced_six_cycle(p,n):
    """Explicit412 witness on its actual selected support, p>=3.

    Returns ordinary E_n input and six actual active vertices. Full
    macro support adds the two genuine chord colors n+13,n+19.
    """
    if type(p) is not int or p<3:raise ValueError('At least three lacunary offsets required')
    if type(n) is not int or n<2*4**(p-1):raise ValueError('The412 regime n>=2*4**(p-1) is required')
    x=tuple(range(2*n-2,-1,-2))+tuple(range(2*n-1,0,-2))
    L=(0,3,15);R=tuple(n+r for r in (4,16,19));offsets={4**j for j in range(p)}
    selected=tuple((l,r) for l in L for r in R if r-l-n in offsets and x[l]>x[r])
    full=tuple((l,r) for l in L for r in R if n<=r-l<2*n and x[l]>x[r])
    assert len(selected)==6 and all(sum(l==a for a,b in selected)==2 for l in L)
    assert all(sum(r==b for a,b in selected)==2 for r in R)
    chords=tuple(e for e in full if e not in selected)
    assert chords==((0,n+19),(3,n+16))
    return dict(input=x,left=L,right=R,selectedEdges=selected,fullEdges=full,chords=chords,
                chordGaps=tuple(r-l for l,r in chords),
                scope='Selected412 support has an induced C6; both FULL-band chords are actually inverse, not inert fillers')


def forced_active_cycle_chord(values,m,cycle_edges):
    """One REAL full-band chord of a selected induced cycle, length>=6.

    Caller must establish inducedness in its selected-support graph.
    Different cycle witnesses may return the SAME chord; there is no
    additive debt/occupation budget in witness counts.
    """
    x=tuple(values);edges=set(map(tuple,cycle_edges))
    L={p for p,q in edges};R={q for p,q in edges}
    if len(L)<3 or len(L)!=len(R) or L.intersection(R) or len(edges)!=2*len(L):
        raise ValueError('One bipartite simple cycle of length>=6 required')
    if not all(0<=p<q<len(x) and m<=q-p<2*m and x[p]>x[q] for p,q in edges):
        raise ValueError('Cycle edges must be actual current band inversions')
    if not all(sum(p==l for p,q in edges)==2 for l in L) or not all(sum(q==r for p,q in edges)==2 for r in R):
        raise ValueError('Cycle must have degree2 at every vertex')
    seen={min(L)};todo=list(seen)
    while todo:
        v=todo.pop();neighbors={q for p,q in edges if p==v}|{p for p,q in edges if q==v}
        for u in neighbors-seen:seen.add(u);todo.append(u)
    if seen!=L|R:raise ValueError('Cycle must be connected')
    pivot=max(L);neighbors=[q for p,q in edges if p==pivot]
    low,high=sorted(neighbors,key=lambda q:x[q])
    p=next(l for l,r in edges if r==high and l!=pivot)
    chord=(p,low)
    assert chord not in edges and low-p>=m and x[p]>x[high]>x[low]
    if low-p>=2*m:
        return dict(status='NOT_APPLICABLE',reason='forced pair violates the required span barrier',pair=chord)
    return dict(status='exact',chord=chord,gap=low-p,pivot=pivot,
                higherRightKeySite=high,lowerRightKeySite=low,
                scope='Real available inverse chord; omitted color ONLY if the selected cycle is induced; witness reuse not charged')
