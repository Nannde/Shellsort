"""Independent uniform-rank-allocation and original-permutation pushforward audit."""
from itertools import combinations,permutations
from collections import Counter
from fractions import Fraction
from pathlib import Path
import json,random
from math import comb
from scratch_root_uniform_binary_occupation_lower import (
    coefficients,expectation,input_lower,finite_input_lower,completed_binary_average_lower)
from scratch_root_binary_first_fold_branching import normal_word,profile,area_lower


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


def entries(N):
    count=(N+1)//2
    for evens in combinations(range(N),count):
        E=set(evens);odds=[v for v in range(N) if v not in E]
        x=[0]*N;x[::2]=evens;x[1::2]=odds
        yield tuple(x),E


def bridge_counts(N,E):
    h=0;ups=Counter()
    for r in range(N):
        if r in E:
            ups[h]+=1;h+=1
        else:h-=1
    assert h==N%2
    return [0]+[ups[e]+ups[-e] for e in range(1,N//2+1)]


def architecture(H,rng):
    stages={}
    def make(h):
        if not h:return ()
        n=2**h
        child=make(h-1)
        merger=tuple(rng.randrange(1,n) for _ in range(3))+(1,)
        stages[h]=merger
        return tuple(2*g for g in child)+merger
    word=make(H)
    exact=sum(2**(H-j)*expectation(2**j,stages[j]) for j in range(1,H+1))
    return word,stages,exact


def main():
    A=Counter();rng=random.Random(482)
    for N in range(2,17):
        den,nums=coefficients(N);counts=[0]*(N//2+1)
        for x,E in entries(N):
            bc=bridge_counts(N,E)
            for e in range(1,len(counts)):counts[e]+=bc[e]
            A["all_small_uniform_binary_rank_paths"]+=1
        assert counts==nums
        assert den==comb(N,N//2)
        A["exact_bridge_occupation_profiles"]+=1
    for N in range(2,14):
        xs=list(entries(N))
        finite=finite_input_lower(N)["value"]
        for trial in range(20):
            word=tuple(rng.randrange(1,N) for _ in range(rng.randrange(1,9)))+(1,)
            normal=normal_word(N,word);costs=profile(N//2,normal)
            total=0
            for x,E in xs:
                y,W,C=insert(x,word)
                assert y==tuple(range(N))
                bc=bridge_counts(N,E)
                assert W==sum(a*b for a,b in zip(bc,costs))
                total+=W
                A["literal_input_weighted_occupation_histories"]+=1
            exact=Fraction(total,len(xs))
            assert exact==expectation(N,word)>=input_lower(N)["value"]
            assert exact>=finite
            A["fixed_word_uniform_INPUT_expectations"]+=1
    # Exhaustive original permutations: sorting children gives exactly
    # uniform Fix(2), despite arbitrary correlated child costs.
    for N in range(2,9):
        histogram=Counter()
        for x in permutations(range(N)):
            y=list(x);y[::2]=sorted(y[::2]);y[1::2]=sorted(y[1::2])
            histogram[tuple(y)]+=1
            A["uniform_original_child_pushforwards"]+=1
        expected_keys={x for x,E in entries(N)}
        assert set(histogram)==expected_keys
        assert len(set(histogram.values()))==1
        A["exact_uniform_child_output_laws"]+=1
    # Complete standard Shellsort words; no artificial intermediate law.
    for H in range(1,4):
        N=2**H
        for trial in range(6):
            word,stages,exact=architecture(H,rng)
            total=0
            for x in permutations(range(N)):
                y,W,C=insert(x,word)
                assert y==tuple(range(N));total+=W
                A["all_original_complete_binary_histories"]+=1
            factorial=1
            for k in range(1,N+1):factorial*=k
            actual=Fraction(total,factorial)
            assert actual==exact>=completed_binary_average_lower(H)
            A["exact_complete_architecture_average_decompositions"]+=1
    for N in list(range(32,1000,7))+[1024,2049,4096]:
        z=input_lower(N);m=N//2;L=z["L"];r=z["r"]
        den,nums=coefficients(N)
        if r:
            assert all(2*nums[e]>=L*den for e in range(1,r+1))
            for j in range(1,L+1):
                assert 2*comb(N,m-j)>=den
        assert finite_input_lower(N)["value"]>=z["value"]
        A["growing_even_odd_finite_lower_bounds"]+=1
    out=dict(scope="uniform INPUT binary occupation and exact completed-child pushforward; not random WORD",
             leanVerified=False,**dict(A))
    Path("scratch-root-uniform-binary-occupation-lower-audit.json").write_text(
        json.dumps(out,indent=2),encoding="utf-8")
    print(json.dumps(out),flush=True)


if __name__=="__main__":main()
