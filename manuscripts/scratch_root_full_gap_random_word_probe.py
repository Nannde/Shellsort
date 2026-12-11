"""Exact small fixed-input random-WORD costs; no average-INPUT inference."""
from functools import lru_cache
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import json,sys,time


def pass_fee(x,g):
    a=list(x);W=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g and a[j-g]>key:
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return tuple(a),W


def solve(N):
    denominator=1
    for i in range(1,N):denominator*=i
    @lru_cache(None)
    def expected(x):
        terms=[]
        for g in range(1,N):
            y,w=pass_fee(x,g)
            if w:terms.append(denominator*w+expected(y))
        if not terms:return 0
        total=sum(terms)
        assert total%len(terms)==0
        return total//len(terms)
    best=-1;witness=None
    started=time.time()
    for x in permutations(range(N)):
        value=expected(x)
        if value>best:best=value;witness=x
    answer=dict(N=N,value=str(Fraction(best,denominator)),
                float_value=best/denominator,witness=witness,
                states=expected.cache_info().currsize,seconds=time.time()-started,
                scope="max_fixed_input E_uniform_full_gap_WORD moves")
    print(json.dumps(answer),flush=True)
    return answer


if __name__=="__main__":
    ans=[solve(int(v)) for v in sys.argv[1:]]
    Path("scratch-root-full-gap-random-word-probe.json").write_text(
        json.dumps(ans,indent=2),encoding="utf-8")
