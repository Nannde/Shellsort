"""Unregistered exact marker experiments for the paid-compression route.

No asymptotic upper is inferred from these trials. No frozen files are written.
The bit update is valid only with a genuine inversion-span barrier 2H.
"""
from random import Random

def median(a):
    if not a:return ()
    j=len(a)//2
    return (a[j],)+median(a[:j])+median(a[j+1:])

def center_out(a):
    if not a:return ()
    m=len(a)//2;out=[a[m]]
    for d in range(1,len(a)+1):
        choices=(m-d,m+d) if len(a)%2==0 else (m+d,m-d)
        out.extend(a[j] for j in choices if 0<=j<len(a))
    assert len(out)==len(a) and len(set(out))==len(a)
    return tuple(out)

def state_from_chips(z):
    q=len(z);assert sum(z)==q+1 and min(z)>=0
    a=[0]
    for r in range(1,q):a.append(a[-1]+1-z[r])
    m=min(a);a=[v-m for v in a]
    assert z[0]==2+a[-1]-a[0]
    return tuple(a)

def marker_fees(a,word,H):
    q=len(a);base=(1<<q)-1;B=0
    for r,c in enumerate(a):
        if c:B|=((1<<(q*c))-1)//base<<r
    zchips=(2+a[-1]-a[0],)+tuple(1+a[r-1]-a[r] for r in range(1,q))
    markers=[r+q*a[r] if zchips[r] else None for r in range(q)]
    fees=[0]*q;tau=sum(a)
    for g in word:
        assert g>=H
        zz=[]
        for r,z in enumerate(markers):
            if z is None:zz.append(None);continue
            low=0;before=0;b=z%g
            while b<B.bit_length():
                if (B>>b)&1:
                    low+=1;before+=b<z
                b+=g
            w=z//g-before
            assert 0<=w<=1
            fees[r]+=w;zz.append(z%g+g*low)
        matching=(~B)&(B>>g)
        assert not matching&(matching<<g)
        B=(B|matching)&~(matching<<g)
        assert all(z is None or not ((B>>z)&1) for z in zz)
        markers=zz
    return [(r,fees[r],r+q*a[r]-tau) for r in range(q) if zchips[r]]

def run(q,trials=400,order='median',height_cap=None):
    rng=Random(20261017+q);c=q*(q-1);H=c//2
    if height_cap is not None:
        c=q*(height_cap+1);H=c//2
    # q+1 membership is exact: tq+r is held iff t>=r.
    basis=tuple(g for g in range(H,H+q) if g//q<g%q)
    word=(median if order=='median' else center_out)(basis)
    best=None;maxlinear=0;maxparking=0;examined=0
    for t in range(trials):
        z=[0]*q
        if t<q:
            z[t]=q+1
        else:
            support=rng.sample(range(q),rng.randrange(2,min(q,9)+1))
            for _ in range(q+1):z[rng.choice(support)]+=1
        a=state_from_chips(z)
        if height_cap is not None:a=tuple(min(v,height_cap) for v in a)
        maxlow=max((r+q*(v-1) for r,v in enumerate(a) if v),default=-1)
        for r,w,d in marker_fees(a,word,H):
            marker=r+q*a[r]
            minhigh=min(s+q*v for s,v in enumerate(a))
            if marker-minhigh>=c:continue
            examined+=1
            if best is None or w>best['moves']:
                best=dict(moves=w,chips=z,residue=r,initial_displacement=d)
            maxlinear=max(maxlinear,w-d/H)
            maxparking=max(maxparking,w+1-max(0,marker-maxlow))
    print(dict(q=q,trials=trials,order=order,height_cap=height_cap,examined_edges=examined,
               word_length=len(word),max_found_marker=best['moves'],
               max_found_linear_residual=maxlinear,max_found_parking_residual=maxparking,
               witness_residue=best['residue'],
               scope='sampled exact states; no all-state price or asymptotic certificate'),flush=True)

if __name__=='__main__':
    import sys
    for q in tuple(map(int,sys.argv[1:])) or (8,16,32,64,128,256):run(q)
