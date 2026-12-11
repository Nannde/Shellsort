"""All-height adjacent-gap formula and an exact nonnegative cyclic certificate."""
from math import comb


def cyclic_energy(z,v):
    p=len(z)
    return sum((v-d)*(z[i]>z[(i+d)%p])
               for i in range(p) for d in range(1,v))


def triangle_certificate(z):
    p=len(z)
    return sum((z[a]>z[b])+(z[b]>z[c])-(z[a]>z[c])
               for a in range(p) for b in range(a+1,p) for c in range(b+1,p))


def cyclic_certificate(z,v):
    """F_v(p,z)-v(v-1)(v+1)/6, decomposed into nonnegative fees."""
    if len(set(z))!=len(z) or not 0<=v<=len(z):
        raise ValueError("invalid distinct-key cyclic instance")
    if v<=1:
        return dict(excess=0,removals=[],base=0)
    z=list(z);fees=[]
    original=cyclic_energy(z,v)
    while len(z)>v:
        k=min(range(len(z)),key=z.__getitem__)
        z=z[k:]+z[:k]
        old=cyclic_energy(z,v);nxt=z[1:]
        # The only remaining arcs changing weight cross the removed index.
        n=len(nxt)
        T=sum(nxt[i]>nxt[(i+d)%n]
              for d in range(1,v) for i in range(n-d,n))
        fee=v*(v-1)//2-T
        assert fee>=0 and old-cyclic_energy(nxt,v)==fee
        fees.append(fee);z=nxt
    base=triangle_certificate(z)
    assert base>=0
    minimum=v*(v-1)*(v+1)//6
    assert cyclic_energy(z,v)-minimum==base
    assert original-minimum==sum(fees)+base
    return dict(excess=sum(fees)+base,removals=fees,base=base)


def move_maximum(q,L):
    if q<2 or L<1:raise ValueError("require q>=2,L>=1")
    p=q+1;m,v=divmod(L,p)
    numerator=(q*(q-1)*p*m*(3*m+1)
               +6*q*(q-1)*m*v
               +2*v*(v-1)*(3*q-v-1))
    assert numerator%12==0
    return numerator//12


def source(q,L):
    return tuple(L*(q-1-i%q)+i//q for i in range(q*L))


def source_records(q,L):
    u=max(q+2-L,0)
    return q*(q+3)//2-comb(u,2)


def source_comparisons(q,L):
    return move_maximum(q,L)+q*L-source_records(q,L)


def block_penalty(order,L):
    q=len(order);p=q+1;m,v=divmod(L,p)
    if sorted(order)!=list(range(q)):raise ValueError("invalid residue order")
    # order is low-to-high key rank. Negating yields increasing baseline
    # z_r for the descending-residue maximizing order.
    pos={r:i for i,r in enumerate(order)}
    z=[q-1-pos[r] for r in range(q)]+[q]
    K=sum(z[a]>z[b] for a in range(q) for b in range(a+1,q))
    Q=triangle_certificate(z[:-1])
    residue=cyclic_certificate(z,v)
    return dict(penalty=m*(K+Q)+residue["excess"],
                K=K,Q=Q,residue=residue,m=m,v=v)
