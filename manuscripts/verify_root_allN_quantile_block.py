"""Independent literal and all-entry checks for quantile chain rounding."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import json, random
from scratch_root_allN_quantile_block import (
    block_input, matrix, next_gap_optimum, optimum, quantile_orders)


def entries(N,h):
    left=[len(range(r,N,h)) for r in range(h)]
    used=[0]*h;x=[0]*N
    def visit(v):
        if v==N:
            yield tuple(x);return
        for r in range(h):
            if left[r]:
                i=r+h*used[r];used[r]+=1;left[r]-=1;x[i]=v
                yield from visit(v+1)
                used[r]-=1;left[r]+=1
    yield from visit(0)


def profile(x):
    N=len(x)
    return [0]+[sum(x[i]>x[i+d] for i in range(N-d)) for d in range(1,N)]


def insert(x,word):
    a=list(x);W=C=0
    for g in word:
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
    return tuple(a),W,C


def check_round(x,h,audit):
    N=len(x);f=profile(x)
    terms=quantile_orders(x,h)
    assert sum(p for p,o in terms)==1
    average=[Fraction(0)]*N
    for p,o in terms:
        b=block_input(N,h,o);g=profile(b)
        for d in range(1,N):average[d]+=p*g[d]
    assert all(f[d]<=average[d] for d in range(1,N)),(N,h,x,f,average)
    audit["all_distance_rounding_inequalities"]+=N-1
    audit["common_quantile_entries"]+=1


def main():
    a=Counter();rng=random.Random(476)
    for N in range(2,9):
        for h in range(1,N):
            targetmax=[0]*N
            for x in entries(N,h):
                check_round(x,h,a)
                f=profile(x)
                for g in range(1,N):
                    targetmax[g]=max(targetmax[g],sum(f[d] for d in range(g,N,g)))
                a["all_tiny_held_entries"]+=1
            for g in range(1,N):
                z=next_gap_optimum(N,h,g)
                assert z["status"]=="EXACT" and z["value"]==targetmax[g]
                y,W,C=insert(z["witness"],(g,))
                assert W==z["value"]
                entry,W0,C0=insert(z["original_witness"],(h,))
                assert entry==z["witness"] and W0==C0==z["first_pass_ceiling"]
                _,W1,C1=insert(z["original_witness"],(h,g))
                assert W1==z["first_two_pass_moves"]
                assert W1<=C1<=W1+N-g
                a["independent_all_entry_optima"]+=1
                a["same_original_two_pass_attainers"]+=1
    # Small unrestricted originals establish the paid-prefix maximum directly.
    for N in range(2,8):
        originals=list(permutations(range(N)))
        for h in range(1,N):
            for g in range(1,N):
                expected=next_gap_optimum(N,h,g)["first_two_pass_moves"]
                assert max(insert(x,(h,g))[1] for x in originals)==expected
                a["all_original_two_pass_optima"]+=1
    # Larger genuine unequal-length states and arbitrary jointly weighted fees.
    for trial in range(300):
        h=rng.randrange(2,11);N=rng.randrange(2*h,14*h+1)
        x=list(range(N));rng.shuffle(x)
        for r in range(h):x[r::h]=sorted(x[r::h])
        x=tuple(x);check_round(x,h,a)
        weights={d:rng.randrange(5) for d in range(1,N)}
        M=matrix(N,h,weights)
        for j in range(8):
            o=list(range(h));rng.shuffle(o)
            b=block_input(N,h,o);f=profile(b)
            literal=sum(weights[d]*f[d] for d in weights)
            pos={r:i for i,r in enumerate(o)}
            actual=sum(M[r][s] for r in range(h) for s in range(h) if pos[r]>pos[s])
            assert literal==actual
            a["independent_weighted_matrix_checks"]+=1
        opt=optimum(N,h,weights)
        assert opt["status"]=="EXACT"
        assert sum(weights[d]*profile(x)[d] for d in weights)<=opt["value"]
        assert sum(weights[d]*profile(opt["witness"])[d] for d in weights)==opt["value"]
        a["larger_joint_weighted_optima"]+=1
    assert optimum(100,30,{1:1},state_limit=1000)==dict(status="UNKNOWN",reason="state limit")
    try:
        quantile_orders((3,1,2,0),2)
    except ValueError:
        a["illegal_entry_rejected"]+=1
    else:raise AssertionError("unsorted entry accepted")
    # The theorem is static: a full suffix need not have a block maximizer.
    x=(2,0,4,1,5,3);N=6;h=2
    assert all(x[i]<x[i+h] for i in range(N-h))
    assert insert(x,(3,1))[1]==5
    assert max(insert(block_input(N,h,o),(3,1))[1]
               for o in permutations(range(h)))==4
    a["sequential_scope_boundary"]+=1
    out=dict(scope="all-N static nonnegative distance energy and paid first two passes",
             leanVerified=False,**dict(a))
    Path("scratch-root-allN-quantile-block-audit.json").write_text(
        json.dumps(out,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(out,ensure_ascii=False),flush=True)


if __name__=="__main__":main()
