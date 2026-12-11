"""Independent actual inner-frontier counts, entry triples and block families.

No kernel, candidate, prior verifier or discovery import. All fees are
ordinary standard insertion key comparisons and successful chain shifts.
"""
from itertools import permutations,combinations
from pathlib import Path
import random
import json


def inv(x,q=1):
    return [(i,e) for e in range(q,len(x)) for i in range(e-q,-1,-q) if x[i]>x[e]]


def triples(z,q=1):
    return sum(z[i]>z[e]>z[l] and (e-i)%q==0 for i,e,l in combinations(range(len(z)),3))


def insertion(entry,q,stats):
    x=entry[:];W=C=frontier=records=0
    for e in range(q,len(x)):
        key=x[e];assert key==entry[e]
        j=e;local=0
        if not any(entry[i]<key for i in range(e-q,-1,-q)):records+=1
        while j>=q:
            C+=1
            if x[j-q]<key:break
            suffix=sum(v<key for v in x[e+1:])
            assert suffix==sum(v<entry[e] for v in entry[e+1:])
            frontier+=suffix
            x[j]=x[j-q];j-=q;W+=1;local+=1
            stats['actualFrontierExchangeChecks']+=1
        x[j]=key
        Aq=sum(entry[i]>entry[e] for i in range(e-q,-1,-q))
        assert local==Aq
        stats['originalActiveKeyShiftCounts']+=1
    assert W==len(inv(entry,q)) and C==W+max(len(entry)-q,0)-records
    f=sum(sum(entry[i]>entry[e] for i in range(e-q,-1,-q))*
          sum(entry[l]<entry[e] for l in range(e+1,len(entry))) for e in range(q,len(entry)))
    assert frontier==f
    stats['completePassFrontierIdentities']+=1
    return x,W,C,frontier,records


def main():
    rng=random.Random(36020261014)
    stats=dict(actualFrontierExchangeChecks=0,originalActiveKeyShiftCounts=0,
               completePassFrontierIdentities=0,directTripleIdentities=0,
               actualOldAdditiveTriangleChecks=0,actualPairHoleOverlapBounds=0,
               zeroFinalHoleTriangleChecks=0,fullOriginalWordHistories=0,
               cubicBirthFamilies=0,exactRecordAndWholeFeeChecks=0,
               oversizedGapLiteralNoops=0,activeEarlierLongGapChecks=0)
    for n in range(2,8):
        for x in permutations(range(n)):
            for q in range(1,n):
                out,W,C,F,R=insertion(list(x),q,stats)
                assert F==triples(x,q);stats['directTripleIdentities']+=1
    for trial in range(80):
        n=rng.randrange(4,21);x=rng.sample(range(n),n);old=[]
        for q in [rng.randrange(1,n+3) for _ in range(10)]+[1]:
            S=[False]*n;S[0]=True
            for L in range(1,n):S[L]=any(g<=L and S[L-g] for g in old)
            entry=x[:];count=0
            for i,e,l in combinations(range(n),3):
                if entry[i]>entry[e]>entry[l]:
                    alpha=e-i;beta=l-e
                    assert not S[alpha] and not S[beta] and not S[alpha+beta]
                    stats['actualOldAdditiveTriangleChecks']+=1
                    count+=(alpha%q==0)
            bound=0
            for i,e in inv(entry,q):
                alpha=e-i
                H=sum(not S[beta] and not S[alpha+beta] for beta in range(1,n-e))
                right=sum(entry[l]<entry[e] for l in range(e+1,n))
                assert right<=H;bound+=H
                stats['actualPairHoleOverlapBounds']+=1
            x,W,C,F,R=insertion(entry,q,stats)
            assert F==count and F<=bound
            if q==1 and n>3 and S[2] and S[3]:
                assert F==0;stats['zeroFinalHoleTriangleChecks']+=1
            old.append(q)
        assert x==list(range(n));stats['fullOriginalWordHistories']+=1
    rows=[]
    for m in list(range(1,41))+[64,128,256]:
        z=[r*m+s for r in [2,3,0,4,1] for s in range(m)];n=5*m
        # Direct 321 test on small arrays; analytic block order verifies all.
        if m<=5:assert triples(z)==0
        for g in [n,n+1,2*n]:
            u,W,C,F,R=insertion(z,g,stats)
            assert u==z and W==F==C==0
            stats['oversizedGapLiteralNoops']+=1
        earlier,W,C,F,R=insertion(z,4*m,stats)
        assert W==m and earlier!=z
        stats['activeEarlierLongGapChecks']+=1
        y,Wg,Cg,Fg,Rg=insertion(z,3*m,stats)
        assert y==[r*m+s for r in [2,1,0,4,3] for s in range(m)]
        assert Wg==m and Cg==2*m and Fg==0
        identity,W1,C1,F1,R1=insertion(y,1,stats)
        assert identity==list(range(n)) and W1==4*m*m and R1==2
        assert F1==m**3 and C1==4*m*m+5*m-3
        assert Wg+W1==4*m*m+m and Cg+C1==4*m*m+7*m-3
        if m<=5:assert triples(y)==m**3
        stats['cubicBirthFamilies']+=1;stats['exactRecordAndWholeFeeChecks']+=1
        rows.append(dict(m=m,N=n,entryDecreasingTriples=0,
                         afterGapDecreasingTriples=F1,gap=3*m,
                         prefixMoves=Wg,prefixComparisons=Cg,
                         wholeMoves=Wg+W1,wholeComparisons=Cg+C1,
                         finalPassFrontierTraffic=F1))
    audit=dict(scope='Exact all-input cumulative unprocessed-frontier/triple identity and old additive-hole bound; cubic birth/overcharge family, NOT Shellsort complexity lower or candidate rejection.',
               **stats,familyRows=rows)
    Path('scratch-root-frontier-triple-traffic-and-cubic-birth-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='familyRows'}),flush=True)


if __name__=='__main__':main()
