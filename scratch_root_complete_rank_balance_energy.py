"""Exact complete unique-edge-color SAME-input rank balance energy, no writes.

Closed formula requires complete random EDGE law (or verified initial
component local inversion cover + distinct active internal colors).
Does not silently transfer to arbitrary FULL diagonal COLOR graphs.
"""
from fractions import Fraction as F
from scratch_root_shared_word_edge_innovation import complete_edge_future_mean


def balance_ratio(p,q):
    if any(type(v) is not int or v<0 for v in (p,q)):raise ValueError('Nonnegative pool counts required')
    return F(min(p,q),max(p,q)) if max(p,q) else F(0)


def complete_rank_static_step(p,q,side):
    """One actual rank step: delete remaining source or add revealed sink."""
    b=balance_ratio(p,q)
    if side=='L':
        if p<1:raise ValueError('Left step requires p>=1')
        fee=F(1,q) if p<=q else F(q,p*(p-1)) if p>1 else F(0)
        nxt=(p-1,q)
    elif side=='R':
        fee=F(1,p) if p>q else F(p,q*(q+1)) if q else F(0)
        nxt=(p,q+1)
    else:raise ValueError('side must be L orR')
    after=balance_ratio(*nxt)
    assert fee==abs(after-b)
    return dict(squaredMeanFee=fee,balanceBefore=b,balanceAfter=after,nextPools=nxt)


def complete_same_input_energy(left_values,right_values,*,max_entries=100000):
    """Closed all-input complete-EDGE price and root/innovation trace.

    Each component uses its OWN local relative ranks. No independently
    attained rank maxima. Both sides may be internally arbitrary.
    """
    L=tuple(left_values);R=tuple(right_values);P=len(L);Q=len(R);N=P+Q
    if len(set(L+R))!=N:raise ValueError('All numeric keys must be distinct')
    if N>max_entries:return dict(status='UNKNOWN',reason='rank-entry limit')
    rankword=tuple(side for value,side in sorted([(a,'L') for a in L]+[(b,'R') for b in R]))
    p=P;q=0;trace=F(0);path=[(p,q,balance_ratio(p,q))];steps=[]
    for side in rankword:
        row=complete_rank_static_step(p,q,side);trace+=row['squaredMeanFee'];p,q=row['nextPools']
        steps.append(row);path.append((p,q,row['balanceAfter']))
    inversion=any(a>b for a in L for b in R)
    assert trace==(2 if inversion else 0)
    ldesc=sorted(L,reverse=True);rasc=sorted(R)
    phi=sum((F(1,max(i,j)) for i,a in enumerate(ldesc,1) for j,b in enumerate(rasc,1) if a>b),F(0))
    innovation=2*phi-trace
    assert innovation>=0 and (phi==0)==(not inversion)
    return dict(status='exact_complete_edge_law',rankSideWord=rankword,
                rootMeanSquaredTrace=trace,actualExpectedMoves=phi,
                jointSharedWordInnovationEnergy=innovation,
                poolBalancePath=path,steps=steps,
                premise='Uniform independent EDGE priorities on complete bipartite graph; component transfer needs verified local inversion cover and distinct active internal colors',
                scope='ALL relative numeric rank arrangements, ONE actual input; not arbitrary diagonal COLOR full macro')


def certified_component_energy(values,left_count,edges,*,max_edges=100000):
    """Check fixed initial components satisfy exact transfer premises.

    Shared colors ACROSS components allowed, NOT independence. Every
    INTERNAL initial inverse pair must be available and its color
    unique among inverse edges in that same fixed component.
    """
    x=tuple(values);P=left_count;N=len(x);E=tuple(tuple(e) for e in edges)
    if type(P) is not int or not 0<P<N or len(set(x))!=N:
        raise ValueError('Distinct numeric input with nonempty two sides required')
    if len(E)>max_edges:return dict(status='UNKNOWN',reason='edge certification limit')
    if any(len(e)!=3 or not 0<=e[0]<P<=e[1]<N for e in E):raise ValueError('Physical bipartite colored edges required')
    if len({(i,j) for i,j,c in E})!=len(E):raise ValueError('Distinct physical edges required')
    colors={}
    for i,j,c in E:colors.setdefault(c,[]).extend((i,j))
    if any(len(v)!=len(set(v)) for v in colors.values()):raise ValueError('Color batches must be matchings')
    inverse=[(i,j,c) for i,j,c in E if x[i]>x[j]]
    adjacency={}
    for i,j,c in inverse:adjacency.setdefault(i,set()).add(j);adjacency.setdefault(j,set()).add(i)
    todo=set(adjacency);components=[];Phi=F(0);active=0
    available={(i,j) for i,j,c in E}
    while todo:
        root=min(todo);seen={root};stack=[root]
        while stack:
            u=stack.pop()
            for v in adjacency[u]-seen:seen.add(v);stack.append(v)
        todo-=seen;U=sorted(i for i in seen if i<P);V=sorted(j for j in seen if j>=P)
        missing=[(i,j) for i in U for j in V if x[i]>x[j] and (i,j) not in available]
        if missing:return dict(status='NOT_APPLICABLE',reason='internal missing initial inversion',pair=missing[0])
        internal=[(i,j,c) for i,j,c in inverse if i in seen and j in seen]
        if len({c for i,j,c in internal})!=len(internal):
            return dict(status='NOT_APPLICABLE',reason='internal inverse edges share a color')
        result=complete_same_input_energy([x[i] for i in U],[x[j] for j in V])
        assert result['rootMeanSquaredTrace']==2
        Phi+=result['actualExpectedMoves'];active+=len(seen)
        components.append(dict(left=U,right=V,expectedMoves=result['actualExpectedMoves']))
    c=len(components);trace=F(2*c);innovation=2*Phi-trace
    assert innovation>=0 and (Phi<active if active else Phi==0)
    return dict(status='exact_component_edge_law',components=components,componentCount=c,
                activeEndpoints=active,rootMeanSquaredTrace=trace,
                actualExpectedMoves=Phi,jointSharedWordInnovationEnergy=innovation,
                scope='Exact SAME-input FULL shared-color word; correlations across fixed initial components retained; NO general macro bound')
