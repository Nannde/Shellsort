"""Strict support counting and the mandatory-anchor equality correction."""
import itertools
import json
from pathlib import Path
from verify_agent_affine_closed_cost_61 import cycles_fold


def shape(v):
    d=len(v);delta=[v[(a+1)%d]-v[a] for a in range(d)]
    signs=[1 if x>0 else -1 for x in delta if x]
    peaks=sum(signs[a]!=signs[(a+1)%len(signs)] for a in range(len(signs)))//2 if signs else 0
    return delta,sum(x>0 for x in delta),sum(x<0 for x in delta),peaks


def main():
    counts=dict(affine_candidates=0,positive_strict_checks=0,positive_equality_checks=0,
                negative_equality_checks=0,reflected_endpoint_examples=0)
    for d in [3,4,5]:
        for pi in itertools.permutations(range(d)):
            for prefix in itertools.product(range(-2,3),repeat=d-1):
                k=(*prefix,-sum(prefix));v=[pi[a]-a+d*k[a] for a in range(d)]
                counts['affine_candidates']+=1
                delta,up,down,peaks=shape(v)
                if peaks!=1:continue
                for q in [d+1,3*d+1]:
                    if min(delta)>=-2*q:
                        out=cycles_fold(v,q);new=shape(out)[2]
                        K=sum(x==-2*q for x in delta)
                        assert new>=down-K
                        counts['positive_equality_checks']+=1
                        if not K:
                            assert new>=down;counts['positive_strict_checks']+=1
                for q in [d-1,3*d-1]:
                    if max(delta)<=2*q:
                        out=cycles_fold(v,q);new=shape(out)[1]
                        K=sum(x==2*q for x in delta)
                        assert new>=up-K
                        counts['negative_equality_checks']+=1
    for L in range(1,25):
        q=4*L-1;v=[0,0,-q,q];delta,up,down,peaks=shape(v)
        assert peaks==1 and up==1
        assert all(v[(1-a)%4]==-v[a] for a in range(4))
        assert max(delta)<=2*q and min(delta)>=-(q+1)
        assert cycles_fold(v,q)==[0]*4
        counts['reflected_endpoint_examples']+=1
    result=dict(all_checks_passed=True,counts=counts,
                scope='strict support and equality correction; no amplitude or long-word lower')
    Path('scratch-agent-affine-strict-support-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
