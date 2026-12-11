"""Exact transition audits only; no numerical asymptotic-rate inference."""

from collections import Counter
from fractions import Fraction
from math import gcd, log2
from verify_agent_pratt_static_eligible_inventory_61 import birth, pratt_word
from verify_agent_pratt_primitive_affine_bands_61 import affine_band, least_power_above


def chain_runs(band,r):
    runs=[[] for _ in range(r)]
    for u in band:
        runs[u%r].append(u)
    for run in runs:
        run.sort()
        if run:
            assert run==list(range(run[0],run[-1]+1,r))
    return runs


def main():
    transitions=lifts=active=primitive_checks=0
    for p,ell,last in ((2,3,9),(3,2,6)):
        previous={1}
        oldh=1
        oldr=ell
        oldruns=chain_runs(previous,oldr)
        for a in range(1,last+1):
            h=p**a
            r=least_power_above(h,ell)
            m=r//oldr
            assert m in ((1,3) if p==2 else (2,4))
            band=affine_band(h)
            runs=chain_runs(band,r)
            maximum=max(band)+1
            _,_,H=birth(maximum)
            assert band=={u for u in range(maximum) if H[u]==h}
            assert max(band)<=h*(1+4*a)
            expected=[]
            uniform_targets=[]
            mu=Fraction(h,r)
            oldmu=Fraction(oldh,oldr)
            for c,oldrun in enumerate(oldruns):
                L=len(oldrun)
                phases=[]
                for j in range(m):
                    residue=c+j*oldr
                    phase=[u for u in oldrun if u%r==residue]
                    target=(p*residue)%r
                    uniform_targets.append(target)
                    assert len(runs[target])==p*len(phase)
                    expected.append(p*len(phase))
                    phases.append(len(phase))
                    increment=Fraction(p*len(phase),1)/mu-Fraction(L,1)/oldmu
                    if m>1 and L%m:
                        bound=Fraction(2,3) if p==2 else Fraction(3,4)
                        assert abs(increment)>=bound
                        active+=1
                    elif m>1 and L:
                        assert len(phase)==L//m
                    lifts+=1
                assert sum(phases)==L
                assert max(phases)-min(phases)<=1
                assert sum(Fraction(p*x,1)/mu for x in phases)/m==Fraction(L,1)/oldmu
            assert sorted(uniform_targets)==list(range(r))
            assert Counter(expected)==Counter(map(len,runs))
            assert sum(map(len,runs))==h
            transitions+=1
            if p==2:
                edges=[(u-q,u,q) for q in pratt_word(maximum) if q>h
                       for u in band if u-q in band]
                primitive=sum(gcd(v,u)==1 for v,u,q in edges)
                cross=sum(q%2 for v,u,q in edges)
                assert 2*primitive==len(edges)+cross
                odd_mixed=sum(q%2==0 and gcd(v,u)==1 and u%2==1
                              for v,u,q in edges)
                assert 2*odd_mixed==len(edges)-cross
                assert all(u%3 for u in band)
                primitive_checks+=1
            previous,oldh,oldr,oldruns=band,h,r,runs
    maximum_checks=selection_checks=0
    for h in pratt_word(256):
        v=h
        factors=0
        for p in (2,3):
            while v%p==0:
                factors+=1
                v//=p
        assert v==1
        assert max(affine_band(h))<=h*(1+4*factors)
        maximum_checks+=1
    for B in (256,1024,4096,16384):
        t=log2(B)
        X=B/(2*(1+4*t))
        selected=[]
        a=0
        while 2**a<=X:
            d=0
            while 2**a*3**(d+1)<=X:
                d+=1
            h=2**a*3**d
            assert X/3<h<=X
            assert max(affine_band(h))<B/2
            selected.append(h)
            a+=1
        assert len(set(selected))==len(selected)
        selection_checks+=1
    print(f'PASS: {transitions} exact run transitions, {lifts} uniform residue lifts, '
          f'{active} active-increment checks, {primitive_checks} primitive-band identities')
    print(f'{maximum_checks} full-band maximum checks, {selection_checks} disjoint-birth selections')
    print('Divergence is analytic; no finite-rate extrapolation or actual-cost lower claim.')


if __name__=='__main__':
    main()
