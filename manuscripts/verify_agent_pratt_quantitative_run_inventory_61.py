"""Exact finite stopped-martingale audits, not an asymptotic benchmark."""

from fractions import Fraction
from math import log2
from verify_agent_pratt_primitive_affine_bands_61 import least_power_above


def audit(p,ell,M,N):
    # Each tuple contains (residue, Z, active count, elapsed, exited, probability).
    states=[(c,Fraction(ell if c==1 else 0),0,0,c!=1,Fraction(1,ell))
            for c in range(ell)]
    runs=[[1] if c==1 else [] for c in range(ell)]
    oldr=ell
    checks=0
    for a in range(1,N+1):
        h=p**a
        r=least_power_above(h,ell)
        m=r//oldr
        mu=Fraction(h,r)
        newruns=[[] for _ in range(r)]
        for c,run in enumerate(runs):
            for j in range(m):
                residue=c+j*oldr
                phase=[v for v in run if v%r==residue]
                target=p*residue%r
                newruns[target]=sorted(p*v+t*r for v in phase for t in range(p))
        nextstates=[]
        for c,z,active,elapsed,exited,prob in states:
            if exited:
                nextstates.append((c,z,active,elapsed,exited,prob))
                continue
            L=len(runs[c])
            isactive=m>1 and L%m!=0
            zz=[]
            for j in range(m):
                target=p*(c+j*oldr)%r
                znew=Fraction(len(newruns[target]),1)/mu
                assert abs(znew-z)<6
                if isactive:
                    assert abs(znew-z)>=Fraction(2,3)
                zz.append(znew)
                aa=active+isactive
                tt=elapsed+1
                done=znew==0 or znew>=M
                assert tt<=2*(log2(M)+3)*(aa+1)
                nextstates.append((target,znew,aa,tt,done,prob/m))
                checks+=1
            assert sum(zz)/m==z
            variance=sum((v-z)**2 for v in zz)/m
            assert variance>=(Fraction(4,9) if isactive else 0)
        states=nextstates
        runs=newruns
        oldr=r
        mean=sum(prob*z for _,z,_,_,_,prob in states)
        square=sum(prob*z*z for _,z,_,_,_,prob in states)
        acts=sum(prob*active for _,_,active,_,_,prob in states)
        time=sum(prob*elapsed for _,_,_,elapsed,_,prob in states)
        assert mean==1
        assert square<=M+6
        assert acts<=Fraction(9,4)*(M+6)
        assert time<=2*(log2(M)+3)*(float(Fraction(9,4)*(M+6))+1)
    return checks


def main():
    cases=checks=0
    for p,ell in ((2,3),(3,2)):
        for M in (4,8,16):
            for N in (4,7,10):
                checks+=audit(p,ell,M,N)
                cases+=1
    print(f'PASS: {cases} exact stopped trees and {checks} branch audits; '
          'bounded increments, active variances, calendar time, stopped means/squares')
    print('Matching rate is proved analytically, without random sampling or numerical rate fit.')


if __name__=='__main__':
    main()
