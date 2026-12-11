"""Independent literal full-band history and replicated reachable bad mass.

No old kernel/verifier imports. Direct entry graph and local budgets,
literal insertion and same-input full band order laws are separate.
"""
from pathlib import Path
from itertools import permutations,product
from fractions import Fraction as F
from functools import lru_cache
from random import Random
import json

BASE=[14,36,33,34,5,26,39,32,19,6,20,31,13,15,2,27,8,9,3,35,
      38,4,29,10,21,18,7,1,24,17,37,25,22,30,16,28,0,11,12,23]


def h(n):return sum((F(1,k) for k in range(1,n+1)),F(0))


@lru_cache(None)
def pair_phi(L,R):
    return sum((F(1,max(p,j)) for p,a in enumerate(L,1)
                for j,b in enumerate(R,1) if a>b),F(0))


def span(x,m):
    return all(x[i]<x[j] for i in range(len(x)) for j in range(i+2*m,len(x)))


def entry(x,m):
    E={(i,j) for i in range(len(x)) for j in range(i+m,min(i+2*m,len(x))) if x[i]>x[j]}
    L={i for i,j in E};R={j for i,j in E};assert not L&R
    adjacent={v:set() for v in L|R}
    for i,j in E:adjacent[i].add(j);adjacent[j].add(i)
    seen=set();certificate=F(0);good=bad=0
    for root in sorted(adjacent):
        if root in seen:continue
        seen.add(root);C={root};todo=[root]
        while todo:
            u=todo.pop()
            for v in adjacent[u]:
                if v not in seen:seen.add(v);C.add(v);todo.append(v)
        CL=C&L;CR=C&R
        cover=all(x[i]<x[j] or (i,j) in E for i in CL for j in CR)
        harmonic=min(sum((h(len(adjacent[v])) for v in CL),F(0)),
                     sum((h(len(adjacent[v])) for v in CR),F(0)))
        assert all(len(adjacent[v])<=m for v in C)
        if cover:
            phi=pair_phi(tuple(sorted((x[v] for v in CL),reverse=True)),
                         tuple(sorted(x[v] for v in CR)))
            assert phi<len(C);certificate+=phi;good+=len(C)
        else:certificate+=harmonic;bad+=len(C)
    assert certificate<=good+h(m)*bad/2
    return E,certificate,good,bad


def insertion(x,g):
    a=list(x);fee=cmp=0
    for i in range(g,len(x)):
        key=a[i];j=i
        while j>=g:
            cmp+=1
            if a[j-g]<key:break
            a[j]=a[j-g];j-=g;fee+=1
        a[j]=key
    return tuple(a),fee,cmp


def bandrun(x,m,word):
    E,_,_,_=entry(x,m);a=tuple(x);fee=cmp=0
    for g in word:
        expected=list(a);matched=[e for e in E if e[1]-e[0]==g and a[e[0]]>a[e[1]]]
        assert len({v for e in matched for v in e})==2*len(matched)
        for i,j in matched:expected[i],expected[j]=expected[j],expected[i]
        a,w,c=insertion(a,g)
        assert a==tuple(expected) and w==len(matched) and span(a,m)
        assert entry(a,m)[0]<=E
        fee+=w;cmp+=c
    return a,fee,cmp


def bands(N):
    out=[];m=1
    while m<N:out.append((m,tuple(range(m,min(2*m,N)))));m*=2
    return tuple(reversed(out))


def source(m):
    k=m//20;a=20*k;N=4*m;x=[None]*N
    for b in range(k):
        for i in range(20):
            x[20*b+i]=40*b+BASE[i]
            x[m+20*b+i]=40*b+BASE[20+i]
    higher=iter(range(2*a,N))
    for i in range(N):
        if x[i] is None:x[i]=next(higher)
    assert sorted(x)==list(range(N)) and span(x,m)
    return tuple(x),k


