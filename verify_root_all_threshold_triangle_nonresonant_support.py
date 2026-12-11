"""Independent finite/exact checks of triangle-excluding support existence.

No old verifier, constructor, or laboratory import. No cost upper theorem.
"""
from pathlib import Path
from fractions import Fraction
from math import gcd, prod
import random
import json


def main():
    rng=random.Random(376061)
    density_cases=cell_products=finite_necessity=parameters=characters=anchor_survivors=0
    for D in range(16,129):
        u=rng.randrange(1,D)
        while gcd(u,D)!=1:u=rng.randrange(1,D)
        for eta in [Fraction(1,64),Fraction(1,16),Fraction(1,4)]:
            h=2*D+rng.randrange(D);m=4
            lo=rng.randrange(1000)
            accepted=[int(Fraction(min((u*g)%D,D-(u*g)%D),D)<=eta)
                      for g in range(lo,lo+h)]
            rho=Fraction(sum(accepted),h)
            assert rho<=(2*eta+Fraction(1,D))*(1+Fraction(D,h))
            probs=[]
            for r in range(m):
                a=r*h//m;b=(r+1)*h//m
                assert b-a>=Fraction(h,2*m)
                probs.append(Fraction(sum(accepted[a:b]),b-a))
            mean=sum(probs)/m
            assert mean<=2*rho and prod(probs)<=mean**m
            density_cases+=1;cell_products+=1

    for d in [16,17,32,48,64]:
        for A in [32,47]:
            N=d*A
            for t in range(1,d):
                for g in range(d,2*d):
                    i=(-g)%d
                    phase=t*g%d;phase=min(phase,d-phase)
                    F_i=A*min(t*i%d,d-t*i%d)//d
                    F_j=0  # i+g has physical residue0.
                    assert F_i-F_j==A*phase//d and i+g<N
                    Xdrop=g+d*(F_j-F_i)
                    c=(g-1)//d
                    assert (Xdrop>=1)==(A*phase//d<=c)
                    finite_necessity+=1

    for R in [256,257,512,1024]:
        for J in range(4,66,2):
            N=R**J;T=256*R*R
            assert 36*R*R<T
            union=sum(Fraction(1,R**(2*j)) for j in range(1,J-1))
            assert union<Fraction(1,R*R-1)<1
            for j in range(1,J-1):
                h=R**j;m=4*j
                assert h>=2*m and 2*h<=N//2
                assert R**(j-1)+1<=h
            low=1+2*(J-2)**2;high=1+2*J*(J-2)
            assert 1+sum(4*k-2 for k in range(1,J-1))==low
            assert 1+sum(4*k+2 for k in range(1,J-1))==high
            parameters+=1

    large_rows=[];support_rows=[]
    R=256;J=6;N=R**J;T=256*R*R
    for experiment in range(3):
        S={1}
        for k in range(1,J-1):
            h=R**k;m=4*k
            S.update([h,h+1])
            for r in range(m):
                lo=h+r*h//m;hi=h+(r+1)*h//m
                S.add(rng.randrange(lo,hi))
        assert 1+2*(J-2)**2<=len(S)<=1+2*J*(J-2)
        support_rows.append(dict(experiment=experiment,support=sorted(S),
                                 scope='Selected-period checks only, not an explicitly all-period verified realization'))
        for d in [65536,65537,131071,131072,131073,262143,262144]:
            assert d*T<=N
            j=1;h=R
            while h<d:j+=1;h*=R
            band=[g for g in S if h<=g<2*h]
            assert h in band and h+1 in band and 2*h+d<N
            surviving=[];anchor_count=0
            for t in range(1,d):
                characters+=1
                anchors=True
                for g in [h,h+1]:
                    phase=t*g%d;phase=min(phase,d-phase)
                    if T*phase//d>(g-1)//d:
                        anchors=False;break
                if not anchors:continue
                anchor_count+=1;anchor_survivors+=1
                D=d//gcd(t,d)
                assert 3*R*D>T
                reject=False
                for g in band:
                    phase=t*g%d;phase=min(phase,d-phase)
                    if T*phase//d>(g-1)//d:
                        reject=True;break
                if not reject:surviving.append(t)
            assert not surviving
            large_rows.append(dict(experiment=experiment,d=d,band=j,
                                   anchorSurvivors=anchor_count,allBandSurvivors=surviving,
                                   scope='EVERY character at this SELECTED period; other periods analytic only'))

    audit=dict(scope='Exact density/AM-GM and represented-residue tests support analytic '
                     'ALL-period probabilistic existence. Selected finite periods exhaustive; no cost upper.',
               leanVerified=False,modularDensityCases=density_cases,
               exactStratifiedProductChecks=cell_products,
               finiteRepresentedResidueChecks=finite_necessity,
               supportProbabilityParameterCases=parameters,
               selectedLargePeriodCases=len(large_rows),allCharactersAtSelectedPeriods=characters,
               anchorAdmittedCharacters=anchor_survivors,rows=large_rows,supportRows=support_rows)
    Path('scratch-root-all-threshold-triangle-nonresonant-support-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k not in ['rows','supportRows']},ensure_ascii=False))


if __name__=='__main__':main()
