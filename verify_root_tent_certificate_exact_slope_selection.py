"""Independent exact-slope selection against direct full tent admission.

No constructor/kernel/old verifier. Bounded a exhaustive checks plus the
analytic monotonicity proof carry the unbounded slope statement.
"""
from math import gcd
from pathlib import Path
import random
import json


def source(k,D,t,a,b):
    f=[min(a*((t*u)%D),b*(D-(t*u)%D)) for u in range(D)]
    S=sum(f)
    return [k*(D*f[r//k]-S) for r in range(k*D)]


def shifts(g,k,D,t):
    z,e=divmod(g,k)
    return {(t*z)%D} if not e else {(t*z)%D,(t*(z+1))%D}


def main():
    rng=random.Random(35620261014)
    stats=dict(fullFamilyConfigurations=0,directSlopePairs=0,
               monotoneCapChecks=0,selectedAttainmentChecks=0,
               emptyPrefixSaturationChecks=0,sizeOrZeroCapRejections=0)
    for trial in range(240):
        k=1+trial%4;D=2+trial%7;d=k*D
        Q0=rng.choice([q for q in range(1,5*D) if gcd(q,D)==1]);q=k*Q0
        t=(-pow(Q0,-1,D))%D;a0=Q0//D+1
        maxa=a0+5;n=8*k*D*D*maxa
        old=[] if trial%12==0 else [rng.randrange(1,6*a0*d*D) for _ in range(5)]
        def cap(a):
            cmin=None
            for g in old:
                c=(g-1)//d
                for s in shifts(g,k,D,t):
                    if s and c<a*(D-s):
                        cmin=c//s if cmin is None else min(cmin,c//s)
            return cmin
        prices=[cap(a) for a in range(a0,maxa+1)]
        for left,right in zip(prices,prices[1:]):
            assert left is None or (right is not None and right<=left)
            stats['monotoneCapChecks']+=1
        C0=cap(a0)
        if C0==0:
            Lselected=0;stats['sizeOrZeroCapRejections']+=1
        else:
            b0=a0*(D-1) if C0 is None else min(C0,a0*(D-1))
            Lselected=b0*D//(a0+b0)
            v=source(k,D,t,a0,b0)
            assert all(g+v[(r+g)%d]-v[r]>0 for g in old for r in range(d))
            assert max(map(abs,v))<=k*a0*D*D<=n//8
            stats['selectedAttainmentChecks']+=1
        exact=0
        # ALL b beyond a(D-1) have the same L=D-1, so this b truncation is
        # lossless for the certificate. Direct physical orders are separate.
        for a in range(a0,maxa+1):
            for b in range(1,a*(D-1)+1):
                v=source(k,D,t,a,b)
                admit=all(g+v[(r+g)%d]-v[r]>0 for g in old for r in range(d))
                C=cap(a);assert admit==(C is None or b<=C)
                if admit:
                    L=b*D//(a+b);exact=max(exact,L)
                    assert L<=Lselected
                stats['directSlopePairs']+=1
        assert exact==Lselected
        stats['fullFamilyConfigurations']+=1
    for D in range(2,257):
        for a in range(1,17):
            b=a*(D-1)
            assert b*D//(a+b)==D-1
            if b>1:assert (b-1)*D//(a+b-1)<D-1
            assert b*D<(a+b)*D
            stats['emptyPrefixSaturationChecks']+=1
    audit=dict(scope='Exact maximization of the PROVED protected-pair certificate over all tent slopes, not actual cost maximization or final complexity theorem.',
               **stats)
    Path('scratch-root-tent-certificate-exact-slope-selection-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit),flush=True)


if __name__=='__main__':main()
