"""Independent ordinary insertion/affine agreement and exact recurrence audit.

No old sources, kernels or verifiers imported. Full words and bounded
samples are distinguished from the symbolic all-size proof.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from math import comb,isqrt
from random import Random
import json


def input_state(H,k):
    odds=list(range(1,2*H,2));evens=list(range(0,2*H,2))
    return odds+(evens[-k:]+evens[:-k] if k else evens)


def phi(x,H):
    return sum((F(1,max(p,j)) for p,a in enumerate(sorted(x[:H],reverse=True),1)
                for j,b in enumerate(sorted(x[H:]),1) if a>b),F(0))


def check_history(H,k,word,counters):
    a=input_state(H,k);ell=1;r=-2*k;t=0;W=flips=0
    bound=k*(k+1)*(2*k+5)
    for d in word:
        s=(ell-r-1)//2
        active=d<=s
        if active:ell,r=r+2*d,ell-2*d;flips+=1
        gap=H+d;fee=0
        for i in range(gap,2*H):
            key=a[i];j=i
            while j>=gap and a[j-gap]>key:
                a[j]=a[j-gap];j-=gap;fee+=1
            a[j]=key
        if d<=k:
            t+=1
            b=k*(t+1)
            for i in range(b,H-b):
                assert a[i]==2*i+ell and a[H+i]==2*i+r
                counters['coreSlotChecks']+=2
            assert abs(fee-H*int(active))<=2*k*(k+2)+k
        else:
            assert fee==0 and not active
        W+=fee;counters['ordinaryPrefixChecks']+=1
        assert ell-r<=2*k+1
    assert abs(W-H*flips)<=bound
    counters['wordwiseBoundaryChecks']+=1
    return W,flips


def main():
    counters=dict(coreSlotChecks=0,ordinaryPrefixChecks=0,wordwiseBoundaryChecks=0)
    f=[];harmonic=[F(0)];recurrencechecks=0
    for k in range(257):
        f.append(1+sum((f[2*d-k-1] for d in range(k+1) if 2*d-k-1>=0),F(0))/(k+1))
        if k:
            q=(k+1)//2
            assert f[k]==2-F(comb(2*q,q),4**q)
        assert f[k]<2
        recurrencechecks+=1
        harmonic.append(harmonic[-1]+F(1,k+1))
    fullwords=restrictedwords=samplewords=0;reports=[]
    for H in range(1,8):
        for k in range(H):
            cost=reference=0;words=0
            for word in permutations(range(H)):
                w,n=check_history(H,k,word,counters)
                cost+=w;reference+=n;words+=1
            assert F(reference,words)==f[k]
            assert abs(F(cost,words)-H*f[k])<=k*(k+1)*(2*k+5)
            fullwords+=words
            if k in [0,1,H-1]:reports.append(dict(H=H,k=k,words=words,
                                                actualMean=str(F(cost,words)),affineMean=str(f[k])))
    # Larger H but complete relative active law, genuinely k+1 factorial.
    for H in [20,40,100]:
        for k in range(5):
            cost=reference=0;words=0
            for activeword in permutations(range(k+1)):
                w,n=check_history(H,k,activeword,counters)
                cost+=w;reference+=n;words+=1
            assert F(reference,words)==f[k]
            assert abs(F(cost,words)-H*f[k])<=k*(k+1)*(2*k+5)
            restrictedwords+=words
    rng=Random(396)
    for H in [15,50,200,1000]:
        for k in sorted({0,1,2,3,min(H-1,isqrt(isqrt(H))),H//3,H-1}):
            for _ in range(8):
                word=list(range(H));rng.shuffle(word)
                check_history(H,k,word,counters);samplewords+=1
    phichecks=0
    for H in range(1,101):
        n=(H+1)//2
        closed=4*n-2*H-harmonic[n]+2*(H+1)*(harmonic[H]-harmonic[n])
        for k in sorted({0,H//3,H-1}):
            assert phi(input_state(H,k),H)==closed;phichecks+=1
    scalingchecks=0
    for H in [16,81,256,625,1296,10000,1000000,100000000]:
        k=isqrt(isqrt(H))
        assert k**4<=H<(k+1)**4 and k<H
        E=k*(k+1)*(2*k+5)
        assert E<=2*k**3+7*k**2+5*k
        scalingchecks+=1
    audit=dict(scope='Actual cyclic-offset macro COLOR family: affine interior with wordwise polynomial boundary and necessary Phi factor',
               leanVerified=False,exactReflectionRecurrenceChecks=recurrencechecks,
               completeFullColorWords=fullwords,completeRestrictedActiveWords=restrictedwords,
               largerSampledHistories=samplewords,initialPhiIdentities=phichecks,
               integerScalingChecks=scalingchecks,**counters,
               selectedExactReports=reports,
               boundary='|W-H F_k|<=k(k+1)(2k+5) wordwise',
               allSizeConclusion='k=floor(H^1/4): E_COLOR W/H ->2 and E_COLOR W/Phi ->1/log2',
               unresolved='General finite constant Phi comparison, linear macroband upper and final main/secondary problems')
    Path('scratch-root-cyclic-offset-affine-color-amplification-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
