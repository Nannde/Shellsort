"""Independent actual Pratt reserve matching and quotient obstruction audit."""
from collections import defaultdict
from fractions import Fraction
from itertools import permutations


def word(B):
    values=set()
    a=1
    while a<B:
        b=a
        while b<B:
            values.add(b);b*=3
        a*=2
    return sorted(values,reverse=True)


def births(B):
    reachable=[False]*B;reachable[0]=True
    H=[0]*B
    for q in word(B):
        for u in range(q,B):
            if not reachable[u] and reachable[u-q]:
                reachable[u]=True;H[u]=q
    assert all(reachable)
    return H


def inventory(B,H):
    bands=defaultdict(list)
    for u in range(1,B):bands[H[u]].append(u)
    E=R=capacity=0
    counts=defaultdict(lambda:[0,0,0])
    for q in word(B):
        runs=defaultdict(list)
        for u in range(1,B):
            if H[u]<q:runs[(H[u],u%q)].append(u)
        for (h,residue),run in runs.items():
            assert run==list(range(run[0],run[-1]+1,q))
            size=len(run)
            if size<2:continue
            E+=size-1;R+=1;capacity+=size//2
            counts[h][0]+=size-1
            counts[h][1]+=1
            counts[h][2]+=size//2
    for h,points in bands.items():
        A=D=0;temp=h
        while temp%2==0:A+=1;temp//=2
        while temp%3==0:D+=1;temp//=3
        assert temp==1
        assert counts[h][1]<=len(points)*(Fraction(3*A,2)+2*D)
    assert capacity<=Fraction(E+R,2)
    assert R<=2*(B-1)*(B.bit_length()-1)+2*(B-1)  # integer log upper
    return E,R,capacity,bands


def sparse_edges(points,h):
    points=sorted(points);indices={p:i for i,p in enumerate(points)}
    return [(indices[p-q],indices[p],q)
            for q in word(max(points)+1) if q>h
            for p in points if p-q in indices]


def sparse_run(values,edges):
    values=list(values);cost=0
    for i,j,q in edges:
        if values[i]>values[j]:
            values[i],values[j]=values[j],values[i];cost+=1
    return values,cost


