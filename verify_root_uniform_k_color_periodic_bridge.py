"""Independent true INPUT rank-window counting and numeric whole-word fees."""
from collections import Counter,defaultdict
from itertools import product,permutations
from fractions import Fraction
from math import comb,prod,factorial
from pathlib import Path
import random,json
from scratch_root_uniform_k_color_periodic_bridge import (
    capacities,state_from_counts,count_probability,next_color_block_probability,
    rank_window_starts,finite_uniform_lower,exact_pattern_lower,finite_window_input)
from scratch_root_periodic_first_active_branching import cost,constants


def inputs(N,k):
    caps=capacities(N,k);used=[0]*k;x=[0]*N;colors=[0]*N
    def visit(rank):
        if rank==N:yield tuple(x),tuple(colors);return
        for r in range(k):
            if used[r]<caps[r]:
                i=r+k*used[r];used[r]+=1;x[i]=rank;colors[rank]=r
                yield from visit(rank+1)
                used[r]-=1
    yield from visit(0)


def literal(x,word):
    a=list(x);N=len(a);W=C=0;fees=[0]*N
    for g in word:
        for i in range(g,N):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1;fees[key]+=1
            a[j]=key
    return tuple(a),W,C,fees


def main():
    A=Counter();rng=random.Random(485);lab=[]
    for N in range(4,11):
        for k in range(2,min(5,N)):
            if N==10 and k>=4:continue
            caps=capacities(N,k)
            words=[tuple(rng.randrange(1,N) for _ in range(5))+(1,) for _ in range(3)]
            total=0;means=[0]*len(words);pattern=[0]*len(words)
            hist=defaultdict(Counter)
            for x,colors in inputs(N,k):
                total+=1
                a=[0]*k
                for tau in range(N+1):
                    hist[tau][tuple(a)]+=1
                    if tau<N:a[colors[tau]]+=1
                for wi,word in enumerate(words):
                    y,W,C,fees=literal(x,word)
                    assert y==tuple(range(N)) and sum(fees)==W
                    means[wi]+=W
                    a=[0]*k
                    for tau in range(N-k+1):
                        if tuple(colors[tau:tau+k])==tuple(range(k)):
                            period=cost(state_from_counts(a),word)[0]
                            assert sum(fees[tau:tau+k])==period
                            A["literal_canonical_rank_block_period_fees"]+=1
                            if tau in rank_window_starts(N,k):
                                pattern[wi]+=sum(fees[tau:tau+k])
                        a[colors[tau]]+=1
                    A["all_small_uniform_INPUT_word_histories"]+=1
            assert total==factorial(N)//prod(factorial(n) for n in caps)
            for tau,h in hist.items():
                assert sum(h.values())==total
                for a,n in h.items():
                    assert Fraction(n,total)==count_probability(N,k,a)
                    A["exact_multivariate_prefix_probabilities"]+=1
            # Independently count the event's exact conditional probability.
            for tau in range(N-k+1):
                count=Counter();event=Counter()
                for x,colors in inputs(N,k):
                    a=tuple(colors[:tau].count(r) for r in range(k));count[a]+=1
                    if colors[tau:tau+k]==tuple(range(k)):event[a]+=1
                for a,n in count.items():
                    assert Fraction(event[a],n)==next_color_block_probability(N,k,a)
                    A["exact_conditional_color_block_probabilities"]+=1
            for wi,word in enumerate(words):
                lower=exact_pattern_lower(N,k,word)
                assert lower["status"]=="EXACT_PATTERN_LOWER"
                assert lower["value"]==Fraction(pattern[wi],total)<=Fraction(means[wi],total)
                assert Fraction(means[wi],total)>=finite_uniform_lower(N,k)["value"]
                A["exact_uniform_INPUT_pattern_lower_means"]+=1
                if lower["value"]:
                    A["nonzero_exact_uniform_INPUT_pattern_lower_means"]+=1
    # Larger actual finite count windows, including unequal physical lists.
    for N in range(12,120,3):
        for k in range(2,8):
            caps=capacities(N,k)
            a=tuple(rng.randrange(n) for n in caps)
            x=finite_window_input(N,k,a);tau=sum(a)
            word=tuple(rng.randrange(1,N) for _ in range(8))+(1,)
            y,W,C,fees=literal(x,word)
            assert y==tuple(range(N))
            assert sum(fees[tau:tau+k])==cost(state_from_counts(a),word)[0]
            A["larger_same_input_finite_rank_window_bridges"]+=1
    # Exact hypergeometric peak and typical-state control, no normal law assumed.
    for N,k in ((24,2),(27,3),(32,4),(35,5),(60,3),(72,4)):
        caps=capacities(N,k)
        C=2**(k+2)*(2*k)**((k+1)//2)
        grouped=defaultdict(list)
        for a in product(*(range(n+1) for n in caps)):
            tau=sum(a)
            if (N+2)//3<=tau<=2*N//3:
                grouped[tau].append((a,count_probability(N,k,a)))
        for tau,items in grouped.items():
            assert sum(p for a,p in items)==1
            peak=max(p for a,p in items)
            assert peak*peak*N**(k-1)<=C*C
            bad=sum(p for a,p in items if any(6*x<n or 6*x>5*n for x,n in zip(a,caps)))
            assert bad<=Fraction(18*k*k,N)
            for a,p in items:
                if all(n<=6*x<=5*n for x,n in zip(a,caps)):
                    assert next_color_block_probability(N,k,a)>=Fraction(1,(12*k)**k)
            A["exact_hypergeometric_peak_and_typical_profiles"]+=1
    # Genuine uniform original -> completed k children pushforward.
    for N in range(4,9):
        for k in range(2,min(N,5)):
            hist=Counter()
            for x in permutations(range(N)):
                y=list(x)
                for r in range(k):y[r::k]=sorted(y[r::k])
                hist[tuple(y)]+=1
                A["uniform_original_k_child_pushforward_histories"]+=1
            caps=capacities(N,k)
            assert len(set(hist.values()))==1
            assert next(iter(hist.values()))==prod(factorial(n) for n in caps)
            assert set(hist)=={x for x,colors in inputs(N,k)}
            A["exact_actual_completed_k_child_output_laws"]+=1
    for k in range(2,12):
        for N in (10**6,10**12,10**24,10**60,10**150):
            z=finite_uniform_lower(N,k)
            if z["value"]:
                h=z["h"];C=z["C"];R=z["R"]
                assert 16*C*C*R**(2*h)<=N**(k-1)
                assert 16*C*C*R**(2*h+2)>N**(k-1)
                assert z["windows"]*6*k>=N
                A["large_integer_certified_uniform_mean_bounds"]+=1
                if k==3:lab.append(dict(N=str(N),k=k,h=h,windows=str(z["windows"]),lower=str(z["value"])))
    assert exact_pattern_lower(100,20,(1,),max_states=10)["status"]=="UNKNOWN"
    assert finite_uniform_lower(10**12,257)["status"]=="UNKNOWN"
    A["resource_limit_unknowns"]=2
    out=dict(scope="true uniform k-sorted INPUT rank-block-to-periodic bridge, odd and even arity",
             leanVerified=False,**dict(A))
    Path("scratch-root-uniform-k-color-periodic-bridge-audit.json").write_text(
        json.dumps(out,indent=2),encoding="utf-8")
    Path("scratch-root-uniform-k-color-periodic-bridge-lab.json").write_text(
        json.dumps(lab,indent=2),encoding="utf-8")
    print(json.dumps(out),flush=True)


if __name__=="__main__":main()
