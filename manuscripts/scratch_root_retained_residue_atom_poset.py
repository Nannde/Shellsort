"""Exact retained-order + frozen-background residue atom feasibility.

No writes. A feasible result constructs ONE ordinary full-array input;
NOT_APPLICABLE rejects this ISOLATED witness class, not all costly
trajectories. Initial acquisition cost is NOT assumed free.
"""
from collections import deque
import heapq
from math import gcd


def _validate(H,q,r,generators):
    if any(type(v) is not int for v in (H,q,r)) or H<1 or q<1 or not 0<=r<q:
        raise ValueError('Positive H/q and residue0<=r<q required')
    A=tuple(sorted(set(generators)))
    if any(type(g) is not int or g<1 for g in A):raise ValueError('Positive integer retained generators required')
    return A


def _closure(H,A):
    N=2*H;held=[False]*N;held[0]=True
    for d in range(1,N):held[d]=any(g<=d and held[d-g] for g in A)
    return held


def _limits(H,max_sites):
    if type(max_sites) is not int or max_sites<0:raise ValueError('Nonnegative site limit required')
    return 2*H>max_sites


def descending_atom_cap(H,q,r,generators,*,max_sites=2048):
    """Exact maximum m for isolated D_m, background frozen and A held.

    Physical bound, first same-half retained q multiple, smallest
    retained nonmultiple of q, and first retained active cross gap.
    Empty/noncofinite retained semigroups supported. None means infinity
    or no obstruction within the finite physical window, as labelled.
    """
    A=_validate(H,q,r,generators)
    if _limits(H,max_sites):return dict(status='UNKNOWN',reason='explicit retained closure site limit')
    physical=max(0,(H-1-r)//q+1)
    held=_closure(H,A)
    firstsame=next((k for k in range(1,physical) if held[q*k]),None)
    h=next((g for g in A if g%q),None)
    exportcap=max(0,(h-r+q-1)//q) if h is not None else None
    firstcross=next((k for k in range(physical) if held[H+r+q*k]),None)
    caps=[physical]+[v for v in (firstsame,exportcap,firstcross) if v is not None]
    return dict(status='exact_isolated_descending_cap',maximumWidth=min(caps),physicalWidth=physical,
                firstRetainedSameHalfLocalStep=firstsame,
                leastRetainedNonmultiple=h,offAtomExportWidthCap=exportcap,
                firstRetainedCrossLocalOffset=firstcross,
                scope='Exact D_m feasibility ONLY with ALL off-atom macro edges initially ordered and retained A held; no general cost upper or free acquisition')


def single_retained_divisor_cap(H,q,r,g):
    """ALL-size arithmetic formula for S=<g>, no array/closure allocation."""
    _validate(H,q,r,(g,))
    physical=max(0,(H-1-r)//q+1);d=gcd(g,q);p=g//d
    h=g if g%q else None
    exportcap=max(0,(g-r+q-1)//q) if h is not None else None
    if (H+r)%d:
        cross=None
    elif p==1:
        cross=0
    else:
        cross=(-((H+r)//d)*pow(q//d,-1,p))%p
    caps=[physical,p]+[v for v in (exportcap,cross) if v is not None]
    return dict(status='exact_single_divisor_isolated_cap',maximumWidth=min(caps),
                physicalWidth=physical,firstRetainedSameHalfLocalStep=p,
                leastRetainedNonmultiple=h,offAtomExportWidthCap=exportcap,
                firstRetainedCrossLocalOffset=cross,
                scope='S=<g> only; exact isolated D_m capacity with frozen off-atom macro edges, not all possible costly trajectories or acquisition upper')


def retained_atom_restriction(H,q,r,m,generators,*,max_sites=2048):
    """Exact induced participant position poset, as explicit base-index pairs."""
    A=_validate(H,q,r,generators)
    if type(m) is not int or m<1 or q*(m-1)+r>=H:raise ValueError('Nonempty participant atom must fit macro array')
    if _limits(H,max_sites):return dict(status='UNKNOWN',reason='explicit retained closure site limit')
    held=_closure(H,A);h=next((g for g in A if g%q),None)
    pairs=[];reasons={}
    for u in range(m):
        for v in range(u+1,m):
            if held[q*(v-u)]:
                for a,b in ((u,v),(m+u,m+v)):
                    pairs.append((a,b));reasons[a,b]='same-half retained additive path'
        for v in range(m):
            gap=H+r+q*(v-u);offset=r+q*(v-u)
            if held[gap] or (h is not None and offset>=h):
                a,b=u,m+v;pairs.append((a,b))
                reasons[a,b]='retained cross additive path' if held[gap] else 'retained nonmultiple then real off-atom band edge'
    return dict(status='exact_induced_participant_poset',pairs=tuple(sorted(pairs)),reasons=reasons,
                leastRetainedNonmultiple=h,
                scope='Restricted reachability of retained generator edges plus ALL off-atom macro edges; no output-distribution reset')


def retained_residue_atom_input(H,q,r,base_values,generators,*,max_sites=512):
    """Actual linear-extension construction, or explicit conflicting path.

    Uses literal full-position graph rather than assuming the closed
    restriction formula. Forcing participant ranks into their base order
    extends iff that total order respects the induced original poset.
    """
    A=_validate(H,q,r,generators);x=tuple(base_values)
    if not x or len(x)%2 or any(type(v) is not int for v in x) or len(set(x))!=len(x):
        raise ValueError('Even nonempty distinct integer numeric base input required')
    m=len(x)//2
    if q*(m-1)+r>=H:raise ValueError('Participant positions do not fit macro array')
    if _limits(H,max_sites):return dict(status='UNKNOWN',reason='explicit full-position graph site limit')
    N=2*H;participants=tuple(q*u for u in range(m))+tuple(H+q*v+r for v in range(m))
    active=set(participants);adj=[set() for _ in range(N)]
    for i in range(N):
        for g in A:
            if i+g<N:adj[i].add(i+g)
    for i in range(H):
        for j in range(H+i,N):
            if i not in active or j not in active:adj[i].add(j)
    reach=[0]*N
    for i in range(N-1,-1,-1):
        for j in adj[i]:reach[i]|=(1<<j)|reach[j]
    restricted=tuple((a,b) for a,p in enumerate(participants) for b,t in enumerate(participants) if reach[p]>>t&1)
    for a,b in restricted:
        if x[a]>x[b]:
            start,end=participants[a],participants[b];queue=deque([start]);parent={start:None}
            while end not in parent:
                v=queue.popleft()
                for w in sorted(adj[v]):
                    if w not in parent:parent[w]=v;queue.append(w)
            path=[];v=end
            while v is not None:path.append(v);v=parent[v]
            path.reverse()
            return dict(status='NOT_APPLICABLE',reason='base numeric order conflicts with retained/frozen-background position path',
                        conflictingBasePair=(a,b),physicalPath=tuple(path),
                        inducedPairs=tuple(sorted(restricted)),
                        scope='Rejects only this isolated atom source; off-atom ACTIVE dynamics or different bases are not excluded')
    order=tuple(sorted(range(2*m),key=lambda a:x[a]))
    for a,b in zip(order,order[1:]):adj[participants[a]].add(participants[b])
    indegree=[0]*N
    for row in adj:
        for v in row:indegree[v]+=1
    ready=[i for i in range(N) if indegree[i]==0];heapq.heapify(ready)
    values=[None]*N;rank=0
    while ready:
        i=heapq.heappop(ready);values[i]=rank;rank+=1
        for j in adj[i]:
            indegree[j]-=1
            if indegree[j]==0:heapq.heappush(ready,j)
    assert rank==N
    projected=tuple(values[p] for p in participants)
    assert sorted(range(2*m),key=lambda a:projected[a])==list(order)
    return dict(status='exact_ordinary_atom_witness',values=tuple(values),participantPositions=participants,
                participantKeyMap=projected,realColorMap=tuple(r+q*d for d in range(m)),
                inducedPairs=tuple(sorted(restricted)),
                scope='A-held ordinary entry, ALL off-atom band edges ordered. Any prefix using A is genuinely zero-move with scans paid; any parent band word exactly restricts to base. No completed arbitrary-schedule upper')


def ascending_atom_band_lower(H,q,r,generators,band_offsets,*,max_sites=512):
    """Certified ordinary input for a retained-prefix + band + ANY suffix lower.

    Chooses the largest m within the isolated capacity whose REAL atom
    colors all occur, with first appearances in local ASCENDING order.
    Repeated processed colors stay inert. This is a sufficient whole-word
    lower mechanism; failure rejects this certificate, not the schedule.
    """
    A=_validate(H,q,r,generators);word=tuple(band_offsets)
    if any(type(c) is not int or not 0<=c<H for c in word):raise ValueError('All band offsets must be inside0..H-1')
    if _limits(H,max_sites):return dict(status='UNKNOWN',reason='explicit lower-witness site limit')
    capacity=descending_atom_cap(H,q,r,A,max_sites=max_sites)
    first={}
    for t,c in enumerate(word):first.setdefault(c,t)
    m=0;last=-1
    for d in range(capacity['maximumWidth']):
        t=first.get(r+q*d)
        if t is None or t<last:break
        m+=1;last=t
    if m==0:return dict(status='NOT_APPLICABLE',reason='No nonempty feasible complete ascending atom for this certificate')
    base=tuple(range(2*m-1,0,-2))+tuple(range(2*m-2,-1,-2))
    witness=retained_residue_atom_input(H,q,r,base,A,max_sites=max_sites)
    assert witness['status']=='exact_ordinary_atom_witness'
    return dict(status='certified_actual_band_and_full_suffix_lower',values=witness['values'],
                participantWidth=m,isolatedWidthCapacity=capacity['maximumWidth'],
                actualBandMoves=m*(m+1)//2,
                prefixMovesForAnyWordInRetainedClosure=0,
                bandKeyComparisons=sum(H-c for c in word),
                realColorMap=tuple(r+q*d for d in range(m)),
                scope='Any genuine prefix using retained closure fixes this input with scans paid; given band word has exact moves, any actual suffix adds nonnegative cost. NOT_APPLICABLE means this lower certificate absent, NOT a schedule upper')
