from itertools import combinations,permutations
from math import comb,factorial
from fractions import Fraction
from pathlib import Path
import random,json
from scratch_root_uniform_cut_transport import (
    chain_lengths,cut_mean,divisible_cut_mean,geometric_lengths,partition_mean_bounds)
from scratch_root_temporal_block_transport import profile,compress


def allocations(N,k):
    ell=chain_lengths(N,k)
    def go(remaining,r,a):
        if r==len(ell):
            yield tuple(a);return
        for picked in combinations(remaining,ell[r]):
            out=list(a)
            for site,v in zip(range(r,N,k),picked):out[site]=v
            chosen=set(picked)
            yield from go(tuple(v for v in remaining if v not in chosen),r+1,out)
    yield from go(tuple(range(N)),0,[0]*N)


def cross_cut(x,c):
    return sum(x[i]>x[j] for i in range(c) for j in range(c,len(x)))


def literal(a,word):
    a=list(a);W=[];C=[];E=[]
    for q in word:
        old=list(a);w=c=0
        for i in range(q,len(a)):
            key=a[i];j=i
            while j>=q:
                c+=1
                if a[j-q]<key:break
                a[j]=a[j-q];j-=q;w+=1
            a[j]=key
        p={v:i for i,v in enumerate(old)}
        E.append(sum(abs(i-p[v]) for i,v in enumerate(a))//q)
        W.append(w);C.append(c)
    return W,C,E


def main():
    counts=dict(uniform_Fixk_inputs=0,exact_cut_means=0,
                mean_temporal_profile_bounds=0,true_original_prefix_histories=0,
                original_pushforward_laws=0,large_integer_cut_identities=0,
                geometric_partitions=0)
    for N in range(1,9):
        for k in range(1,N+2):
            law=list(allocations(N,k));count=len(law)
            assert count==factorial(N)//__import__('math').prod(factorial(l) for l in chain_lengths(N,k))
            counts['uniform_Fixk_inputs']+=count
            for c in range(N+1):
                exact=Fraction(sum(cross_cut(x,c) for x in law),count)
                assert exact==cut_mean(N,k,c)
                assert exact<=(k-1)*min(c,N-c)
                if N%k==0:assert exact==divisible_cut_mean(N,k,c)
                counts['exact_cut_means']+=1
            if N>1 and count<6000:
                lengths=geometric_lengths(N)
                bounds=partition_mean_bounds(N,k,lengths)
                words=[(N-1,2,1),(2,1,3,1),(N+1,3,2,1),(1,1)]
                for word in words:
                    norms=[0,0,0];meanW=[0]*len(word);meanC=[0]*len(word);meanE=[0]*len(word)
                    for x in law:
                        y,_,cross=compress(x,lengths)
                        aa=literal(x,word);bb=literal(y,word)
                        for i in range(3):norms[i]+=sum(abs(a-b) for a,b in zip(aa[i],bb[i]))
                    assert Fraction(norms[0],count)<=bounds['mean_Cross_upper']
                    assert Fraction(norms[1],count)<=bounds['mean_Cross_upper']
                    assert Fraction(norms[2],count)<=2*bounds['mean_Cross_upper']
                    counts['mean_temporal_profile_bounds']+=1
    # Original uniform permutations through the actual paid k-pass.
    for N in range(2,8):
        for k in range(1,N+1):
            histogram={};sumW=0
            for x in permutations(range(N)):
                one=profile(x,(k,));out=one['states'][-1]
                histogram[out]=histogram.get(out,0)+1;sumW+=one['W'][0]
                counts['true_original_prefix_histories']+=1
            expected_fiber=__import__('math').prod(factorial(l) for l in chain_lengths(N,k))
            assert set(histogram.values())=={expected_fiber}
            assert Fraction(sumW,factorial(N))==sum((Fraction(l*(l-1),4) for l in chain_lengths(N,k)),Fraction(0))
            counts['original_pushforward_laws']+=1
    rng=random.Random(489)
    for _ in range(3000):
        k=rng.randrange(1,300);L=rng.randrange(1,100000);N=k*L;c=rng.randrange(N+1)
        assert cut_mean(N,k,c)==divisible_cut_mean(N,k,c)
        assert cut_mean(N,k,c)<=(k-1)*min(c,N-c)
        counts['large_integer_cut_identities']+=1
    for N in list(range(1,256))+[10**j+r for j in range(3,18) for r in [0,1,19]]:
        lengths=geometric_lengths(N)
        for k in [1,2,3,7,19]:
            bounds=partition_mean_bounds(N,k,lengths)
            assert bounds['mean_Cross_upper']<=(k-1)*N
            counts['geometric_partitions']+=1
    result=dict(status='passed',counts=counts,lean_verified=False)
    Path('scratch-root-uniform-cut-transport-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
