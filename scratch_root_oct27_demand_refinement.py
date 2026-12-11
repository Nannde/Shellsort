"""Fixed demand-driven translated midpoint acquisition; all fees paid.

Pure constructors from existing mutable research modules only; fresh audit.
"""
import json
from collections import Counter
from itertools import permutations
from random import Random
from scratch_root_oct27_paid_defect_acquisition import literal,held
from scratch_root_oct27_shared_defect_reserve import mass,closure


def paths(levels,targets):
    m=1<<levels
    assert all(0<j<m for j in targets)
    nodes={}
    for target in targets:
        lo,hi=0,m
        for depth in range(1,levels+1):
            mid=(lo+hi)//2
            nodes[mid]=(depth,lo,hi)
            if target==mid:break
            if target<mid:hi=mid
            else:lo=mid
    answer=sorted(((depth,j,lo,hi) for j,(depth,lo,hi) in nodes.items()))
    t=len(set(targets))
    assert len(nodes)<=sum(min(1<<(k-1),t) for k in range(1,levels+1))
    return answer


def compiler(n,generators,levels,demands):
    h=min(generators);m=1<<levels
    assert h%m==0
    step=h//m;nodes=set();rawnodes=0
    for a,targets in demands.items():
        assert a in generators
        requested=paths(levels,targets);rawnodes+=len(requested)
        for depth,j,lo,hi in requested:
            nodes.add((depth,a+j*step,(hi-lo)*step//2))
    seen=set(generators);out=[];keptnodes=[]
    for depth,g,q in sorted(nodes):
        # Integer closure uses only the fixed support, never the input.
        S=closure(seen,n)
        def acquired(v):return v>=n or S[v]
        if g>=n or acquired(g):continue
        assert acquired(g-q) and acquired(g+q) and acquired(2*g)
        hs=[];v=g
        while v<n:hs.append(v);v*=3
        for v in reversed(hs):
            S=closure(seen,n)
            if S[v]:continue
            assert 2*v>=n or S[2*v]
            assert 3*v>=n or S[3*v]
            assert S[v-q] and (v+q>=n or S[v+q])
            out.append((depth,q,v));seen.add(v)
        keptnodes.append((depth,g,q))
    S=closure(seen,n)
    for a,targets in demands.items():
        for j in targets:assert a+j*step>=n or S[a+j*step]
    return out,seen,dict(path_nodes=rawnodes,distinct_nodes=len(nodes),executed_requests=len(keptnodes))


def smooth_tail(n,seen):
    S=closure(seen,n);smooth=set();a=1
    while a<n:
        b=a
        while b<n:smooth.add(b);b*=3
        a*=2
    return sorted((g for g in smooth if not S[g]),reverse=True)


def history(source,generators,levels,demands):
    n=len(source);a=list(source);fees=[0,0,0]
    for g in generators:
        a,f=literal(a,g);fees=[u+v for u,v in zip(fees,f)]
    prefixfees=fees[:];word,seen,counts=compiler(n,generators,levels,demands)
    depth=None;stock=last=spent=0;shared=0;phases=0
    for k,q,g in word:
        if depth!=k:
            if depth is not None:assert spent<=stock-last;shared+=stock-last
            depth=k;stock=last=mass(a,q);spent=0;phases+=1
        assert held(a,g-q) and held(a,g+q)
        assert held(a,2*g) and held(a,3*g)
        b,f=literal(a,g);now=mass(b,q)
        assert f[0]<=last-now and f[0]<=n//2
        a=b;last=now;spent+=f[0];fees=[u+v for u,v in zip(fees,f)]
    if depth is not None:assert spent<=stock-last;shared+=stock-last
    acquisition=[u-v for u,v in zip(fees,prefixfees)]
    assert acquisition[0]<=shared
    tail=smooth_tail(n,seen)
    for g in tail:
        assert held(a,2*g) and held(a,3*g)
        a,f=literal(a,g);assert f[0]<=n//2
        fees=[u+v for u,v in zip(fees,f)]
    assert a==list(range(n))
    allg=list(generators)+[g for k,q,g in word]+tail
    assert fees[2]==sum(max(0,n-g) for g in allg)
    return dict(n=n,generators=generators,levels=levels,demands=demands,
                **counts,compiled_passes=len(word),phase_count=phases,
                shared_reserve_drop=shared,prefix_fees=prefixfees,
                acquisition_fees=acquisition,completion_passes=len(tail),full_fees=fees)


def main():
    stats=Counter();examples=[]
    for L in range(1,4):
        m=1<<L
        for mask in range(1<<(m-1)):
            t=[j for j in range(1,m) if mask>>(j-1)&1]
            nodes=paths(L,t)
            done={0,m}
            for depth,j,lo,hi in nodes:
                assert lo in done and hi in done
                done.add(j)
            assert set(t)<=done
            stats['all_small_target_sets']+=1
    rng=Random(271044)
    for n in (6,7,8):
        for a in permutations(range(n)):
            history(a,[4,5],2,{4:[1,3],5:[1]})
            stats['exhaustive_fixed_word_inputs']+=1
    for h in (4,8,16,32,64):
        for L in range(1,h.bit_length()):
            m=1<<L
            for n in (h+3,3*h+5,7*h+1):
                gens=[h,h+1]
                for t in sorted({1,min(3,m-1),m-1}):
                    demands={a:sorted(rng.sample(range(1,m),t)) for a in gens}
                    for _ in range(2):
                        a=list(range(n));rng.shuffle(a)
                        row=history(a,gens,L,demands)
                        examples.append(row);stats['complete_histories']+=1
                        stats['compiled_acquisition_passes']+=row['compiled_passes']
                        stats['priced_phases']+=row['phase_count']
    sparse={}
    for L in (4,8,12,16,20):
        m=1<<L;nodes=paths(L,[1,m//2+1,m-1])
        sparse[L]=dict(demands=3,path_nodes=len(nodes),full_grid_nodes=m-1)
    out=dict(scope='fixed legal selective acquisition with shared phase reserve; no final asymptotic improvement',
             counts=dict(stats),arithmetic_sparse_examples=sparse,histories=examples)
    with open('scratch-root-oct27-demand-refinement-audit.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(dict(counts=dict(stats),arithmetic_sparse_examples=sparse)))


if __name__=='__main__':main()
