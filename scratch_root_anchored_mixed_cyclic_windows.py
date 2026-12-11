"""All-N adjacent-gap acquisition via anchored mixed cyclic-window certificates.

No mutation at import. The marker at the last cyclic position must be maximum.
This is an actual single-checkpoint/first-two-pass theorem, not a whole-suffix
compression or a completed Shellsort complexity theorem.
"""
from math import comb
from scratch_root_adjacent_gap_all_heights import move_maximum,triangle_certificate


def energy(z,v,a):
    p=len(z)
    return sum((v+(j<a)-d)*(z[(j-d)%p]>z[j])
               for j in range(p) for d in range(1,v+(j<a)))


def baseline(v,a):
    t=min(a,v)
    return v*(v-1)*(v+1)//6+t*v-t*(t-1)//2


def certificate(z,v,a):
    p=len(z)
    if (len(set(z))!=p or z[-1]!=max(z) or
        not 0<=a<p or not 0<=v<p):
        raise ValueError("require max anchor last, prefix a<p and window v<p")
    if v==0:
        return dict(excess=0,removal_fees=[],base=0)
    original=energy(z,v,a)-baseline(v,a)
    z=list(z);fees=[];details=[]
    while len(z)>v+1:
        p=len(z)
        k=min(range(p),key=z.__getitem__)
        assert k<p-1
        new=z[:k]+z[k+1:];aa=a-(k<a)
        before=energy(z,v,a);after=energy(new,v,aa)
        deltaB=baseline(v,a)-baseline(v,aa)
        fee=before-after-deltaB
        # Independent count of arcs whose weight increases at the deleted cut.
        zr=z[k+1:]+z[:k]
        er=[int(j<a) for j in list(range(k+1,p))+list(range(k))]
        n=len(zr)
        T=sum(zr[(j-d)%n]>zr[j] for j in range(n)
              for d in range(j+1,v+er[j]))
        incoming=comb(v+int(k<a),2)
        assert before-after==incoming-T
        if k<a:
            lower=max(0,v-a+1)
            assert deltaB==lower and incoming-T>=lower
        else:
            # The maximum anchor forces enough noninverted base arcs to
            # cancel all possible extra-long-window inverted arcs.
            Z=max(0,v-(p-1)+k)
            E=sum(j<a and p-k+j<=v for j in range(p))
            assert E<=Z and incoming-T>=0 and deltaB==0
        assert fee>=0
        fees.append(fee);details.append((p,a,k,incoming,T,deltaB))
        z=new;a=aa
    q=len(z)-1
    Kwithin=sum(z[r]>z[s] for r in range(q) for s in range(r+1,q)
                if (r<a)==(s<a))
    base=Kwithin+triangle_certificate(z[:-1])
    assert energy(z,v,a)-baseline(v,a)==base>=0
    assert original==sum(fees)+base
    return dict(excess=original,removal_fees=fees,base=base,details=details)


def allN_maximum(N,q):
    if q<2 or N<=q+1:raise ValueError("require legal q and q+1")
    L,a=divmod(N,q);m,v=divmod(L,q+1)
    b=min(max(a-1,0),v)
    return move_maximum(q,L)+m*comb(a,2)+a*b-b*(b+1)//2


def allN_source(N,q):
    if q<2 or N<=q+1:raise ValueError("require legal q and q+1")
    L,a=divmod(N,q)
    return tuple(L*(q-1-i%q)+max(a-1-i%q,0)+i//q for i in range(N))


def source_records(N,q):
    p=q+1
    K,t=divmod(N,p);k=min(K,q)
    return p*k-comb(k,2)+min(t,q-k)


def source_comparisons(N,q):
    return allN_maximum(N,q)+N-source_records(N,q)


def first_pass_ceiling(N,q):
    L,a=divmod(N,q)
    return a*comb(L+1,2)+(q-a)*comb(L,2)


def allN_block_penalty(order,N):
    q=len(order)
    if sorted(order)!=list(range(q)) or N<=q+1:
        raise ValueError("require valid residue order and legal gaps")
    L,a=divmod(N,q);m,v=divmod(L,q+1)
    pos={r:i for i,r in enumerate(order)}
    z=[q-1-pos[r] for r in range(q)]+[q]
    Kwithin=sum(z[r]>z[s] for r in range(q) for s in range(r+1,q)
                if (r<a)==(s<a))
    Q=triangle_certificate(z[:-1])
    residual=certificate(z,v,a)
    return dict(penalty=m*(Kwithin+Q)+residual["excess"],
                m=m,v=v,a=a,Kwithin=Kwithin,Q=Q,residual=residual)
