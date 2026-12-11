"""Exact charge identity and finite retained-gap span payment checks."""
import json
import random
from pathlib import Path
from verify_agent_keyspan_monotonicity_61 import gap_sort, potential, filters


def charge_identity(a,q,d):
    b=gap_sort(a,q)
    n=len(a)
    old=[-sum(1-a[i] for i in range(r,n,d)) for r in range(d)]
    new=[-sum(1-b[i] for i in range(r,n,d)) for r in range(d)]
    moment=sum((i//d)*(b[i]-a[i]) for i in range(n))
    twice=2*moment+sum(y*y-x*x for x,y in zip(old,new))
    drop=potential(a,d)-potential(b,d)
    assert twice==2*drop
    return b,old,new,drop


def check_binary(a,q,p,h,d):
    b,c,cnew,drop=charge_identity(a,q,d)
    n=len(a)
    for s in (p,h):
        assert all(a[i]<=a[i+s] for i in range(n-s))
        for r in range(d):
            rp=(r+s)%d
            assert c[r]-c[rp]<=(r+s-rp)//d
    pairs=[]
    for r in range(min(q,n)):
        sources=[i for i in range(r,n,q) if a[i] and not b[i]]
        sinks=[i for i in range(r,n,q) if b[i] and not a[i]]
        assert len(sources)==len(sinks)
        pairs.extend(zip(sources,sinks))
    iq=potential(a,q)
    assert sum((v-u)//q for u,v in pairs)==iq
    gradient=sum(v//d-u//d+c[v%d]-c[u%d] for u,v in pairs)
    assert drop-gradient==sum((y-x)**2 for x,y in zip(c,cnew))//2
    bound=0
    for u,v in pairs:
        t=(v-u)//q
        k,j=divmod(t,3)
        s=k*h+j*p
        alpha=(t*q-s)//d
        assert (t*q-s)%d==0
        assert v//d-u//d+c[v%d]-c[u%d]>=alpha
        bound+=alpha
    assert drop>=bound
    aa=3*q-h
    assert aa*iq<=(2*aa+6*(p-q))*len(pairs)+3*d*drop
    assert 3*d*drop>=aa*(iq-5*len(pairs))
    return bool(iq),bool(potential(a,3*q))


def extension(n,p,h,rng):
    # Uniformly select an available vertex, giving numerical p/h sortedness.
    incoming=[int(i>=p)+int(i>=h) for i in range(n)]
    available=[i for i,z in enumerate(incoming) if not z]
    a=[None]*n
    for rank in range(n):
        j=rng.randrange(len(available))
        i=available.pop(j)
        a[i]=rank
        for g in (p,h):
            if i+g<n:
                incoming[i+g]-=1
                if not incoming[i+g]: available.append(i+g)
    return a


def main():
    binary=0
    for d,q,p,h,n in ((4,5,9,7,17),(4,5,9,7,20),(4,9,13,11,29)):
        for a in filters(n,p,h):
            check_binary(a,q,p,h,d)
            binary+=1
    rng=random.Random(6112)
    numeric=0
    for d in (4,8,16):
        for q in (2*d+1,4*d+1,8*d+1):
            p,h=q+d,q+2
            aa=3*q-h
            for _ in range(100):
                n=6*q+2*d
                a=extension(n,p,h,rng)
                b=gap_sort(a,q)
                tq=sum(max(x-y,0) for x,y in zip(a,b))
                drop=potential(a,d)-potential(b,d)
                sq=potential(a,q)
                assert aa*sq<=(2*aa+6*(p-q))*tq+3*d*drop
                assert 3*d*drop>=aa*(sq-5*tq)
                # Every distinct-rank threshold obeys the exact binary proof.
                for threshold in (n//4,n//2,3*n//4):
                    check_binary([int(x>threshold) for x in a],q,p,h,d)
                numeric+=1
    audit=dict(all_checks_passed=True,exhaustive_fine_binary_inputs=binary,
        numerical_linear_extension_inputs=numeric,
        binary_inequality='I_q <= (2+6(p-q)/(3q-h)) K + (3d/(3q-h)) Delta S_d; fine coefficient <=5',
        numerical_inequality='S_q <= (2+6(p-q)/(3q-h)) T + (3d/(3q-h)) Delta S_d; T=half L1(input-output)',
        scope='Exact finite theorem and checks; additive threshold mass prevents a pure long-span payment or sharp all-input cost claim.')
    Path('scratch-agent-keyspan-charge-payment-audit-61.json').write_text(json.dumps(audit,indent=2)+'\n')
    print(json.dumps(audit,indent=2))


if __name__=='__main__': main()
