"""Independent count and constant-density audit of minimum same-sign coins."""
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import json, math

def min_coins(amount,gaps):
    dp=[0]+[amount+1]*amount
    witnesses=[()]+[None]*amount
    for v in range(1,amount+1):
        for q in gaps:
            if q<=v and dp[v-q]+1<dp[v]:
                dp[v]=dp[v-q]+1;witnesses[v]=witnesses[v-q]+(q,)
    return dp[amount],tuple(sorted(witnesses[amount]))

checks=0
for n in range(2,9):
    gaps=tuple(range(n-1,0,-1));seen=set();event=total=0
    ratios=sum((Fraction(j+1,j) for j in range(1,n)),Fraction())
    assert ratios==n-1+sum((Fraction(1,j) for j in range(1,n)),Fraction())
    for x in permutations(range(n)):
        pos=[0]*n
        for j,a in enumerate(x):pos[a]=j
        # Store signed (one-coin gap), not agent's flattened array.
        signed=tuple(pos[a]-a for a in range(n))
        assert signed not in seen;seen.add(signed)
        cost=sum(min_coins(abs(v),gaps)[0] for v in signed)
        assert cost==sum(v!=0 for v in signed)<=n
        assert tuple(a+signed[a] for a in range(n))==tuple(pos)
        checks+=1
    assert len(seen)==math.factorial(n)
assert min_coins(8,(5,4,1))==(2,(4,4))
assert 2>=Fraction(5,4)
assert 5-2*4==-3
# Exact moments for event X=#{a: position(a)=a+8}.
momentchecks=0
for n in list(range(16,401))+[1000,10000,1000000]:
    m=n-8;ex=Fraction(m,n)
    ex2=ex+Fraction(m*(m-1),n*(n-1))
    lower=ex*ex/ex2
    assert lower>=Fraction(1,4)
    momentchecks+=1
# Direct event enumeration for offset 2 gives identical general formula.
for n in range(3,9):
    vals=[sum(x.index(a)==a+2 for a in range(n-2)) for x in permutations(range(n))]
    m=n-2
    assert Fraction(sum(vals),len(vals))==Fraction(m,n)
    assert Fraction(sum(v*v for v in vals),len(vals))==Fraction(m,n)+Fraction(m*(m-1),n*(n-1))
    assert Fraction(sum(v>0 for v in vals),len(vals))>=Fraction(m,n)**2/(Fraction(m,n)+Fraction(m*(m-1),n*(n-1)))
    momentchecks+=1
result=dict(fullword_arrays=checks,constant_density_moment_checks=momentchecks,
            claim2_minimum=[4,4],claim2_event_density_lower='1/4 for n>=16',all_checks_passed=True)
Path('scratch-vitanyi-root-audit.json').write_text(json.dumps(result,indent=2),encoding='utf8')
print(json.dumps(result))