def main():
    entrystates=orderhistories=goodonly=badpresent=0
    for N in range(2,8):
        for m in [1,2,4]:
            if m>=N:continue
            colors=tuple(range(m,min(2*m,N)))
            for x in permutations(range(N)):
                if not span(x,m):continue
                _,bound,g,b=entry(x,m);total=F(0);num=0
                for order in permutations(colors):
                    _,cost,_=bandrun(x,m,order);total+=cost;num+=1;orderhistories+=1
                assert total/num<=bound
                entrystates+=1;goodonly+=b==0;badpresent+=b>0
    # Full-word conditional same-entry expectation and accumulated certificate,
    # computed by enumerating inherited band orders (not unrelated inputs).
    fullinputs=fullnodes=0
    for N in range(2,8):
        Bs=bands(N)
        @lru_cache(None)
        def law(x,k):
            nonlocal fullnodes
            fullnodes+=1
            if k==len(Bs):return F(0),F(0),F(0)
            m,colors=Bs[k];assert span(x,m)
            _,here,g,b=entry(x,m)
            mean=cert=badweighted=F(0);count=0
            for order in permutations(colors):
                y,cost,_=bandrun(x,m,order)
                future,price,badprice=law(y,k+1)
                mean+=cost+future;cert+=here+price;badweighted+=h(m)*b+badprice;count+=1
            mean/=count;cert/=count;badweighted/=count
            assert mean<=cert
            return mean,cert,badweighted
        for x in permutations(range(N)):
            mean,cert,weightedbad=law(x,0)
            assert cert<=N*len(Bs)+weightedbad/2
            fullinputs+=1
    # Independently derive base minimum bad mass from every short prefix.
    prefixes=[];minbad=40
    for p in range(3):
        for word in product(range(20),repeat=p):
            y=tuple(BASE)
            for d in word:y,_,_=insertion(y,20+d)
            _,_,_,bad=entry(y,20);minbad=min(minbad,bad)
            prefixes.append((word,y,bad))
    assert entry(tuple(BASE),20)[3]==37 and minbad==6
    rng=Random(407);reachable=olderpasses=oldercomparisons=sharedprefixes=0;rows=[]
    for m in [20,32,40,64,80,128]:
        x,k=source(m);N=len(x);cur=x
        old=list(range(2*m,N));rng.shuffle(old)
        for g in old:
            cur,w,c=insertion(cur,g)
            assert w==0 and cur==x
            olderpasses+=1;oldercomparisons+=c
        _,bound,g,b=entry(cur,m)
        assert b==37*k and g==0
        choices=prefixes if m in [20,32] else [prefixes[i] for i in [0,1,5,100,200,420]]
        for word,base,bad in choices:
            y=cur;fee=0
            for d in word:y,w,_=bandrun(y,m,[m+d]);fee+=w
            _,_,goodmass,badmass=entry(y,m)
            assert badmass==k*bad>=6*k
            for b0 in range(k):
                observed=list(y[20*b0:20*b0+20])+list(y[m+20*b0:m+20*b0+20])
                assert [v-40*b0 for v in observed]==list(base)
            sharedprefixes+=1
        # Large inert colors can appear before or among the active prefix.
        for _ in range(10):
            word=[rng.randrange(m) for _ in range(2)]
            y,_,_=bandrun(cur,m,[m+d for d in word])
            restricted=[d for d in word if d<20];base=tuple(BASE)
            for d in restricted:base,_,_=insertion(base,20+d)
            assert entry(y,m)[3]==k*entry(base,20)[3]>=6*k
            sharedprefixes+=1
        rows.append(dict(N=N,m=m,dyadic=m&(m-1)==0,copies=k,
                         initialBadEndpoints=37*k,shortPrefixBadEndpointsLower=6*k,
                         actualOlderPassMoves=0,hybridCertificate=str(bound)))
        reachable+=1
    audit=dict(scope='Actual full-support dyadic history hybrid good-Phi/bad-harmonic bound; no logarithm removal',
               leanVerified=False,completeLongSpanEntryStates=entrystates,
               completeBandOrderHistories=orderhistories,
               allGoodEntryStates=goodonly,badPresentEntryStates=badpresent,
               completeSmallFullWordInitialInputs=fullinputs,
               actualFullHistoryEntryRecursionStates=fullnodes,
               completeBaseShortPrefixes=len(prefixes),minimumBaseBadEndpoints=minbad,
               reachableReplicatedSourceFamilies=reachable,actualOlderInertPasses=olderpasses,
               actualOlderKeyComparisons=oldercomparisons,sameWordSharedReplicaPrefixes=sharedprefixes,
               reachableSourceReports=rows,
               allSizeBudget='E W_full <= sum_m E F_m <= N(K+1)+1/2 sum_m h_m E B_m',
               unresolved='Weighted bad component mass across actual scales and all-input deterministic word selection; secondary TOTAL still quadratic scans')
    Path('scratch-root-full-band-hybrid-component-history-budget-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
