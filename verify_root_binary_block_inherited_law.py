from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import json,random
from scratch_root_binary_block_inherited_law import (
    params,fiber,entrance_law,words,occupation_coefficients,expected_moves,expected_profile,
    enumerated_occupation_coefficients,enumerated_expected_profile)


def global_inputs(N):
    for subset in combinations(range(N),(N+1)//2):
        x=[None]*N;selected=set(subset)
        x[::2]=subset;x[1::2]=[v for v in range(N) if v not in selected]
        yield tuple(x)


def compress_block(x,start,n):
    selected=x[start:start+n];rank={v:i for i,v in enumerate(sorted(selected))}
    return tuple(rank[v] for v in selected)


def literal(x,word):
    a=list(x);Ws=[];Cs=[];Es=[]
    for g in word:
        old=list(a);w=c=0
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                c+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;w+=1
            a[j]=key
        p={v:i for i,v in enumerate(old)}
        e=sum(abs(i-p[v]) for i,v in enumerate(a))//g
        Ws.append(w);Cs.append(c);Es.append(e)
    return Ws,Cs,Es


def color_projection(z,ell,a,m):
    seen=[0,0];out=[]
    for c in z:
        if a[c]<=seen[c]<a[c]+m[c]:out.append(c)
        seen[c]+=1
    return tuple(out)


def main():
    rng=random.Random(490)
    counts=dict(exact_physical_block_laws=0,global_input_block_projections=0,
                exact_local_fibers=0,actual_fixed_word_means=0,
                exact_paired_edge_occupation_vectors=0,generic_unequal_chain_windows=0,
                generic_color_fibers=0,two_run_special_cases=0,resource_UNKNOWN=0)
    for N in range(1,13):
        inputs=list(global_inputs(N));den=len(inputs)
        for start in range(N):
            for n in range(1,N-start+1):
                histogram=Counter(compress_block(x,start,n) for x in inputs)
                counts['global_input_block_projections']+=den
                law=entrance_law(N,start,n)
                assert law['denominator']==den
                claimed={e['input']:e['fiber'] for e in law['entries']}
                assert histogram==claimed
                counts['exact_physical_block_laws']+=1
                counts['exact_local_fibers']+=len(claimed)
                # Independently count local rank upcrossings.
                numer=[0]*(n//2+1)
                for x,weight in histogram.items():
                    inverse=[x.index(v) for v in range(n)];h=0
                    for pos in inverse:
                        if pos%2==0:
                            if h:numer[abs(h)]+=weight
                            h+=1
                        else:h-=1
                coeff=occupation_coefficients(N,start,n)
                assert coeff['numerators']==numer
                counts['exact_paired_edge_occupation_vectors']+=1
                if N<=9 or rng.randrange(15)==0:
                    for word in [(1,),(3,1),(n+1,4,3,2,1),(3,2,3),(2,1,1)]:
                        actual=[[Fraction(0)]*len(word) for _ in range(3)]
                        for x,weight in histogram.items():
                            pr=literal(x,word)
                            for j in range(3):
                                for t,v in enumerate(pr[j]):actual[j][t]+=v*weight
                        actual=[[v/den for v in row] for row in actual]
                        predicted=expected_profile(N,start,n,word)
                        assert [predicted[k] for k in ['W','C','E']]==actual
                        assert expected_moves(N,start,n,word)['value']==sum(actual[0])
                        for t,g in enumerate(word):
                            assert predicted['R_nonroot'][t]==actual[0][t]+max(0,n-g)-actual[1][t]
                        counts['actual_fixed_word_means']+=1
    # Generic interval selections, not necessarily a contiguous physical slice.
    for _ in range(120):
        ell=(rng.randrange(1,7),rng.randrange(1,7))
        a=tuple(rng.randrange(l) for l in ell)
        m=tuple(rng.randrange(1,l-aa+1) for l,aa in zip(ell,a))
        histogram=Counter(color_projection(z,ell,a,m) for z in words(ell))
        for z,num in histogram.items():
            assert num==fiber(z,ell,a,m)
            counts['generic_color_fibers']+=1
            if z[:m[z[0]]]==(z[0],)*m[z[0]]:counts['two_run_special_cases']+=1
        counts['generic_unequal_chain_windows']+=1
    assert entrance_law(100,0,80,max_color_words=100)['status']=='UNKNOWN'
    counts['resource_UNKNOWN']+=1
    # A concrete inherited law differs from a fresh uniform Fix(2) law.
    law=entrance_law(8,0,4)
    assert sorted(e['fiber'] for e in law['entries'])==[10,10,10,10,15,15]
    counts['explicit_nonuniform_entrance_law']=1
    # The polynomial clipped-bridge coefficients specialize to the independent
    # closed whole-input binary bridge coefficients from 482.
    from scratch_root_uniform_binary_occupation_lower import coefficients
    for N in range(2,121):
        den,nums=coefficients(N)
        fast=occupation_coefficients(N,0,N)
        assert den==fast['denominator'] and nums==fast['numerators']
    counts['closed_whole_input_bridge_crosschecks']=119
    for _ in range(120):
        N=rng.randrange(12,81);n=rng.randrange(1,min(11,N)+1);start=rng.randrange(N-n+1)
        word=tuple(rng.randrange(1,n+5) for _ in range(rng.randrange(0,10)))
        fast=occupation_coefficients(N,start,n)
        slow=enumerated_occupation_coefficients(N,start,n)
        assert fast['numerators']==slow['numerators']
        fastprofile=expected_profile(N,start,n,word)
        slowprofile=enumerated_expected_profile(N,start,n,word)
        for key in ['W','C','E']:assert fastprofile[key]==slowprofile[key]
        reflected=occupation_coefficients(N,N-start-n,n)
        assert fast['coefficients']==reflected['coefficients']
    counts['larger_polynomial_vs_enumerated_laws']=120
    large=occupation_coefficients(400,101,120)
    assert large['status']=='EXACT' and comb(120,60)>10**34
    fast=expected_profile(400,101,120,(81,27,9,3,1))
    assert sum(fast['W'])==expected_moves(400,101,120,(81,27,9,3,1))['value']
    counts['nonenumerative_large_local_law']=1
    assert expected_profile(10**20,0,20,(3,1))['status']=='UNKNOWN'
    assert occupation_coefficients(10**20,0,20)['status']=='UNKNOWN'
    counts['resource_UNKNOWN']+=2
    result=dict(status='passed',counts=counts,lean_verified=False)
    Path('scratch-root-binary-block-inherited-law-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
