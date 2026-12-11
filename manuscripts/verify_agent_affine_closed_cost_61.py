"""Closed residue-class cost vs explicit inversion loops and cycle-wise folding."""
import itertools
import json
import math
from pathlib import Path
import random
from verify_agent_affine_coset_band_energy_61 import step


def closed(v,q):
    d=len(v);s=q%d;P=d*q;up=[0]*d;down=[0]*d;S=0
    for a in range(d):
        for r in range(1,d):
            b=(a+r*s)%d;A=v[a]-v[b]-r*q;J=max(0,-((-A)//P))
            up[a]+=J;down[b]+=J;S+=J*A-P*J*(J-1)//2
    out=[None]*d
    for a in range(d):
        t=up[a]-down[a];dest=(a+s*t)%d
        assert out[dest] is None
        out[dest]=v[a]-q*t
    assert sum(v)==sum(out)
    assert sum(x*x for x in v)-sum(x*x for x in out)==2*q*S
    return out,sum(up),S


def cycles_fold(v,q):
    d=len(v);s=q%d;g=math.gcd(s,d);T=d//g;out=[None]*d
    for a0 in range(g):
        order=[(a0+j*s)%d for j in range(T)];P=T*q
        y=[v[a]+q*j for j,a in enumerate(order)]
        R=sorted(z%P for z in y)
        assert len(set(R))==T and (sum(y)-sum(R))%P==0
        c,h=divmod((sum(y)-sum(R))//P,T)
        z=[x+c*P for x in R[h:]]+[x+(c+1)*P for x in R[:h]]
        for j,a in enumerate(order):out[a]=z[j]-q*j
    return out


def window(rng,d,scale):
    pi=list(range(d));rng.shuffle(pi)
    k=[rng.randrange(-scale,scale+1) for _ in range(d-1)];k.append(-sum(k))
    return [pi[a]-a+d*k[a] for a in range(d)]


def main():
    rng=random.Random(202610116)
    counts=dict(explicit_loop_comparisons=0,noncoprime_passes=0,divisible_passes=0,
                huge_integer_cycle_folds=0,strict_ceiling_boundaries=0)
    for d in [2,3,4,6,8,12,16,32]:
        for trial in range(48):
            v=window(rng,d,8);q=rng.randrange(1,16*d+1)
            result,L,S,K=step(v,q)
            out,LL,SS=closed(v,q)
            assert out==result==cycles_fold(v,q) and L==LL and S==SS
            counts['explicit_loop_comparisons']+=1
            counts['noncoprime_passes']+=math.gcd(q,d)>1
            counts['divisible_passes']+=q%d==0
    for d in [4,8,12,16,32]:
        for q in [1,2,3,d-1,d,d+1]:
            v=window(rng,d,10**60)
            out,L,S=closed(v,q)
            assert out==cycles_fold(v,q)
            counts['huge_integer_cycle_folds']+=1
    for P in [1,2,7,64,1009]:
        for A in range(-3*P,3*P+1):
            J=max(0,-((-A)//P))
            brute=[A-P*ell for ell in range(5) if A-P*ell>0]
            assert J==len(brute)
            assert J*A-P*J*(J-1)//2==sum(brute)
            counts['strict_ceiling_boundaries']+=1
    result=dict(all_checks_passed=True,counts=counts,seed=202610116,
                scope='exact actual periodic cost/output acceleration; no persistence theorem')
    Path('scratch-agent-affine-closed-cost-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
