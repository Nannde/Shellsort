"""Independent weighted head-character witness and inverse-gap price tradeoff.

Small residue spectra are computed directly; pigeonhole witness uses exact
integer torus bins. High-precision scalar checks support the analytic
uniform r optimization; no floating observations are treated as proofs.
"""
from itertools import product
from fractions import Fraction
from math import sin,pi,log,sqrt,floor
from decimal import Decimal,localcontext
from pathlib import Path
import random
import json


def integer_root(n,r):
    low=1;high=n+1
    while high-low>1:
        mid=(low+high)//2
        if mid**r<=n:low=mid
        else:high=mid
    return low


def witness(m,gaps):
    R=len(gaps)
    if R==0:return 1,1
    Q=integer_root(m-1,R)
    buckets={}
    for t in range(m):
        key=tuple((Q*((t*g)%m))//m for g in gaps)
        if key in buckets:
            u=t-buckets[key]
            assert 1<=u<m
            for g in gaps:
                phase=(u*g)%m
                assert min(phase,m-phase)*Q<m
            return u,Q
        buckets[key]=t
    raise AssertionError('Q^R<m forces a repeated bin')


def direct_gap(m,groups,weights):
    best=2
    for t in range(1,m):
        energy=sum(float(w)*sum(sin(pi*((t*g)%m)/m)**2 for g in group)/len(group)
                   for group,w in zip(groups,weights))
        best=min(best,2*energy)
    return best


def main():
    rng=random.Random(330)
    cases=phase_coordinates=tail_cases=0
    for m in range(2,101):
        for _ in range(12):
            J=rng.randrange(0,6);r=rng.randrange(1,9);kappa=rng.randrange(1,4)
            groups=[rng.sample(range(m),min(m,rng.randrange(1,kappa*r+1))) for _ in range(J+1)]
            raw=[Fraction(1,2**k*(k+1)**2) for k in range(J+1)]
            weights=[w/sum(raw) for w in raw]
            lam=direct_gap(m,groups,weights)
            for K in range(J+1):
                gaps=[g for group in groups[:K+1] for g in group]
                u,Q=witness(m,gaps)
                tail=sum(weights[K+1:])
                assert tail<=Fraction(1,2**K)
                energy=2*sum(float(w)*sum(sin(pi*((u*g)%m)/m)**2 for g in group)/len(group)
                             for group,w in zip(groups,weights))
                upper=2*pi*pi/(Q*Q)+2*float(tail)
                assert energy<=upper+1e-11 and lam<=energy+1e-11
                assert Q>=((m-1)**(1/len(gaps)))/2-1e-12
                cases+=1;phase_coordinates+=len(gaps);tail_cases+=1
    scalar_cases=0;rows=[]
    with localcontext() as ctx:
        ctx.prec=70
        ln2=Decimal(2).ln()
        # M=8pi²+8C0 safely enlarged to 88 for C0=1 using pi²<10.
        M=Decimal(88)
        for L in (Decimal(1),Decimal(8),Decimal(100),Decimal(10000),Decimal(10)**8):
            for kappa in (1,2,4):
                c=ln2*ln2*Decimal(2).exp()/(Decimal(4)*kappa*M)
                for r in (1,2,5,10,100,1000,100000,10**9):
                    x=(L/(kappa*r)).sqrt()
                    price=Decimal(r)/2 if x<1 else Decimal(r)*(ln2*x).exp()/M
                    assert price>=c*L
                    scalar_cases+=1
        # Actual optimized upper proxy based only on allowable analytic lambda
        # envelope remains linear in L even when r is much smaller or larger.
        for h in (8,16,32,64,128,256,512,1024,2048):
            L=Decimal(h)*ln2
            best=None;bestr=None
            for r in range(1,8*h+1):
                x=(L/r).sqrt()
                upper=min(Decimal(2),M*(-ln2*x).exp())
                price=Decimal(r)/upper
                if best is None or price<best:best=price;bestr=r
            rows.append(dict(log2_anchor=h,analytic_proxy_best_r=bestr,
                             analytic_proxy_min_price_per_ln_anchor=str(best/L)))
    # Constant gap can be supplied with O(log m) distinct generators. These
    # finite selections calibrate the optimization; analytic existence is in note.
    calibration=[]
    for m in (32,64,128,256):
        r=min(m,int(8*log(2*m))+1)
        found=None
        for _ in range(40):
            group=rng.sample(range(m),r)
            lam=direct_gap(m,[group],[Fraction(1)])
            if lam>=.5:found=lam;break
        assert found is not None
        calibration.append(dict(modulus=m,distinct_generators=r,actual_gap=found,
                                r_over_gap=r/found))
    result=dict(exact_integer_head_pigeonhole_and_spectral_checks=cases,
                exact_head_character_phase_coordinates=phase_coordinates,
                geometric_weight_tail_checks=tail_cases,
                high_precision_uniform_count_price_checks=scalar_cases,
                optimized_analytic_envelope_rows=rows,
                distinct_constant_gap_calibrations=calibration,passed=True,
                scope='Static weighted residue-spectrum inverse-gap stage certificate has unavoidable r/lambda >=c log m under comparable old-band counts and geometric weight tail, even optimizing every phase count. Dyadic wholeword certificate hence Omega(N log^2 N); this is proof-price obstruction, not actual-input lower or exclusion of amortized/random-common-word methods.')
    Path('scratch-root-spectral-price-optimization-barrier-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k not in (
        'optimized_analytic_envelope_rows','distinct_constant_gap_calibrations')},ensure_ascii=False))


if __name__=='__main__':main()
