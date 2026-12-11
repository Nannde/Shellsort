"""Exact auxiliary-claim audit; not an actual-move theorem counterexample."""
import itertools,json,math
from fractions import Fraction
from pathlib import Path


def representations(value,gaps):
    return [v for v in itertools.product(*(range(value//h+1) for h in gaps))
            if sum(a*h for a,h in zip(v,gaps))==value]


def main():
    reps=representations(8,(5,4,1));minimum=min(map(sum,reps))
    winners=[v for v in reps if sum(v)==minimum]
    assert winners==[(0,2,0)]
    replacement=(1,0,0)
    assert sum(a*h for a,h in zip(replacement,(5,4,1)))==5
    assert not Fraction(2)<Fraction(5,4)
    validchecks=0
    for gaps in ((5,4,1),(6,4,1),(8,5,2,1),(9,6,3,1)):
        for amount in range(1,25):
            reps=representations(amount,gaps);best=min(map(sum,reps))
            for v in reps:
                if sum(v)!=best:continue
                for j in range(1,len(gaps)):
                    assert v[j]<gaps[j-1]//math.gcd(gaps[j-1],gaps[j])
                    validchecks+=1
    inputs=arrays=0
    for n in range(2,8):
        gaps=tuple(range(n-1,0,-1));seen=set()
        for values in itertools.permutations(range(n)):
            positions=[values.index(key) for key in range(n)]
            minor=[]
            for key,pos in enumerate(positions):
                disp=pos-key
                coeff=[0]*(n-1)
                if disp:
                    coeff[gaps.index(abs(disp))]=1 if disp>0 else -1
                assert sum(c*h for c,h in zip(coeff,gaps))==disp
                assert all(abs(c)<Fraction(n if j==0 else gaps[j-1],h)
                           for j,(c,h) in enumerate(zip(coeff,gaps)))
                minor.extend(coeff)
            assert sum(abs(c) for c in minor)<=n
            assert tuple(minor) not in seen
            seen.add(tuple(minor));inputs+=1
        assert len(seen)==math.factorial(n);arrays+=len(seen)
        ratios=sum((Fraction(n if j==0 else gaps[j-1],h) for j,h in enumerate(gaps)),Fraction())
        assert ratios==n-1+sum((Fraction(1,j) for j in range(1,n)),Fraction())
    result=dict(unique_minimum=dict(gaps=[5,4,1],displacement=8,coefficients=winners[0],coin_count=minimum),
                replacement_value=5,gcd_bound_checks=validchecks,
                fullword_permutation_minor_arrays=arrays,
                fullword_all_claim2ii_checks_passed=True,all_checks_passed=True)
    Path('scratch-agent-vitanyi-minor-proof-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
