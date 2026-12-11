"""Independent integer first-fold checks and literal ordinary source histories."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import json,random
from scratch_root_binary_first_fold_branching import (
    ancestry,profile,normal_word,area_lower,common_source,step,lifted_source,
    even_barrier_source,even_barrier_lower)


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


def complement_bit_reverse(H):
    return tuple(2**H-1-int(f"{i:0{H}b}"[::-1],2) for i in range(2**H))


def recursive_barrier_word(H,rng):
    if H==0:return ()
    n=2**H
    children=tuple(2*g for g in recursive_barrier_word(H-1,rng))
    # A legal binary merger, arbitrary order/repeats/even gaps permitted.
    merger=tuple(rng.randrange(1,n) for _ in range(rng.randrange(1,2*H+5)))+(1,)
    return children+merger


def recursive_bound(H):
    N=2**H
    return sum((N//(2**j))*area_lower(2**(j-1))["value"] for j in range(1,H+1))


def even_word(arities,rng):
    if not arities:return ()
    k=arities[0];N=1
    for r in arities:N*=r
    child=tuple(k*g for g in even_word(arities[1:],rng))
    suffix=tuple(rng.randrange(1,N) for _ in range(8))+(1,)
    return child+suffix


def main():
    A=Counter();rng=random.Random(481)
    for M in range(1,15):
        gaps=list(range(3,2*M,2))
        for mask in range(1<<len(gaps)):
            word=tuple(gaps[i] for i in range(len(gaps)-1,-1,-1) if mask>>i&1)+(1,)
            z=ancestry(M,word)
            costs=z["profile"]
            # Build counts by an independent chain following first active gap.
            expected=[]
            for e in range(M+1):
                s=e;fee=0
                while s:
                    q=next(q for q in word if q<2*s)
                    d=(s+(q-1)//2)//q
                    parent=abs(s-d*q)
                    assert parent<s
                    fee+=d;s=parent
                expected.append(fee)
            assert costs==expected
            for N in (2*M,2*M+1):
                x=common_source(N)
                y,W,C=insert(x,word)
                assert sorted(x)==list(range(N))
                assert all(x[i]<x[i+2] for i in range(N-2))
                assert y==tuple(range(N)) and W==sum(costs)
                assert W>=area_lower(M)["value"]
                A["literal_shared_original_histories"]+=1
            A["all_small_odd_subset_words"]+=1
            A["first_fold_parent_edges"]+=M
            A["geometrically_separated_branch_groups"]+=len(z["groups"])
    for N in range(2,150):
        for trial in range(18):
            raw=tuple(rng.randrange(1,N) for _ in range(rng.randrange(1,N+3)))+(1,)
            word=normal_word(N,raw);M=N//2
            z=ancestry(M,word)
            x=common_source(N)
            y,W,C=insert(x,raw);yy,WW,CC=insert(x,word)
            assert y==yy==tuple(range(N))
            assert W==WW==sum(z["profile"])>=area_lower(M)["value"]
            A["arbitrary_order_repeated_raw_words"]+=1
    for M in (31,63,127,255,511,1023):
        for trial in range(40):
            gaps=list(range(3,2*M,2))
            w=tuple(sorted(rng.sample(gaps,rng.randrange(1,min(40,len(gaps))+1)),reverse=True))+(1,)
            z=ancestry(M,w)
            assert sum(z["profile"])>=area_lower(M)["value"]
            A["larger_all_height_ancestry_checks"]+=1
    # Powers of two, concrete ONE common bit-reversal original across levels.
    for H in range(1,10):
        for trial in range(20):
            word=recursive_barrier_word(H,rng);x=complement_bit_reverse(H)
            y,W,C=insert(x,word)
            assert y==tuple(range(2**H)) and W>=recursive_bound(H)
            A["same_original_completed_binary_recursions"]+=1
    for n in range(4,25):
        for d in range(1,7):
            N=n*d;x=lifted_source(N,d)
            raw=tuple(rng.randrange(1,n) for _ in range(10))+(1,)
            word=tuple(d*g for g in raw)
            y,W,C=insert(x,word)
            _,w,_=insert(common_source(n),raw)
            assert W==d*w>=d*area_lower(n//2)["value"]
            assert all(y[i]<y[i+d] for i in range(N-d))
            A["literal_divisor_atom_lifts"]+=1
    for arities in ((2,2,2),(4,2),(2,4),(4,4),(2,4,2),
                    (8,4),(4,2,4),(2,8,2),(8,8),(4,4,4)):
        x=even_barrier_source(arities)
        assert sorted(x)==list(range(len(x)))
        for trial in range(12):
            word=even_word(arities,rng)
            y,W,C=insert(x,word)
            assert y==tuple(range(len(x))) and W>=even_barrier_lower(arities)
            A["same_original_mixed_even_arity_recursions"]+=1
    # Huge M verifies finite closed-form computation, not a numerical proof.
    for h in range(8,257):
        m=2**h-1;z=area_lower(m)
        k=z["positive_tail_terms"];D=z["D"]
        assert z["value"]==k*(m+1)-(D**k-1)//(D-1)
        assert z["value"]>0
        A["large_integer_finite_lower_formulas"]+=1
    out=dict(scope="all-height pass-count-independent binary moves lower and actual common sources",
             leanVerified=False,**dict(A))
    Path("scratch-root-binary-first-fold-branching-audit.json").write_text(
        json.dumps(out,indent=2),encoding="utf-8")
    print(json.dumps(out),flush=True)


if __name__=="__main__":main()
