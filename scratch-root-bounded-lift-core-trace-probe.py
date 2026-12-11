"""Test central numerical-key trace agreement without a pass-count margin.

Discovery experiment only. All arrays are initialized once, literal finite
insertion compared with the read-only periodic affine kernel at checkpoints.
"""
from pathlib import Path
from math import gcd
import json
import random
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent


def literal(a,q):
    b=a[:];W=0
    for i in range(q,len(a)):
        key=b[i];j=i
        while j>=q and b[j-q]>key:
            b[j]=b[j-q];j-=q;W+=1
        b[j]=key
    return b,W


def inverse(v):
    d=len(v);out=[None]*d
    for r,x in enumerate(v):
        a=(r+x)%d
        assert out[a] is None
        out[a]=-x
    return out


def main():
    rng=random.Random(34520261014);histories=passes=keys=0
    for d in [2,3,4,5,8,16]:
        for _ in range(50):
            lifts=[rng.randrange(-8,9) for _ in range(d)]
            v=[d*a-sum(lifts) for a in lifts]
            V=max(map(abs,v))
            if not V:continue
            n=4*V+2*d+3
            finite=[i+v[i%d] for i in range(n)]
            assert len(set(finite))==n
            original=v[:]
            word=[rng.randrange(1,n+3) for _ in range(60)]+[1]
            for q in word:
                finite,w=literal(finite,q)
                v,periodFee,_=step(v,q)
                u=inverse(v)
                positions={a:i for i,a in enumerate(finite)}
                for a in range(V,n-V):
                    assert a in positions
                    assert positions[a]==a+u[a%d],(d,n,q,a,V,original,v)
                    keys+=1
                passes+=1
            histories+=1
    result=dict(histories=histories,actualCheckpoints=passes,centralOriginalKeyCoordinates=keys,
                scope='Finite literal probe of all-time central numerical-key agreement; analytic proof not yet registered.')
    (ROOT/'scratch-root-bounded-lift-core-trace-probe.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result),flush=True)


if __name__=='__main__':main()