def affine(h):
    if h==1:return {1}
    p=2 if h%2==0 else 3
    ell=6//p;r=1
    while r<=h:r*=ell
    return {p*v+t*r for v in affine(h//p) for t in range(p)}


def full_actual(B,H,mode):
    gaps=word(B)
    groups=defaultdict(list)
    for pos in range(B):groups[H[B-1-pos]].append(pos)
    # birth 0 first, then descending numerical birth gaps.
    labels=[0]+sorted((h for h in groups if h),reverse=True)
    values=[-1]*B;rank=0;band_of_rank=[]
    for h in labels:
        positions=groups[h]
        if mode=='reverse':positions=positions[::-1]
        elif mode=='residue':positions=sorted(positions,key=lambda p:(p%3,p%2,p))
        for pos in positions:
            values[pos]=rank;rank+=1;band_of_rank.append(h)
    restricted=values[:]
    protected=0;stages=0
    for q in gaps:
        for h,positions in groups.items():
            if h<q and h:
                assert [values[p] for p in positions]==[restricted[p] for p in positions]
        future=0
        # The full Pratt pass really has a matching of input inversions.
        inversion_positions=[]
        for i in range(B-q):
            if values[i]>values[i+q]:inversion_positions.append(i)
        assert all(i+q not in inversion_positions for i in inversion_positions)
        assert all(values[i]<values[j] for i in range(B) for j in range(i+2*q,B,q))
        for i in inversion_positions:
            a,b=values[i],values[i+q]
            ha,hb=band_of_rank[a],band_of_rank[b]
            if ha==hb and ha<q and ha:
                future+=1
            values[i],values[i+q]=values[i+q],values[i]
        internal=0
        for h,positions in groups.items():
            if not h or h>q:continue
            posset=set(positions)
            for i in positions:
                if i+q in posset and restricted[i]>restricted[i+q]:
                    restricted[i],restricted[i+q]=restricted[i+q],restricted[i]
                    internal+=1
        assert internal==future
        protected+=future;stages+=1
    assert values==list(range(B))
    return protected,stages


def main():
    cutoffs=trajectories=stages=0
    for B in list(range(2,65))+[80,96,128,192,256,384,512,768,1024]:
        H=births(B);E,R,cap,bands=inventory(B,H)
        for mode in ('increasing','reverse','residue'):
            actual,count=full_actual(B,H,mode)
            assert actual<=cap
            assert actual<=Fraction(E+R,2)
            trajectories+=1;stages+=count
        cutoffs+=1
    maxima={};permutation_count=0
    for h in (2,3,4,6,8):
        P=affine(h);edges=sparse_edges(P,h);maximum=0;attainer=None
        for values in permutations(range(h)):
            _,cost=sparse_run(values,edges)
            permutation_count+=1
            if cost>maximum:maximum=cost;attainer=values
        maxima[h]=(len(edges),maximum,attainer)
    assert maxima[3][:2]==(3,2)
    assert maxima[4][:2]==(4,4)
    assert maxima[8][:2]==(16,12)
    # A4 restricted completion fails; all birth-pass internal edges absent.
    P=sorted(affine(4));edges=sparse_edges(P,4)
    final,cost=sparse_run((2,0,3,1),edges)
    assert final==[0,2,1,3] and cost==2
    assert not any(p+4 in P for p in P)
    # Embed the A4 counter into the actual global birth-compatible input.
    B=20;H=births(B);groups=defaultdict(list)
    for pos in range(B):groups[H[B-1-pos]].append(pos)
    state=[-1]*B;rank=0;band_labels=[];offset4=None
    for h in [0]+sorted((h for h in groups if h),reverse=True):
        positions=groups[h]
        if h==4:
            assert positions==[0,6,9,15]
            offset4=rank
            local=(2,0,3,1)
            for pos,v in zip(positions,local):state[pos]=rank+v
            band_labels.extend([h]*len(positions));rank+=len(positions)
        else:
            for pos in positions:
                state[pos]=rank;rank+=1;band_labels.append(h)
    for q in word(B):
        if q==4:
            assert [state[pos]-offset4 for pos in groups[4]]==[0,2,1,3]
            assert {i for i,v in enumerate(state) if band_labels[v]==4}==set(groups[4])
            break
        for i in range(B-q):
            if state[i]>state[i+q]:state[i],state[i+q]=state[i+q],state[i]
    # Partial ancestor touch changes child support geometry on A8.
    P=[0,9,12,18,21,27,30,39]
    state=[4,0,5,6,1,2,7,3]
    indices={p:i for i,p in enumerate(P)}
    for p in P:
        if p+27 in indices:
            i,j=indices[p],indices[p+27]
            if state[i]>state[j]:state[i],state[j]=state[j],state[i]
    assert [p for p,v in zip(P,state) if v<4]==[0,9,12,21]
    assert state==[2,0,3,6,1,4,7,5]
    cycles=0
    for k in range(9):
        d=2**k;h=16*d;P=affine(h);qstar=27*d
        assert all(p*d in P for p in (16,34,61,97))
        assert (97-61)*d==36*d>h
        assert (34-16)*d==18*d>h
        assert (61*d)%qstar==(34*d)%qstar
        assert (97*d)%qstar==(16*d)%qstar
        assert (61*d)%qstar!=(97*d)%qstar
        cycles+=1
    print(f'passed {cutoffs} exact cutoffs, {trajectories} actual birth-compatible '
          f'trajectories, {stages} full Pratt passes, {permutation_count} exact '
          f'internal-order optimizations, {cycles} scaled quotient two-cycles, '
          'A4 completion and A8 partial-affine-exchange counters')
    print('exact full-band (static, max actual):', {h:m[:2] for h,m in maxima.items()})


if __name__=='__main__':main()
