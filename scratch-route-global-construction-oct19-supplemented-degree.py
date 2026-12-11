"""Actual periodic matching action on ONE Apéry-cube source, new gap support.

This is a diagnostic of a fully executable standard-pass word, not an
ordinary all-input upper bound. No old verifier is imported or run.
"""
from random import Random


def cube(k):
    q=2**k
    out=[None]*q
    for mask in range(q):
        w=sum(2**j*3**(k-j) for j in range(k) if mask>>j&1)
        r=w%q
        assert out[r] is None
        out[r]=r-w+q-1-mask
    return out


def held(b,g):
    q=len(b)
    return all(b[r]<b[(r+g)%q]+q*((r+g)//q) for r in range(q))


def matching(b,g):
    q=len(b)
    assert held(b,2*g) and held(b,3*g),g
    after=b[:]
    used=set()
    w=0
    for r,A in enumerate(b):
        u=(r+g)%q;t=(r+g)//q
        B=b[u]+q*t
        if A>B:
            assert r not in used and u not in used,(q,g,r,u)
            used.update((r,u))
            after[r]=B;after[u]=A-q*t;w+=1
    assert held(after,g)
    return after,w


def word(k,aux,cyclic=False):
    rng=Random(19101988+k)
    out=[]
    for ell in range(k,-1,-1):
        layers=[]
        if ell:
            for c in aux:
                layers.append([c*2**a*3**(ell-1-a) for a in range(ell)])
        layers.append([2**a*3**(ell-a) for a in range(ell+1)])
        for row in layers:
            if cyclic:
                at=rng.randrange(len(row));row=row[at:]+row[:at]
            out.extend((ell,g) for g in row)
    return out


def run(k,aux,cyclic=False):
    b=cube(k);q=len(b);total=0;layer=[0]*(k+1)
    for ell,g in word(k,aux,cyclic):
        b,w=matching(b,g);total+=w;layer[ell]+=w
    assert all(b[r]+1==b[r+1] for r in range(q-1))
    return total/q,tuple(w/q for w in layer)


if __name__=='__main__':
    for k in range(2,14):
        print(dict(k=k,baseline=run(k,()),pre5=run(k,(5,)),
                   pre7=run(k,(7,)),pre5711=run(k,(5,7,11)),
                   pre5cyclic=run(k,(5,),True)),flush=True)
