"""Exact continuum identities and same-model mesh dynamics, not discrete arrays."""
from fractions import Fraction as F
import json
from pathlib import Path


def change(A,B,q):
    if A<=q:return A
    return (A*(q-B)+2*q*B)/(2*A+B-q)


def energy(A,B):return (A*B/(A+B))**2/12


def main():
    counts=dict(exact_reflection_identities=0,exact_inverse_four=0,
                robust_interval_states=0,exact_involution_states=0,
                same_model_bands=0,same_model_regular_passes=0)
    for aa in range(101,201):
        for bb in range(5,201,5):
            A=F(aa,100);B=F(bb,100);q=F(1)
            out=change(A,B,q)
            assert 0<out<q
            assert (out-q)/(out+B)==-(A-q)/(A+B)
            assert 1/(out+B)==2/(B+q)-1/(A+B)
            assert q-out<=(A-q)
            D=B*(A-1)/(A+B)
            rho=1/(A-1)+2/(1+B)
            assert 0<D<1 and (1-rho**-1)==out
            assert rho*D+(1-D)/(1+B)==1
            counts['exact_reflection_identities']+=1
            if B<=1:
                assert energy(A,B)<=4*energy(out,B)
                counts['exact_inverse_four']+=1
    for xx in range(40,101):
        for bb in range(90,111):
            x=F(xx,100);b=F(bb,100)
            new=change(2*x,b,F(1))
            assert F(2,5)<=new<=1
            counts['robust_interval_states']+=1
    for xx in range(50,101):
        x=F(xx,100)
        new=change(2*x,F(1),F(1))
        back=change(2*new,F(1),F(1))
        assert back==x
        counts['exact_involution_states']+=1
    assert energy(F(2,5),F(9,10))-energy(F(2,5),F(11,20))>F(1,1024)

    # Numerically follow one persistent continuum state, retaining BOTH physical slopes.
    # q=.5 is an ideal scalar negative anchor; it is not a literal divisible Shellsort gap.
    A=B=1.;r=128;delta=.5/r;minreserve=1.;minA=1.;maxA=0.
    for band in range(2048):
        assert .4-1e-12<=A<=1+1e-12 and .9<=B<=1.1
        initial=energy(A,B);old=1.
        for j in range(1,r+1):
            q=1-j*.5/r
            B=change(B,A,q)
            assert q-delta-1e-10<=B<=q+1e-10
            old=q;counts['same_model_regular_passes']+=1
        reserve=initial-energy(A,B)
        assert reserve>1/1024
        minreserve=min(minreserve,reserve)
        A=change(A,B,.5)
        A*=2;B*=2
        minA=min(minA,A);maxA=max(maxA,A)
        counts['same_model_bands']+=1
    result=dict(all_checks_passed=True,counts=counts,minimum_model_reserve=minreserve,
                normalized_rising_range=[minA,maxA],final_slopes=[A,B],
                scope='continuum identities and persistent model state; no discrete tracking theorem')
    Path('scratch-agent-continuum-triangle-reflection-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
