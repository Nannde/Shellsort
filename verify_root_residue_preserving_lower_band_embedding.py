"""Independent q-preserving actual older/selected insertion history audit.

No frozen source or verifier imports. Whole core ranks and standalone
relative participant arrays are constructed independently.
"""
from pathlib import Path
from itertools import permutations
from fractions import Fraction as F
from random import Random
import json


def step(x,g):
    y=list(x);W=C=0
    for i in range(g,len(y)):
        key=y[i];j=i
        while j>=g:
            C+=1
            if y[j-g]<key:break
            y[j]=y[j-g];j-=g;W+=1
        y[j]=key
    return y,W,C


def build(p,q):
    t=2*p;n=t*q;H=1
    while H<2*n:H*=2
    assert H%q==0;T=H//q;M=T+t;N=4*H
    x=[M*(q-1-i%q)+i//q for i in range(H+n)]+list(range(H+n,N))
    macro=[2*t*(q-1-i%q)+i//q for i in range(2*n)]
    assert sorted(x)==list(range(N)) and all(x[i]<x[i+q] for i in range(N-q))
    S=sorted([4**j for j in range(p)]+[q*j for j in range(1,p+1)])
    return x,macro,n,H,S


def compress(values):
    ranks={a:r for r,a in enumerate(sorted(values))}
    return [ranks[a] for a in values]


def main():
    rng=Random(416);older=olderC=prefixes=qchecks=words=0;reports=[]
    for p,q in [(1,2),(2,8),(3,32),(4,128)]:
        x,macro,n,H,S=build(p,q);N=len(x)
        old=list(range(2*H,N));rng.shuffle(old);entry=list(x)
        for g in old:
            entry,w,c=step(entry,g)
            assert entry==x and w==0;older+=1;olderC+=c
        chosen=permutations(S) if p<=3 else [rng.sample(S,len(S)) for _ in range(8)]
        total=F(0);count=0
        for word in chosen:
            y=entry.copy();z=macro.copy();fee=0;threshold=0;t=2*p
            for a in word:
                y,w,c=step(y,H+a);z,w0,_=step(z,n+a)
                assert w==w0 and compress(y[:n]+y[H:H+n])==z
                assert y[n:H]==x[n:H] and y[H+n:]==x[H+n:]
                assert all(y[i]<y[i+q] for i in range(N-q));qchecks+=1
                if a>=q:assert w==0
                else:
                    success=a>threshold
                    assert w==(t*(q-a) if success else 0)
                    if success:threshold=2*a-threshold-1
                fee+=w;prefixes+=1
            total+=fee;count+=1;words+=1
        if p<=3:
            exact=t*sum((F(q-4**j,p-j) for j in range(p)),F(0))
            assert total/count==exact
        reports.append(dict(p=p,q=q,N=N,H=H,n=n,selectedWords=count,
                            scope='Complete selected word law' if p<=3 else 'Eight sampled selected words only'))
    params=0
    for p in range(1,51):
        q=16**p;n=2*p*q;H=1
        while H<2*n:H*=2
        assert H%q==0 and 2*n<=H<4*n and H+n<2*H
        assert max(q*j for j in range(1,p+1))<H;params+=1
    audit=dict(scope='Residue-sorted lower dyadic band entry with genuinely held all long gaps and selected record traffic',
               leanVerified=False,literalInputFamilies=len(reports),reports=reports,
               genuinelyCompletedOlderZeroMovePasses=older,actualOlderKeyComparisons=olderC,
               selectedNumericalWords=words,sameInputParticipantCheckpoints=prefixes,
               globalQSortedSelectedPrefixChecks=qchecks,exactDyadicScaleParameters=params,
               allSizeResult='q-sorted and allg>=2H-held entry still admits sparse-band mean Theta(N log log N)',
               boundary='Selected band only; older full support scans paid; no fullband uniform or arbitrary schedule lower')
    Path('scratch-root-residue-preserving-lower-band-embedding-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
