"""Root independent acceptance audit of the new small-k parameter package.

Does not import agent code or old checkers. A finite audit of exact constants
and combinatorics, not a replacement for the large-sieve/monotonicity proof.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path
import json


def main():
    D,T,H=2**20,2**26,2**30
    eps=F(1,16);delta=F(1,2)-F(1,T)
    P=25;lam=51;kap=128*lam+5
    a=F(16*lam*(4*20+10),D)
    low=F(D*P,H)+2*(1+eps)*F(D,T)
    assert low==F(59,1024)<eps
    records=[];histories=0
    for k,L,eta,rho,A in [(3,4,F(1,512),F(121,200),2**57),
                           (4,3,F(1,64),F(5,8),2**54)]:
        assert P==2*L*k+1 and H>2*L*k*(2*L*k+1)
        actualrho=(1+eps)*(1-delta)+a+eta
        noise=(1+eps)*4*delta*F(T**4,H**2)+F(kap**2,4*eta)
        bad=sum((F(comb(k,m+1))*F(m,L*k)**(m+1) for m in range(1,k)),F(0))
        group=rho**k+bad+F(k*2**47,A)
        assert actualrho<rho and noise<2**46
        assert group<(F(1,2)-F(1,H))**2
        populations=[]
        for population in range(k,26):
            failures=0;mass=comb(population,k)
            for subset in combinations(range(population),k):
                descending=sorted(subset,reverse=True)
                fail=False
                for j in range(1,k):
                    m=k-j
                    available=descending[j-1]
                    cutoff=(m*population)//(L*k)
                    if available<cutoff:
                        fail=True
                        assert sum(i<cutoff for i in subset)>=m+1
                failures+=fail;histories+=1
            exact=F(failures,mass)
            assert exact<=bad
            populations.append(dict(n=population,bad=str(exact)))
        # Head2W+2B and low tail2W+2B with safe integral sqrtA upper.
        sqrt_upper=2**29 if k==3 else 2**27
        assert sqrt_upper**2>=A
        head=k*(4*sqrt_upper+2)
        linear=4*sqrt_upper*H+2*(30*k+1)
        advertised_head=2**33 if k==3 else 2**32
        advertised_linear=2**62 if k==3 else 2**60
        assert head<=advertised_head and linear<=advertised_linear
        assert 2*H+2<=advertised_linear # N<=2H initial-small bound.
        records.append(dict(k=k,rho_actual=str(actualrho),noise=str(noise),
                            bad_bound=str(bad),group=str(group),head_bound=head,
                            linear_bound=linear,populations=populations))
    output=dict(status='PASS',subset_histories=histories,parameters=records,
                scope='independent exact parameter and event acceptance; analytical premises remain explicit')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',subset_histories=histories,
                         groups=[dict(k=r['k'],coefficient=r['group']) for r in records])))


if __name__=='__main__':main()
