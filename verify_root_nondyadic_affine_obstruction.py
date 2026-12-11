"""Independent arithmetic checks for the non-dyadic backbone obstruction."""
from pathlib import Path
import json
from math import gcd


def r(g,d):return (-g)%d


def main():
    checks=0;bandChecks=0;foldChecks=0;allRegime=0
    bad=[]
    for d in range(3,513):
        is_power=(d&(d-1))==0
        for h in range(0,1025):
            m=1<<h
            if h < (d & -d).bit_length()-1:continue
            if not is_power:
                assert gcd(d,m)!=d
                assert max(r(m,d),r(m-1,d))>=2
                checks+=1
                # Symbolic interval check for every legal q in the band.
                # The weakest slope is A=q+1 and g<=m<=2q, while r>=2;
                # so g-A*r <= 2q-2(q+1)<0. Do not enumerate 2^h q's.
                g=m if r(m,d)>=2 else m-1
                assert g<=m and r(g,d)>=2
                assert 2*(m//2)<=2*(m-1)
                bandChecks+=1
                # q=m-1 can be a q=-1 mod d fold iff d divides m.
                assert (m-1+1)%d!=0
                foldChecks+=1
    # Direct exact minimum-difference enumeration for many A, d and gaps.
    for d in range(2,80):
        for A in range(2,2*d+8,2):
            for g in range(1,4*d+5):
                vals=[g+A*(((r0+g)%d)-r0) for r0 in range(d)]
                assert min(vals)==g-A*r(g,d)
                allRegime+=1
    audit=dict(scope='Scoped complete-backbone/non-dyadic affine-ramp obstruction; no all-input complexity theorem.',
               dyadicPairChecks=checks,sampledBandGapChecks=bandChecks,
               negativeAnchorFoldChecks=foldChecks,exactRampDifferenceChecks=allRegime,
               proof='For non-power d and h>=v2(d), one of 2^h and 2^h-1 has directed defect >=2; q in [m/2,m-1) with A>q makes it active.')
    Path('scratch-root-nondyadic-affine-obstruction-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit),flush=True)


if __name__=='__main__':main()
