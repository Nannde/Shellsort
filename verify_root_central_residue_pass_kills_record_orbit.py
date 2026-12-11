"""Independent whole-input insertion and ALL post-central macro gaps.

No frozen kernels or verifiers imported. Participant compression and
lower-band construction are separately calculated and tested.
"""
from pathlib import Path
from fractions import Fraction as F
from random import Random
import json


def source(q,t):return [2*t*(q-1-i%q)+i//q for i in range(2*t*q)]


def step(x,g):
    y=list(x);fee=C=0
    for i in range(g,len(y)):
        key=y[i];j=i
        while j>=g:
            C+=1
            if y[j-g]<key:break
            y[j]=y[j-g];j-=g;fee+=1
        y[j]=key
    return y,fee,C


def main():
    states=postgaps=qchecks=0;reports=[]
    for q in range(2,41):
        for t in [1,2,3,7]:
            n=q*t;x=source(q,t);a=(q+1)//2
            y,w,c=step(x,n+a)
            assert w==t*(q//2) and c==n-a
            assert all(y[i]<y[i+q] for i in range(2*n-q));qchecks+=1
            for gap in range(n,2*n):
                z,ww,_=step(y,gap);assert z==y and ww==0;postgaps+=1
            states+=1
            if q in [2,3,16,40] and t==7:reports.append(dict(q=q,t=t,N=2*n,centralFee=w,centralComparisons=c))
    rng=Random(418);suffixes=0
    for p in range(1,6):
        q=2*4**(p-1);t=2*p;n=t*q;x=source(q,t);y,w,_=step(x,n+(q+1)//2)
        S=[4**j for j in range(p)]+[k*q for k in range(1,p+1)]
        shifted=[(p-1-j)*q+4**j for j in range(p)]
        for word in [sorted(S),sorted(S,reverse=True),rng.sample(S,len(S)),sorted(shifted,reverse=True)]:
            z=y.copy()
            for a in word:z,fee,_=step(z,n+a);assert fee==0 and z==y;suffixes+=1
    lowerfamilies=olderpasses=olderC=lowergaps=0
    for q,t in [(4,2),(8,4),(16,4),(32,6)]:
        n=q*t;H=1
        while H<2*n:H*=2
        T=H//q;M=T+t;N=4*H
        x=[M*(q-1-i%q)+i//q for i in range(H+n)]+list(range(H+n,N))
        assert sorted(x)==list(range(N))
        cur=x.copy()
        for g in range(N-1,2*H-1,-1):
            cur,w,c=step(cur,g);assert cur==x and w==0;olderpasses+=1;olderC+=c
        y,w,_=step(cur,H+(q+1)//2)
        assert w==t*(q//2) and all(y[i]<y[i+q] for i in range(N-q))
        for g in range(H,2*H):
            z,w,_=step(y,g);assert z==y and w==0;lowergaps+=1
        assert y[n:H]==x[n:H] and y[H+n:]==x[H+n:]
        lowerfamilies+=1
    audit=dict(scope='Exact one central-residue pass repairs explicit q-major record sources and makes ALL later macro passes inert',
               leanVerified=False,ordinaryNumericInputStates=states,
               allPostCentralMacroPassChecks=postgaps,globalQOrderOutputChecks=qchecks,
               sparseGridAndQuotientSuffixPassChecks=suffixes,
               literalLowerBandFamilies=lowerfamilies,
               genuinelyCompletedOlderZeroMovePasses=olderpasses,
               actualOlderKeyComparisons=olderC,
               allPostCentralLowerBandGapChecks=lowergaps,selectedReports=reports,
               exactCentralCost='t floor(q/2), comparisons n-ceil(q/2)',
               boundary='Explicit q-major profile only, not every q-sorted input or a full sorting schedule; main/secondary OPEN')
    Path('scratch-root-central-residue-pass-kills-record-orbit-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
