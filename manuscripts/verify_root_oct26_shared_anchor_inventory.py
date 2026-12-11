"""Reproducible exact SI1--5 checks; no frozen imports that write outputs."""
from fractions import Fraction as F
import json
from scratch_root_oct26_rational_staircase import Profile
from scratch_root_oct26_code_composition import acquire
from scratch_root_oct26_staircase_compiler import Staircase
from verify_root_oct26_staircase_compiler import dijkstra


def main():
    results=[]
    for A in (4,6,8,12):
        M=2**A-1
        q=2*M
        profile=Profile()
        rows=[]
        state=Staircase(q)
        generators=[q,q+1]
        orbit_checks=scaled_checks=0
        for T in range(1,5):
            for j in range(A):
                profile=acquire(profile,F(2**j,M),rows)
                r=2*2**j
                h=min(state.value(2*r)//2,state.value(3*r)//3)
                g=r+q*(r-h)
                if g<state.apery(r):
                    state=state.acquire(g)
                    generators.append(g)
            delta=F(2,3)**T
            rounded=delta+F(3,q+1)
            for a in range(2,A+1):
                if A%a:
                    continue
                m=2**a-1
                for r in range(a):
                    x=F(2**r,m)
                    assert x==sum((F(2**(a*j+r),M) for j in range(A//a)),F(0))
                    assert x-profile.value(x)<=F(A,a)*delta
                    assert F(state.apery(int(q*x)),q*(q+1))<=F(A,a)*rounded
                    orbit_checks+=1
            for D in range(2,M+1):
                if M%D:
                    continue
                for u in sorted({1,D//2,D-1}):
                    b=u*M//D
                    h=b.bit_count()
                    x=F(u,D)
                    assert x==sum((F(2**j,M) for j in range(A) if b>>j&1),F(0))
                    assert x-profile.value(x)<=h*delta
                    assert F(state.apery(int(q*x)),q*(q+1))<=h*rounded
                    scaled_checks+=1
        assert [state.apery(r) for r in range(q)]==dijkstra(q,generators)
        results.append(dict(A=A,M=M,q=q,rational_actions=len(rows),
                            integer_actions=len(generators)-2,
                            orbit_checks=orbit_checks,scaled_checks=scaled_checks))
    live_checks=0
    for A in (4,6,8):
        M=2**A-1
        q=2*M
        profile=Profile()
        rows=[]
        state=Staircase(q)
        previous=0
        requests=0
        for deadline in (1,3,6):
            for sweep in range(deadline-previous):
                for j in range(A):
                    x=F(2**j,M)
                    profile=acquire(profile,x,rows)
                    r=2*2**j
                    h=min(state.value(2*r)//2,state.value(3*r)//3)
                    g=r+q*(r-h)
                    if g<state.apery(r):
                        state=state.acquire(g)
                    requests+=1
            assert requests==A*deadline
            for j in range(A):
                x=F(2**j,M)
                assert x-profile.value(x)<=F(2,3)**deadline
                assert F(state.apery(int(q*x)),q*(q+1))<=F(2,3)**deadline+F(3,q+1)
                live_checks+=1
            # Additional paid block on the CURRENT real and integer states.
            # Its off-orbit requests may differ in effectiveness after rounding.
            for numerator in (3,5,9,11):
                numerator%=M
                if not numerator:
                    continue
                x=F(numerator,M)
                profile=acquire(profile,x,rows)
                r=2*numerator
                h=min(state.value(2*r)//2,state.value(3*r)//3)
                g=r+q*(r-h)
                if g<state.apery(r):
                    state=state.acquire(g)
            previous=deadline
    for J in range(1,9):
        A=2**J
        M=2**A-1
        P=1
        for j in range(J):
            P*=2**(2**j)+1
            assert P==2**(2**(j+1))-1
            assert M%P==0
    print(json.dumps(dict(results=results,fermat_product_families=8,live_interleaved_checks=live_checks,
                         scope='exact finite checks of SI identities; no improved full-schedule bound')))


if __name__=='__main__':
    main()
