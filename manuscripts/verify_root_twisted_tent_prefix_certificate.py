"""Independent exact drops, max-b admission and literal arbitrary-word lower.

No constructor, kernel, discovery or frozen verifier imported.
"""
from pathlib import Path
from math import gcd
import random
import json


def drop(f,s):return max(f[r]-f[(r+s)%len(f)] for r in range(len(f)))


def literal(a,q):
    b=a[:];W=C=0
    for i in range(q,len(b)):
        key=b[i];j=i
        while j>=q:
            C+=1
            if b[j-q]<key:break
            b[j]=b[j-q];j-=q;W+=1
        b[j]=key
    return b,W,C


def main():
    rng=random.Random(35420261014)
    stats=dict(exactCyclicDropChecks=0,twistedAllResidueAdmissionChecks=0,
               exactBPriceChecks=0,literalWholeHistories=0,literalPasses=0,
               literalMoves=0,literalComparisons=0,protectedPairCounts=0,
               targetLowerChecks=0,oddPeriodFloorChecks=0)
    for d in range(2,33):
        for a in range(1,9):
            for b in range(1,13):
                f=[min(a*r,b*(d-r)) for r in range(d)]
                for s in range(d):
                    assert drop(f,s)==min(b*s,a*(d-s))
                    stats['exactCyclicDropChecks']+=1
        L=d//2
        assert 8*L*(L+1)>=d*d
        if d%2:stats['oddPeriodFloorChecks']+=1
    # Exact cap over the full family versus direct physical old-gap orders.
    for _ in range(400):
        d=rng.randrange(2,15);a=rng.randrange(1,8)
        t=rng.choice([t for t in range(1,d) if gcd(t,d)==1])
        old=[rng.randrange(1,4*a*d*d) for _ in range(8)]
        cap=None
        for g in old:
            s=(t*g)%d;c=(g-1)//d
            if s and c<a*(d-s):
                price=c//s;cap=price if cap is None else min(cap,price)
        for b in range(1,2*a*d+2):
            f=[min(a*((t*r)%d),b*(d-(t*r)%d)) for r in range(d)]
            v=[d*x-sum(f) for x in f]
            assert len({(r+v[r])%d for r in range(d)})==d
            direct=True
            for g in old:
                actual=all(g+v[(r+g)%d]-v[r]>0 for r in range(d))
                s=(t*g)%d;c=(g-1)//d
                assert actual==(c>=min(b*s,a*(d-s)))
                stats['twistedAllResidueAdmissionChecks']+=1
                direct&=actual
            assert direct==(cap is None or b<=cap)
            stats['exactBPriceChecks']+=1
    rows=[]
    for trial in range(48):
        d=[2,3,4,5,7,8,9,12][trial%8];a=1+trial%4;b=1+trial%7
        q=rng.choice([q for q in range(1,a*d) if gcd(q,d)==1])
        t=(-pow(q,-1,d))%d;L=b*d//(a+b);Vbar=a*d*d
        n=8*Vbar+trial%3
        f=[min(a*((t*r)%d),b*(d-(t*r)%d)) for r in range(d)]
        v=[d*x-sum(f) for x in f];V=max(map(abs,v))
        assert V<=Vbar and len({(r+v[r])%d for r in range(d)})==d
        legal=[g for g in range(1,min(n,4*Vbar)+1)
               if (g-1)//d>=min(b*((t*g)%d),a*(d-(t*g)%d))]
        prefix=[rng.choice(legal) for _ in range(7)]+[n+2,n+2]
        # Deliberately include arbitrary order and repetitions in both sides.
        suffix=[rng.randrange(1,n+3) for _ in range(4)]+[1,3,1]
        word=prefix+[q]+suffix
        raw=[i+v[i%d] for i in range(n)];initial=raw[:]
        # Protected counts by real original numerical keys and positions.
        pos={key:i for i,key in enumerate(raw)};pairs=0;rootcounts=[0]*d
        for key in range(2*Vbar,n-Vbar):
            i=pos[key];u=(t*i)%d;rootcounts[u]+=1
            if u>L:continue
            for k in range(1,u+1):
                j=i+k*q
                assert 0<=j<n
                partner=raw[j]
                assert key-partner==(a*d-q)*k>0
                assert Vbar<=partner<n-Vbar
                pairs+=1
        assert all(2*d*c>=n for c in rootcounts)
        assert pairs*4*d>=n*L*(L+1)
        W=C=targetW=0
        for index,g in enumerate(word):
            before=raw;raw,w,c=literal(raw,g)
            if index<len(prefix):assert raw==before and w==0
            if index==len(prefix):
                targetW=w;assert w>=pairs
                assert w*4*d>=n*L*(L+1)
                if b>=a:assert w*32>=n*d
            W+=w;C+=c;stats['literalPasses']+=1
        assert raw==sorted(initial) and W>=targetW and C>=W
        stats['literalWholeHistories']+=1
        stats['literalMoves']+=W;stats['literalComparisons']+=C
        stats['protectedPairCounts']+=pairs;stats['targetLowerChecks']+=1
        rows.append(dict(N=n,d=d,a=a,b=b,t=t,q=q,L=L,
                         prefix=prefix,word=word,protectedPairs=pairs,
                         targetMoves=targetW,wholeMoves=W,wholeComparisons=C))
    audit=dict(scope='Analytic arbitrary-fixed-word exact twisted-tent family admission and source lower; not all-input upper or final optimum.',
               **stats,finiteRows=rows)
    Path('scratch-root-twisted-tent-prefix-certificate-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='finiteRows'}),flush=True)


if __name__=='__main__':main()
