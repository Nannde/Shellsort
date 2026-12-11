"""Exact finite audit of the all-size harmonic primal/dyadic dual bounds.

No LP solver. Poonen's asymptotic premise is NOT tested at finite N.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def states(n):
    full=(1<<n)-1
    for m in range(1<<(n-1)):
        S=(m<<1)|1
        if S&2:continue
        positives=S&~1
        while positives:
            bit=positives&-positives;g=bit.bit_length()-1
            if ((S<<g)&full)&~S:break
            positives^=bit
        else:yield S


def fundamental(S,n):
    return [g for g in range(1,n) if not(S>>g&1)
            and all(h>=n or S>>h&1 for h in (2*g,3*g))]


def pair_count_witness(S,n):
    holes=[g for g in range(1,n) if not S>>g&1]
    top=max(holes);fg=fundamental(S,n)
    if top<24:
        assert len(fg)*24>=top
        return 0
    a,eps=divmod(top,2);b=(a-2)//3
    picked=[]
    for i in range(1,b+1):
        u,v=a-i,a+eps+i
        assert u+v==top and (u in holes or v in holes)
        x=u if u in holes else v
        y=max(h for h in holes if h%x==0)
        assert y in fg and y in (u,2*u,v)
        picked.append(y)
    assert len(set(picked))==b and 12*b>=top
    assert len(fg)*24>=top
    return len(picked)


def close(S,g,n):
    mask=(1<<n)-1
    while g<n:S=(S|S<<g)&mask;g*=2
    return S


def main():
    count=0;pairwitnesses=0
    for n in range(2,21):
        z=[F(0)]+[min(F(1),F(24,g)) for g in range(1,n)]
        for S in states(n):
            fg=fundamental(S,n);top=max(g for g in range(1,n) if not S>>g&1)
            assert len(fg)*24>=top
            assert sum(z[g] for g in fg)>=1
            pairwitnesses+=pair_count_witness(S,n);count+=1
    # Large cofinite classes exercise the actual nontrivial F>=24 branch.
    larger=[]
    for n in (32,64,128,257,1024):
        targetsets=[[n//2,n//2+1],[2,n-1 if n%2==0 else n-2],
                    [7,11],[n//3,n//3+2],[n-1]]
        for gens in targetsets:
            S=1
            for g in gens:S=close(S,g,n)
            if S&2:continue
            fg=fundamental(S,n);top=max(g for g in range(1,n) if not S>>g&1)
            pairwitnesses+=pair_count_witness(S,n)
            assert sum(min(F(1),F(24,g)) for g in fg)>=1
            larger.append(dict(n=n,generators=gens,frobenius=top,fundamental_count=len(fg)))
    prices=[]
    for n in [2,8,20,24,25,32,64,128,1024,4096]:
        primal=sum((n-g)*min(F(1),F(24,g)) for g in range(1,n))
        assert primal<=24*n*sum(F(1,g) for g in range(1,n))
        cuts=[];loads=[0]*n;a=1
        while 2*a<=n:
            cut=list(range(a,2*a));weight=n-(2*a-1)
            S=sum(1<<i for i in [0]+list(range(2*a,n)))
            assert fundamental(S,n)==cut and weight>0
            for g in cut:loads[g]+=weight
            cuts.append(dict(cut=cut,weight=weight));a*=2
        assert all(loads[g]<=n-g for g in range(1,n))
        dual=sum(r['weight'] for r in cuts)
        assert dual<=primal
        prices.append(dict(n=n,explicit_primal=str(primal),dyadic_dual=dual,
                           dual_cuts=len(cuts)))
    result=dict(status='PASS',all_proper_semigroups=count,
                distinct_pair_witnesses=pairwitnesses,large_cases=larger,prices=prices,
                scope='Harmonic primal and dyadic dual only; no finite verification of classical asymptotic lower')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',all_proper_semigroups=count,
                         distinct_pair_witnesses=pairwitnesses,large_cases=len(larger),prices=prices)))


if __name__=='__main__':main()
