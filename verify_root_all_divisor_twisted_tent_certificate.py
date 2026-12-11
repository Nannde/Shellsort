"""Independent cross-class admission and literal all-divisor source lowers.

No constructor/kernel/previous verifier imports. All old cross-class gaps
are literally executed on a single original global source.
"""
from math import gcd
from pathlib import Path
import random
import json


def literal(a,q):
    out=a[:];W=C=0
    for i in range(q,len(out)):
        key=out[i];j=i
        while j>=q:
            C+=1
            if out[j-q]<key:break
            out[j]=out[j-q];j-=q;W+=1
        out[j]=key
    return out,W,C


def tests(g,k,D,t):
    z,e=divmod(g,k)
    return {(t*z)%D} if e==0 else {(t*z)%D,(t*(z+1))%D}


def source(k,D,t,a,b):
    f=[min(a*((t*u)%D),b*(D-(t*u)%D)) for u in range(D)]
    S=sum(f)
    return [k*(D*f[r//k]-S) for r in range(k*D)]


def main():
    rng=random.Random(35520261014)
    stats=dict(exactCrossClassMinChecks=0,fullFamilyBPriceChecks=0,
               zeroOrOneShiftCrossClassCases=0,literalGlobalHistories=0,
               literalPasses=0,literalMoves=0,literalComparisons=0,
               actualOldCrossClassPasses=0,protectedTargetPairs=0,
               allDivisorTargetLowerChecks=0,zeroQuotientAtomChecks=0)
    for k in range(1,7):
        for D in range(2,15):
            d=k*D
            for t in range(1,D):
                if gcd(t,D)!=1:continue
                for a,b in [(1,1),(2,5),(5,2),(3,7)]:
                    v=source(k,D,t,a,b)
                    assert len({(r+v[r])%d for r in range(d)})==d
                    for g in range(1,4*d+2):
                        phases=tests(g,k,D,t)
                        price=max(min(b*s,a*(D-s)) for s in phases)
                        actual=min(g+v[(r+g)%d]-v[r] for r in range(d))
                        assert actual==g-d*price and actual!=0
                        assert (actual>0)==((g-1)//d>=price)
                        stats['exactCrossClassMinChecks']+=1
                        if g%k:stats['zeroOrOneShiftCrossClassCases']+=1
    for trial in range(120):
        k=rng.randrange(2,6);D=rng.randrange(2,12);d=k*D
        Q0=rng.choice([z for z in range(1,4*D) if gcd(z,D)==1]);q=k*Q0
        t=(-pow(Q0,-1,D))%D;a=Q0//D+1
        old=[rng.randrange(1,5*a*d*D) for _ in range(8)]
        cap=None
        for g in old:
            c=(g-1)//d
            for s in tests(g,k,D,t):
                if s and c<a*(D-s):
                    cap=c//s if cap is None else min(cap,c//s)
        for b in range(1,3*D):
            v=source(k,D,t,a,b)
            direct=all(g+v[(r+g)%d]-v[r]>0 for g in old for r in range(d))
            assert direct==(cap is None or b<=cap)
            stats['fullFamilyBPriceChecks']+=1
    rows=[]
    for trial in range(40):
        k=2+trial%4;D=[2,3,4,5,7,8][trial%6];a=1+trial%3;b=1+trial%5
        Q0=rng.choice([z for z in range(1,a*D) if gcd(z,D)==1]);q=k*Q0
        t=(-pow(Q0,-1,D))%D;d=k*D;Vbar=k*a*D*D;n=8*Vbar+trial%3
        v=source(k,D,t,a,b);assert max(map(abs,v))<=Vbar
        legal=[g for g in range(1,4*Vbar+1)
               if all((g-1)//d>=min(b*s,a*(D-s)) for s in tests(g,k,D,t))]
        cross=[g for g in legal if g%k]
        assert cross
        prefix=[rng.choice(legal) for _ in range(5)]+[rng.choice(cross)]*2
        suffix=[rng.randrange(1,n+3) for _ in range(3)]+[1,3,1]
        word=prefix+[q]+suffix
        raw=[i+v[i%d] for i in range(n)];initial=raw[:]
        assert len(set(raw))==n
        positions={key:i for i,key in enumerate(raw)};pairs=0
        L=b*D//(a+b);counts=[0]*d
        for key in range(2*Vbar,n-Vbar):
            i=positions[key];r=i%d;counts[key%d]+=1;u=(t*(r//k))%D
            if u>L:continue
            for h in range(1,u+1):
                j=i+h*q;assert 0<=j<n
                smaller=raw[j]
                assert key-smaller==k*(a*D-Q0)*h>0
                assert Vbar<=smaller<n-Vbar
                pairs+=1
        assert all(2*d*c>=n for c in counts)
        assert 4*D*pairs>=n*L*(L+1)
        W=C=target=0
        for index,g in enumerate(word):
            before=raw;raw,w,c=literal(raw,g)
            if index<len(prefix):
                assert raw==before and w==0
                if g%k:stats['actualOldCrossClassPasses']+=1
            if index==len(prefix):
                target=w;assert w>=pairs and 4*D*w>=n*L*(L+1)
                if b>=a:assert 32*w>=n*D
                stats['allDivisorTargetLowerChecks']+=1
            W+=w;C+=c;stats['literalPasses']+=1
        assert raw==sorted(initial) and C>=W>=target
        stats['literalGlobalHistories']+=1;stats['literalMoves']+=W
        stats['literalComparisons']+=C;stats['protectedTargetPairs']+=pairs
        rows.append(dict(N=n,k=k,D=D,d=d,q=q,t=t,a=a,b=b,L=L,
                         oldWord=prefix,wholeWord=word,targetMoves=target,
                         protectedPairs=pairs,wholeMoves=W,wholeComparisons=C))
    for k in range(1,40):
        v=source(k,1,0,3,5);assert v==[0]*k
        stats['zeroQuotientAtomChecks']+=1
    audit=dict(scope='Analytic arbitrary-word all-gcd synchronized tent-family exact old cross-class admission and finite source lower; not optimal complexity theorem.',
               **stats,finiteRows=rows)
    Path('scratch-root-all-divisor-twisted-tent-certificate-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='finiteRows'}),flush=True)


if __name__=='__main__':main()
