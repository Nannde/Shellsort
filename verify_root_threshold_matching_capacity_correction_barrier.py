"""Independent threshold matching-capacity candidate counterexamples.

Greedy chain matching is crosschecked by exhaustive assignment, never
used alone as an independent optimizer proof. No frozen imports.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations
from math import comb
import json


def h(n):return sum((F(1,k) for k in range(1,n+1)),F(0))


def capacities(x,H,n,independent=False):
    L=[i for i in range(H) if x[i]>=n]
    R=[j for j in range(H) if x[H+j]<n]
    pos=0
    for j in R:
        if pos<len(L) and L[pos]<=j:pos+=1
    mu=pos
    if independent:
        @lru_cache(None)
        def optimal(i,used):
            if i==len(L):return 0
            best=optimal(i+1,used)
            for t,j in enumerate(R):
                if not(used>>t&1) and L[i]<=j:
                    best=max(best,1+optimal(i+1,used|1<<t))
            return best
        assert mu==optimal(0,0)
    activeL=[i for i in L if any(i<=j for j in R)]
    activeR=[j for j in R if any(i<=j for i in L)]
    return max(len(L),len(R)),max(len(activeL),len(activeR)),mu


def potentials(x,H,independent=False):
    globalpot=activepot=F(0)
    for n in range(1,2*H):
        c,ca,mu=capacities(x,H,n,independent)
        assert 0<=mu<=min(c,ca)
        globalpot+=h(c)-h(c-mu)
        activepot+=h(ca)-h(ca-mu)
    return globalpot,activepot


def run(x,H,word):
    a=list(x);fee=0
    for d in word:
        gap=H+d
        for i in range(gap,2*H):
            key=a[i];j=i
            while j>=gap and a[j-gap]>key:
                a[j]=a[j-gap];j-=gap;fee+=1
            a[j]=key
    return a,fee


def main():
    states=thresholdchecks=0
    for H in range(1,5):
        for x in permutations(range(2*H)):
            potentials(x,H,True);states+=1;thresholdchecks+=2*H-1
    fullwords=rotationwords=0
    f=[]
    for k in range(8):
        f.append(1+sum((f[2*d-k-1] for d in range(k+1) if 2*d-k-1>=0),F(0))/(k+1))
    for H in range(1,8):
        paired=list(range(1,2*H,2))+list(range(0,2*H,2))
        rotated=list(range(H,2*H))+list(range(H))
        cost=0;words=0
        for word in permutations(range(H)):
            terminal,fee=run(paired,H,word)
            assert fee==H and potentials(terminal,H)==(0,0)
            fullwords+=1
            _,c=run(rotated,H,word);cost+=c;words+=1;rotationwords+=1
        assert F(cost,words)==sum(f[:H])<2*H
    parameterchecks=0
    for H in range(1,101):
        paired=list(range(1,2*H,2))+list(range(0,2*H,2))
        rotated=list(range(H,2*H))+list(range(H))
        g,a=potentials(paired,H)
        delta=sum((F(1,max(H-r,r+1)) for r in range(H)),F(0))
        assert g==delta<=2 and a==H
        _,a=potentials(rotated,H)
        assert a==(2*H+1)*h(H)-2*H
        parameterchecks+=1
    before=(4,2,5,0,3,1)
    after,fee=run(before,3,[1])
    assert after==[3,1,5,0,4,2] and fee==2
    v=potentials(before,3,True)[1];w=potentials(after,3,True)[1]
    assert w-v==F(1,3)
    audit=dict(scope='Two explicit harmonic matching-capacity candidate failures; not all geometry potentials',
               leanVerified=False,completeSmallInputStates=states,
               independentMaximumMatchingThresholdChecks=thresholdchecks,
               completePairedColorWords=fullwords,completeRotationColorWords=rotationwords,
               allSizeFormulaParameterChecks=parameterchecks,
               nonmonotoneWitness=dict(input=list(before),output=after,diagonal=1,fee=fee,
                                       activePotentialBefore=str(v),activePotentialAfter=str(w)),
               globalCandidateFailure='paired W=H, Psi_global<=2',
               activeCandidateFailure='rotation Psi_active=(2H+1)h_H-2H=Theta(H log H), actual EW<2H',
               unresolved='Joint colored-chain potential, accumulated geometry debt and full main/secondary bounds')
    Path('scratch-root-threshold-matching-capacity-correction-barrier-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
