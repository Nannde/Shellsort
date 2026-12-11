"""Actual original-middle-rank depletion under ascending digital kernels."""
from random import Random
from itertools import combinations
from math import gcd


def gap(a,g):
    pairs=set()
    for i in range(g,len(a)):
        j=i
        while j>=g and a[j-g]>a[j]:
            pair=(a[j],a[j-g])
            assert pair not in pairs
            pairs.add(pair)
            a[j-g],a[j]=a[j],a[j-g];j-=g
    return pairs


def smooth(m):
    out=set();a=1
    while a<m:
        b=a
        while b<m:out.add(b);b*=3
        a*=2
    return sorted(out,reverse=True)


def check(B,t,rows,seed,spread=False):
    K=B**t;N=K*rows;rng=Random(seed)
    a=list(range(N));rng.shuffle(a);gap(a,K)
    m=max(2,rows);hs=smooth(m)
    histories={};available={};prior={}
    for j in range(t):
        modulus=B**j;nextmod=modulus*B
        c=rng.choice([v for v in range(1,K//modulus) if gcd(v,B)==1]) if spread else 1
        g=K+modulus*c
        before=[0]*N
        for p,v in enumerate(a):before[v]=p
        active=set()
        for h in hs:active|=gap(a,h*g)
        after=[0]*N
        for p,v in enumerate(a):after[v]=p
        for lo,hi in active:
            histories.setdefault((lo,hi),[]).append(j)
            assert before[lo]%g==before[hi]%g
            assert after[lo]%g==after[hi]%g
            assert after[lo]<after[hi]
            separation=(after[hi]-after[lo])//g
            assert 1<=separation<=hi-lo
            old={v for v in range(lo+1,hi)
                 if before[v]%modulus==before[lo]%modulus}
            if after[lo]%nextmod==after[hi]%nextmod:
                new={v for v in range(lo+1,hi)
                     if after[v]%nextmod==after[lo]%nextmod}
                assert len(old-new)>=B-1,(B,t,rows,j,lo,hi,separation)
        for pair,stages in histories.items():
            lo,hi=pair
            assert len(stages)<=1+(hi-lo-1)//(B-1),(B,t,rows,pair,stages)
    return len(histories),sum(map(len,histories.values()))


if __name__=='__main__':
    totalpairs=totalstages=histories=0
    for B,t,rows in ((2,3,8),(2,5,8),(4,2,16),(4,3,8),(8,2,16),(8,3,4)):
        for spread in (False,True):
            for seed in range(20):
                p,s=check(B,t,rows,29384+seed,spread)
                totalpairs+=p;totalstages+=s;histories+=1
    print(dict(histories=histories,distinct_original_pairs=totalpairs,
               pair_stage_incidences=totalstages,
               actual_middle_population_depletion=True),flush=True)
