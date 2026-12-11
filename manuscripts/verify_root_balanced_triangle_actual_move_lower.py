"""Independent actual-move/drop audit; §368 source facts explicitly reused.

No constructor/kernel/laboratory/old-verifier imports; no frozen evidence
is rewritten. This writes its own audit, freeze after registration.
"""
from pathlib import Path
from itertools import permutations
from fractions import Fraction as F
import random
import json


def inv(x):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))


def insertion_swaps(x,q):
    a=list(x);W=drop=0
    for i in range(q,len(a)):
        j=i
        while j>=q and a[j-q]>a[j]:
            low=a[j];high=a[j-q]
            delta=1+2*sum(low<a[t]<high for t in range(j-q+1,j))
            assert 1<=delta<=2*q-1
            a[j],a[j-q]=a[j-q],a[j];j-=q;W+=1;drop+=delta
    return a,W,drop


def main():
    exchanges=histories=passes=moves=totaldrops=parameterCases=0
    for n in range(2,8):
        for p in permutations(range(n)):
            I=inv(p)
            for i in range(n):
                for j in range(i+1,n):
                    if p[i]<p[j]:continue
                    y=list(p);y[i],y[j]=y[j],y[i]
                    expected=1+2*sum(p[j]<p[t]<p[i] for t in range(i+1,j))
                    assert I-inv(y)==expected<=2*(j-i)-1
                    exchanges+=1
    rng=random.Random(369061)
    for n in range(2,65):
        for _ in range(8):
            x=list(range(n));rng.shuffle(x);G=rng.randrange(1,n)
            # All earlier selected long gaps are ACTUALLY fixed on x.
            prefix=[q for q in range(n-1,G,-1)
                    if all(x[i]<x[i+q] for i in range(n-q))]
            suffix=[rng.randrange(1,G+1) for _ in range(8)]+[1]
            cur=x;W=D=0
            for index,q in enumerate(prefix+suffix):
                before=inv(cur);cur,w,drop=insertion_swaps(cur,q)
                assert before-inv(cur)==drop
                if index<len(prefix):assert w==0
                else:assert drop<=(2*G-1)*w
                W+=w;D+=drop;passes+=1
            assert cur==list(range(n)) and D==inv(x)
            assert (2*G-1)*W>=inv(x)
            histories+=1;moves+=W;totaldrops+=D
    sampleRatios=[]
    for K in range(12,4097):
        B=1<<K;Q=1<<(K//4);A=B*Q//16
        # Source lemma Inv>=NdA/8192 and d>=2 imply these comparisons
        # without constructing any astronomical finite array or d.
        assert A*16==B*Q
        assert F(A,16384)==F(B*Q,262144)
        assert F(B*Q,262144)/(K*B)==F(Q,262144*K)
        assert (2*Q)**4>=B and Q**4<=B
        parameterCases+=1
        if K in [12,32,64,128,256,512,1024,2048,4096]:
            sampleRatios.append(dict(K=K,lowerMoveToNLogN=str(F(Q,262144*K))))
    audit=dict(scope='Actual full-word movement lower for balanced architecture, reusing §368 finite source; not a universal all-word lower or comparison rejection.',
               leanVerified=False,sourceLemma='Frozen §368 full-prefix admission and finite inversion-pair lower',
               invertedExchangeIdentities=exchanges,actualWholeHistories=histories,
               actualCompletePasses=passes,actualMoves=moves,actualInversionDrops=totaldrops,
               parameterCases=parameterCases,ratioSamples=sampleRatios)
    Path('scratch-root-balanced-triangle-actual-move-lower-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({key:audit[key] for key in audit if key!='ratioSamples'},ensure_ascii=False))


if __name__=='__main__':main()
