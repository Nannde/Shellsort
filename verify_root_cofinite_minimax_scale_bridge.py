"""Independent actual direct-sum, records and retained-conductor audits.

Writes only432audit. No frozen verifier or algorithm required.
Classical asymptotic lower baselines164/187 are reused, not tested into
existence; checks here cover the NEW exact embedding and uniform upper.
"""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
from random import Random
import json

ROOT=Path(__file__).resolve().parent


def insertion(x,word):
    a=list(x);W=C=0;stages=[]
    for g in word:
        w=c=0
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                c+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;w+=1
            a[j]=key
        W+=w;C+=c;stages.append((tuple(a),w,c))
    return tuple(a),W,C,stages


def direct_sum(blocks):
    a=[]
    for b in blocks:
        offset=len(a);a.extend(offset+v for v in b)
    return tuple(a)


def held(x,gaps):
    return all(x[i]<x[i+g] for g in gaps for i in range(len(x)-g))


def record_sum(x,word,q):
    total=0;a=x
    for g in word:
        if g<q:
            for r in range(g):
                low=len(a)
                for i in range(r,len(a),g):
                    if a[i]<low:total+=1;low=a[i]
        a=insertion(a,(g,))[0]
    return total


def conductor(gens):
    q=min(gens);present={0};n=1;run=0
    while run<q:
        if any(n-g in present for g in gens):present.add(n);run+=1
        else:run=0
        n+=1
    return n-q


def pratt(c):
    vals=set();two=1
    while two<c:
        g=two
        while g<c:vals.add(g);g*=3
        two*=2
    return tuple(sorted(vals,reverse=True))


def random_entry(N,gens,rng):
    # Literal physical predecessor DAG, not normalized graph sampling.
    remaining=set(range(N));done=set();out=[None]*N
    for key in range(N):
        available=[i for i in remaining if all(i-g<0 or i-g in done for g in gens)]
        i=rng.choice(available);out[i]=key;done.add(i);remaining.remove(i)
    return tuple(out)


def main():
    counts=Counter();rng=Random(432)
    for q in range(2,6):
        local=list(permutations(range(q)))
        if q>4:local=local[::13]
        words=[word for length in range(3) for word in product(range(1,2*q+2),repeat=length)]
        words += [(q+2,2,1,q+2,1),(1,2,1)]
        for x in local:
            for k in (1,2,3):
                X=direct_sum([x]*k);N=k*q
                assert held(X,(q,q+1,2*q,2*q+1))
                for word in words:
                    y,w,c,st=insertion(x,word)
                    Y,W,C,St=insertion(X,word)
                    correction=(k-1)*record_sum(x,word,q)+sum(max(0,N-g) for g in word if g>=q)
                    assert W==k*w and C==k*c+correction
                    assert Y==direct_sum([y]*k)
                    for (a,_,_),(A,_,_) in zip(st,St):assert A==direct_sum([a]*k)
                    counts['completeRepeatedBlockWholeWordIdentities']+=1
    for _ in range(1000):
        q=rng.randrange(2,15);k=rng.randrange(1,7)
        blocks=[]
        for _ in range(k):
            x=list(range(q));rng.shuffle(x);blocks.append(x)
        word=tuple(rng.randrange(1,k*q+7) for _ in range(rng.randrange(1,15)))
        X=direct_sum(blocks);Y,W,C,_=insertion(X,word)
        locals=[insertion(x,word) for x in blocks]
        corr=sum(record_sum(x,word,q) for x in blocks[1:])+sum(max(0,k*q-g) for g in word if g>=q)
        assert Y==direct_sum([z[0] for z in locals])
        assert W==sum(z[1] for z in locals) and C==sum(z[2] for z in locals)+corr
        counts['differentBlockActualWordIdentities']+=1
    # Maxima use the SAME maximizing local input in every block.
    for q in range(2,7):
        inputs=list(permutations(range(q)))
        for word in ((1,),(2,1),(3,2,1),(5,3,1),(2,5,1),(q+1,2,1)):
            vals=[insertion(x,word) for x in inputs]
            for oi in (1,2):
                j=max(range(len(inputs)),key=lambda j:vals[j][oi])
                for k in (2,4):
                    _,W,C,_=insertion(direct_sum([inputs[j]]*k),word)
                    fee=W if oi==1 else C
                    assert fee>=k*vals[j][oi]
                    counts['sameWitnessFiniteWorstBlockLowerAttainers']+=1
    # Uniform actual conductor suffix: old2g/3g held at every real stage.
    sets=[(2,3),(3,4),(4,5),(5,6),(6,7),(3,5,7),(4,6,9),(6,10,15)]
    conductors=[]
    for gens in sets:
        c=conductor(gens);word=pratt(c);q=min(gens)
        if gens==(q,q+1):assert c==q*(q-1)
        conductors.append(dict(generators=gens,conductor=c,word=word,passes=len(word)))
        for N in list(range(2,24))+[40,63,100,191]:
            legal=tuple(g for g in word if g<N)
            for _ in range(4):
                a=random_entry(N,gens,rng);W=C=0
                for g in legal:
                    assert held(a,(2*g,3*g))
                    b,w,z,_=insertion(a,(g,))
                    cap=sum(len(range(r,N,g))//2 for r in range(min(N,g)))
                    assert w<=cap<=N//2
                    assert z<=w+max(0,N-g)
                    assert held(b,gens+(g,))
                    a=b;W+=w;C+=z
                    counts['actualPrattStageOrderAndFeeBounds']+=1
                assert a==tuple(range(N))
                assert 2*W<=N*len(legal) and 2*C<=3*N*len(legal)
                counts['allLengthConditionalCompleteUpperHistories']+=1
    # Complete small entrances independently cover nonrandom linear extensions.
    for gens,N in (((2,3),7),((3,4),8),((4,5),8)):
        word=pratt(conductor(gens))
        for a in permutations(range(N)):
            if not held(a,gens):continue
            b,W,C,_=insertion(a,word)
            assert b==tuple(range(N)) and 2*W<=N*len(word) and 2*C<=3*N*len(word)
            counts['completeSmallConductorSuffixUpperInputs']+=1
    audit=dict(section=432,leanVerified=False,
        scope='Same-input direct-sum scale lower transfer plus classical Pratt conditional all-N upper; no new global asymptotic bound',
        counts=dict(counts),conductors=conductors,
        reusedLowerBaselines=['164: Poonen universal worst comparisons','187: arbitrary-word actual move entropy'])
    (ROOT/'scratch-root-cofinite-minimax-scale-bridge-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=432,counts=dict(counts)),ensure_ascii=False))


if __name__=='__main__':main()
