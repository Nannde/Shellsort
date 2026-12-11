"""Independent inversion-upset, literal-chain and periodic pair checks.

No candidate, affine kernel, discovery code or frozen verifier imported.
General theorem is analytic; this audit checks distinct implementation paths.
"""
from itertools import permutations
from pathlib import Path
import json
import random


def reserve(a,lo,hi):
    return sum(a[i]>a[j] and (a[j]<lo or a[i]>=hi)
               for i in range(len(a)) for j in range(i+1,len(a)))


def chain_pairs(a,q,lo,hi):
    core=boundary=0
    for i in range(len(a)):
        for j in range(i+q,len(a),q):
            if a[i]>a[j]:
                if lo<=a[j]<a[i]<hi:core+=1
                else:boundary+=1
    return core,boundary


def literal(a,q,lo,hi,stats):
    b=a[:];w=c=e=0
    for i in range(q,len(a)):
        j=i
        # Adjacent-chain exchanges follow precisely insertion's successive
        # successful shifts, and expose the original keys of each exchange.
        while j>=q:
            c+=1
            if b[j-q]<b[j]:break
            boundary=int(b[j]<lo or b[j-q]>=hi)
            before=reserve(b,lo,hi)
            b[j-q],b[j]=b[j],b[j-q]
            after=reserve(b,lo,hi)
            assert before-after>=boundary
            stats['literalWeightedSwapChecks']+=1
            e+=boundary;w+=1;j-=q
    return b,w,c,e


def infinite_pairs(v,q):
    """Count actual partners; move every original key to its chain rank.

    No canonical residue-fold or imported chain-sort formula. Bounded
    displacement excludes inversions at physical separation >=2V.
    """
    d=len(v);V=max(map(abs,v));out=[None]*d;by_numeric=[0]*d
    for r in range(d):
        key=r+v[r];smaller=larger=0
        for t in range(1,2*V//q+1):
            right=r+t*q;left=r-t*q
            smaller+=int(right+v[right%d]<key)
            larger+=int(left+v[left%d]>key)
        pos=r+q*(smaller-larger)
        assert out[pos%d] is None
        out[pos%d]=key-pos
        by_numeric[key%d]+=smaller
    assert sum(out)==sum(v)
    assert len({(r+out[r])%d for r in range(d)})==d
    assert max(map(abs,out))<=V
    return out,by_numeric


def core_infinite(v,q,lo,hi):
    d=len(v);inverse={((r+v[r])%d):-v[r] for r in range(d)}
    positions={a:a+inverse[a%d] for a in range(lo,hi)}
    return sum(positions[a]<positions[b] and
               (positions[a]-positions[b])%q==0
               for a in range(lo,hi) for b in range(lo,a))


def main():
    rng=random.Random(34820261014)
    stats=dict(elementaryUpsetChecks=0,literalWeightedSwapChecks=0,
               periodicHistories=0,actualPasses=0,coreKeyCheckpoints=0,
               protectedPairChecks=0,prefixJointBudgets=0,periodicUpperChecks=0,
               finiteSupportSharpFamilies=0,totalLiteralMoves=0)
    # Exhaust real elementary inverted swaps and every extreme-key core.
    for n in range(2,7):
        for tup in permutations(range(n)):
            a=list(tup)
            for i in range(n):
                for j in range(i+1,n):
                    if a[i]<a[j]:continue
                    b=a[:];b[i],b[j]=b[j],b[i]
                    for lo in range(n+1):
                        for hi in range(lo,n+1):
                            weight=int(a[j]<lo or a[i]>=hi)
                            assert reserve(a,lo,hi)-reserve(b,lo,hi)>=weight
                            stats['elementaryUpsetChecks']+=1
    for d in [1,2,3,4,5,7,8,12]:
        for trial in range(12):
            pi=list(range(d));rng.shuffle(pi)
            v=[pi[r]-r+d*rng.randrange(-2,3) for r in range(d)]
            V=max(map(abs,v))
            # Includes empty core and overlapping initial boundary strips.
            n=[max(1,V),2*V+1,4*V+2*d+3][trial%3]
            initial=[i+v[i%d] for i in range(n)]
            finite=initial[:];lo=V;hi=n-V
            R0=reserve(initial,lo,hi)
            if V:assert R0<=2*(min(n,2*V)*(min(n,2*V)-1)//2)
            else:assert R0==0
            gaps=[rng.randrange(1,n+5) for _ in range(8)]
            # Includes unordered/repeated/inert gaps and noncompleting prefixes.
            word=gaps+[1,3,1,1]
            moves=protected=boundary=comp=scans=0
            label_fees=[0]*d
            m=[sum(a%d==r for a in range(lo,hi)) for r in range(d)]
            M=max(n-2*V,0)
            for q in word:
                fc,fe=chain_pairs(finite,q,lo,hi)
                ic=core_infinite(v,q,lo,hi)
                assert fc==ic
                stats['protectedPairChecks']+=1
                oldR=reserve(finite,lo,hi)
                finite,w,c,e=literal(finite,q,lo,hi,stats)
                assert (w,e)==(fc+fe,fe)
                assert e+reserve(finite,lo,hi)<=oldR
                v,fees=infinite_pairs(v,q)
                label_fees=[a+b for a,b in zip(label_fees,fees)]
                assert max(map(abs,v))<=V
                positions={a:i for i,a in enumerate(finite)}
                inverse={((r+v[r])%d):-v[r] for r in range(d)}
                for a in range(lo,hi):
                    assert positions[a]==a+inverse[a%d]
                    stats['coreKeyCheckpoints']+=1
                moves+=w;protected+=fc;boundary+=e;comp+=c
                scans+=max(n-q,0)
                assert boundary+reserve(finite,lo,hi)<=R0
                assert protected<=moves<=protected+R0-reserve(finite,lo,hi)
                stats['prefixJointBudgets']+=1
                weighted=sum(a*b for a,b in zip(m,label_fees))
                rounded=((M+d-1)//d)*sum(label_fees)
                assert protected<=weighted<=rounded
                assert moves<=weighted+R0<=rounded+4*V*V
                assert comp<=weighted+R0+scans
                stats['periodicUpperChecks']+=1
                stats['actualPasses']+=1
                stats['totalLiteralMoves']+=w
            stats['periodicHistories']+=1
    # Analytic sharp family implementation, no infinite periodic machinery.
    for V in range(1,41):
        n=4*V+3;a=list(range(n));a[:V+1]=reversed(a[:V+1])
        lo=V;hi=n-V;R0=reserve(a,lo,hi)
        core,boundary=chain_pairs(a,1,lo,hi)
        b,w,c,e=literal(a,1,lo,hi,stats)
        assert core==0 and boundary==w==e==R0==V*(V+1)//2
        assert reserve(b,lo,hi)==0 and b==list(range(n))
        stats['finiteSupportSharpFamilies']+=1
    audit=dict(scope='Analytic all-word finite boundary reserve and bounded-periodic source upper; no all-input candidate bound.',
               **stats,proof='Original extreme numerical intervals form an upset; all boundary fees plus remaining reserve telescope. Central pair fees use all-time core transfer.')
    path=Path(__file__).resolve().parent/'scratch-root-boundary-upset-paid-reserve-audit.json'
    path.write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit),flush=True)


if __name__=='__main__':main()
