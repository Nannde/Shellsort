"""Independent checks of pair-length, faster counting, literal finite coupling."""
from pathlib import Path
import json
import random
from scratch_root_fast_affine_pass import cycle_length,ordered_dominance,step

ROOT=Path(__file__).resolve().parent
def closed_step(v,q):
    d=len(v);P=d*q;U=[0]*d;D=[0]*d;S=0
    for a in range(d):
        for r in range(1,d):
            b=(a+r*q)%d;A=v[a]-v[b]-r*q
            J=max(0,(A+P-1)//P)
            U[a]+=J;D[b]+=J;S+=J*A-P*J*(J-1)//2
    out=[None]*d
    for a in range(d):
        t=U[a]-D[a];destination=(a+q*t)%d
        assert out[destination] is None
        out[destination]=v[a]-q*t
    assert sum(a*a for a in v)-sum(a*a for a in out)==2*q*S
    return out,sum(U),S


def main():
    rng=random.Random(20261011333)
    lengthchecks=dominancechecks=passes=noncoprime=literal=0
    for n in range(1,100):
        for _ in range(10):
            P=n+rng.randrange(1,1000)
            r=rng.sample(range(P),n)
            k=[rng.randrange(-50,51) for _ in range(n)]
            y=[a*P+b for a,b in zip(k,r)]
            expected=sum(abs((y[j]-y[i])//P) for i in range(n) for j in range(i+1,n))
            assert cycle_length(y,P)==expected
            count=sum(k[i]<k[j] and r[i]>r[j] for i in range(n) for j in range(i+1,n))
            assert ordered_dominance(k,r)==count
            lengthchecks+=1;dominancechecks+=1
    for d in list(range(1,25))+[32,48,64,96]:
        for _ in range(40):
            permutation=list(range(d));rng.shuffle(permutation)
            lifts=[rng.randrange(-30,31) for _ in range(d)]
            lifts[-1]-=sum(lifts)
            v=[permutation[a]-a+d*lifts[a] for a in range(d)]
            q=rng.randrange(1,10*d+1)
            fast=step(v,q);old=closed_step(v,q)
            assert fast==old,(d,q,v,fast,old)
            passes+=1
            import math
            noncoprime+=math.gcd(d,q)>1
            if d<=8 and _<5:
                # Literal q insertion on distinct raw integer keys, compare
                # output inside the proved 4V boundary radius.
                V=max(map(abs,v));n=max(64,16*(V+q+d))
                x=[i+v[i%d] for i in range(n)]
                before=x[:];W=0
                for i in range(q,n):
                    value,j=x[i],i
                    while j>=q and x[j-q]>value:
                        x[j]=x[j-q];j-=q;W+=1
                    x[j]=value
                assert all(x[i]==i+fast[0][i%d] for i in range(4*V,n-4*V))
                assert all(x[i]<x[i+q] for i in range(n-q))
                literal+=1
    # Huge integer translations remain exact without bit-length truncation.
    huge=0
    for d in [4,8,16,32]:
        for exponent in [64,128,256,512]:
            q=(1<<exponent)+rng.randrange(1,d)
            v=[d*(1<<exponent)*(a-d//2) for a in range(d)]
            mean=sum(v)//d;v=[a-mean for a in v]
            assert step(v,q)==closed_step(v,q)
            huge+=1
    result=dict(pairLengthChecks=lengthchecks,dominanceChecks=dominancechecks,
                independentlyMatchedPasses=passes,noncoprimePasses=noncoprime,
                literalProtectedOrbits=literal,hugeIntegerPasses=huge,
                scope='Exact computational interface; no sorting complexity upper.')
    (ROOT/'scratch-root-fast-affine-pass-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
