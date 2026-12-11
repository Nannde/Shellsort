"""Independent full-word prefix-inert counter to radix grid + Mersenne routers.
Actual finite source rank compression, complete insertion and prefix sortedness
checked without importing previous verifiers.
"""
from pathlib import Path
from itertools import combinations
from math import log2,floor,log
import json
import random


def parameters(n):
    H=(n-1).bit_length()
    d=max(1,min(floor(log2(max(2,H))**2),H//2))
    return d,(1<<d)+1


def word(n,b):
    gaps=set();p=1
    while p<n:
        q=p
        while q<n:gaps.add(q);q*=2
        p*=b
    a=1
    while (1<<a)-1<n:gaps.add((1<<a)-1);a+=1
    return tuple(sorted(gaps,reverse=True))


def local_source(q):
    size=2*q*q
    raw=[2*q*(i//(2*q))+(2*q-1)*(i%(2*q)) for i in range(size)]
    assert len(set(raw))==size
    index={v:r for r,v in enumerate(sorted(raw))}
    x=tuple(index[v] for v in raw)
    assert all(x[i]<x[i+2*q] for i in range(size-2*q))
    assert all(x[i]<x[i+2*q-1] for i in range(size-(2*q-1)))
    return x


def source(n,q):
    local=local_source(q);size=len(local);copies=n//size
    x=[a*size+v for a in range(copies) for v in local]+list(range(copies*size,n))
    return x,copies,size


def insertion(x,g):
    y=list(x);W=C=0
    for i in range(g,len(y)):
        key=y[i];j=i
        while j>=g:
            C+=1
            if y[j-g]<key:break
            y[j]=y[j-g];j-=g;W+=1
        y[j]=key
    return y,W,C


def select_q(n,b):
    q=1
    while 2*(2*q)**2<min(b,n/2):q*=2
    if 2*q*q>=min(b,n/2):return None
    return q


def verify_counter(n,b):
    q=select_q(n,b)
    if q is None or q<2:return None
    x,copies,size=source(n,q)
    expected=copies*q*q*(q-1)//2
    Q=word(n,b);y=x[:];W=C=0;prefix=0;target=None
    for gap in Q:
        if gap>q:
            assert all(x[i]<x[i+gap] for i in range(n-gap))
        y,w,c=insertion(y,gap)
        W+=w;C+=c
        if gap>q:
            assert y==x and w==0
            prefix+=1
        if gap==q:
            assert w==expected
            target=w
    assert y==list(range(n)) and target==expected and W>=expected
    assert expected>=n*q/16
    B=sum(n-gap for gap in Q)
    assert C>=B+expected-q
    return dict(N=n,radix=b,target=q,block_length=size,copies=copies,
                all_prefix_passes_verified_inert=prefix,target_moves=target,
                whole_moves=W,whole_comparisons=C,mandatory=B)


def main():
    locals=0
    for q in (2,4,8,16,32,64):
        x=local_source(q)
        y,W,C=insertion(x,q)
        assert W==q*q*(q-1)//2
        for r in range(q):
            chain=[x[i] for i in range(r,len(x),q)]
            count=sum(chain[i]>chain[j] for i in range(len(chain)) for j in range(i+1,len(chain)))
            assert count==q*(q-1)//2
        locals+=1
    rows=[]
    for exp in range(5,15):
        n=1<<exp;d,b=parameters(n)
        row=verify_counter(n,b)
        if row is not None:row['candidate_depth']=d;rows.append(row)
    for b in (9,17,33,65,129,257,513,1025):
        for factor in (4,7):
            row=verify_counter(factor*b+3,b)
            if row is not None:rows.append(row)
    # Uniform all-Fix2 class remains cheap: genuine counter above lives outside it.
    classcases=0
    for n in range(2,15):
        d,b=parameters(n);Q=word(n,b);oddcount=sum(q%2 for q in Q)
        for A in combinations(range(n),(n+1)//2):
            aset=set(A);counts=[0,0];x=[None]*n
            for rank in range(n):
                r=0 if rank in aset else 1
                x[r+2*counts[r]]=rank;counts[r]+=1
            W=0
            for gap in Q:
                x,w,_=insertion(x,gap)
                if gap%2:assert w<=n//2
                else:assert w==0
                W+=w
            assert x==list(range(n)) and W<=oddcount*(n//2)
            classcases+=1
    rng=random.Random(328);larger_class=0
    for _ in range(100):
        n=rng.randrange(15,400);d,b=parameters(n);Q=word(n,b)
        A=set(rng.sample(range(n),(n+1)//2));x=[None]*n;counts=[0,0]
        for rank in range(n):
            r=0 if rank in A else 1;x[r+2*counts[r]]=rank;counts[r]+=1
        for gap in Q:
            x,w,_=insertion(x,gap)
            assert w<=n//2 if gap%2 else w==0
        larger_class+=1
    result=dict(exact_affine_local_source_sizes=locals,
                complete_actual_prefix_counter_cases=len(rows),
                full_candidate_and_general_radix_actual_counters=rows,
                all_Fix2_complete_inputs=classcases,
                larger_Fix2_actual_histories=larger_class,passed=True,
                scope='Full radix 2,b grid plus all dyadic-minus-one routers, descending: one repeated affine source has every earlier pass inert and pays Omega(N sqrt(min(b,N))) on a binary target. This analytically rejects the proposed matching-budget b_N=2^floor(log2log2N)^2+1 candidate. All-Fix2 class upper verified separately, no unrestricted final lower.')
    Path('scratch-root-radix-router-prefix-counter-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='full_candidate_and_general_radix_actual_counters'},ensure_ascii=False))


if __name__=='__main__':main()
