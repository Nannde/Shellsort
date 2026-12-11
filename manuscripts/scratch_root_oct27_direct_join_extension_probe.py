"""Exact N=8 all-word check of an UNPROVED extension of DJ to arbitrary Q.

At a 4/6-sorted N8 entry, even gaps4,6 are inert forever. Repeated
completed gaps are inert. After the first1 both arrays are sorted.
Thus every fee difference is represented by a permutation of a subset
of {2,3,5,7}, followed by1. Does not prove any larger-N statement.
"""
import json
from itertools import combinations,permutations
from scratch_root_oct27_direct_join_condensation import matching_patterns,sharp_bounds
from scratch_root_oct27_gray_prefix_module import execute


def run():
    n=8;gs=[2,3,5,7]
    words=[list(p)+[1] for k in range(5) for p in permutations(gs,k)]
    patterns=list(matching_patterns(4));cases=0;inputs=0
    worst={m:dict(value=-999) for m in ('moves','comparisons','total')}
    for ev in combinations(range(n),4):
        od=sorted(set(range(n))-set(ev))
        for ep in patterns:
            for op in patterns:
                x=[None]*n;x[::2]=[ev[i] for i in ep];x[1::2]=[od[i] for i in op]
                inputs+=1;y=x[:];fee=execute(y,[2])
                for Q in words:
                    a=x[:];b=y[:];ca=execute(a,Q);cb=execute(b,Q)
                    delta={m:ca[m]-cb[m]-fee[m] for m in ca}
                    delta['total']=sum(delta.values());cases+=1
                    for metric in worst:
                        if delta[metric]>worst[metric]['value']:
                            worst[metric]=dict(value=delta[metric],input=x[:],suffix=Q)
    assert tuple(worst[m]['value'] for m in ('moves','comparisons','total'))==sharp_bounds(n)
    return dict(n=n,inputs=inputs,normalized_suffixes=len(words),cases=cases,worst=worst,
                scope='exhaustive finite evidence only; arbitrary-Q extension of DJ is UNPROVED for general N')


if __name__=='__main__':
    result=run()
    with open('scratch-root-oct27-direct-join-extension-probe.json','w',encoding='utf-8') as f:
        json.dump(result,f,indent=2)
    print(json.dumps(result))
