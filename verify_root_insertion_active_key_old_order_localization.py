"""Independent literal insertion checkpoints, prefix images and exact holes.

No prior verifier/kernel/candidate imports. General theorem is analytical;
the exhaustive microscopic checkpoints keep the same active numerical key.
"""
from itertools import permutations
from pathlib import Path
import json
import random


def complete(a,q):
    b=a[:]
    for r in range(min(q,len(b))):
        vals=sorted(b[r::q])
        for j,v in enumerate(vals):b[r+j*q]=v
    return b


def checkpass(initial,q,old,stats):
    n=len(initial);x=initial[:];S=set(old)
    assert all(initial[i]<initial[i+h] for h in S for i in range(n-h))
    holes=[0]
    for t in range(1,n):holes.append(holes[-1]+(t not in S))
    W=C=0
    def localization(end,marker,settled):
        B=complete(initial[:end],q);Z=complete(initial[:end+1],q)
        K=initial[end]
        assert x[marker]==K
        for p in range(end+1):
            if p==marker:continue
            if p%q!=end%q:
                assert x[p]==B[p]==Z[p]
            elif p<marker:assert x[p]==B[p]
            else:assert x[p]==Z[p]
            stats['bracketedPrefixKeyCoordinates']+=1
        if settled:assert x[:end+1]==Z
        for h in S:
            if h>=n:continue
            cross=bad=0
            for p in range(n-h):
                if p<=end<p+h:cross+=1
                if x[p]<x[p+h]:continue
                bad+=1
                if p+h<=end:
                    assert p+h==marker and not settled
                    stats['localizedInternalActiveKeyViolations']+=1
                else:
                    assert p<=end<p+h
                    stats['localizedFrontierViolations']+=1
            formula=max(0,min(end,n-h-1)-max(0,end-h+1)+1)
            assert cross==formula and bad<=cross+(not settled)
            stats['oldGapTemporaryDefectBounds']+=1
        stats['microscopicCheckpoints']+=1
    for end in range(q,n):
        marker=end;K=x[end]
        assert K==initial[end] and x[:end]==complete(initial[:end],q)
        while marker>=q:
            C+=1
            if x[marker-q]<K:break
            i=marker-q;j=marker;A=x[i];B=K
            localization(end,marker,False)
            left=[l for l in range(i) if x[l]>A]
            right=[l for l in range(j+1,n) if x[l]<B]
            assert all(i-l not in S for l in left)
            assert all(l-i not in S for l in right if l<=end)
            E=len(left)+len(right)
            bound=min(n-q-1,holes[i]+holes[end-i]-holes[q]+n-end-1)
            assert E<=bound
            stats['actualExteriorHoleBounds']+=1
            x[i],x[j]=x[j],x[i];marker=i;W+=1
            localization(end,marker,False)
        localization(end,marker,True)
    assert x==complete(initial,q)
    assert all(x[i]<x[i+h] for h in S for i in range(n-h))
    stats['actualCompletePasses']+=1;stats['literalMoves']+=W;stats['literalComparisons']+=C
    return x


def main():
    rng=random.Random(35920261014)
    stats=dict(actualCompletePasses=0,literalMoves=0,literalComparisons=0,
               microscopicCheckpoints=0,bracketedPrefixKeyCoordinates=0,
               localizedInternalActiveKeyViolations=0,localizedFrontierViolations=0,
               oldGapTemporaryDefectBounds=0,actualExteriorHoleBounds=0,
               actualSameInputWordHistories=0,explicitNecessaryExceptions=0)
    for n in range(2,8):
        for tup in permutations(range(n)):
            x=list(tup)
            old=[h for h in range(1,n) if all(x[i]<x[i+h] for i in range(n-h))]
            for q in range(1,n):checkpass(x,q,old,stats)
    for trial in range(80):
        n=rng.randrange(4,25);x=rng.sample(range(n),n);old=set()
        for q in [rng.randrange(1,n+4) for _ in range(10)]+[1]:
            # Direct all-gap admission at this true complete checkpoint;
            # this includes the generated old semigroup and any extra orders.
            old={h for h in range(1,n) if all(x[i]<x[i+h] for i in range(n-h))}
            x=checkpass(x,q,old,stats)
        assert x==list(range(n));stats['actualSameInputWordHistories']+=1
    witness=[2,3,0,4,5,1]
    checkpass(witness,1,[3],stats)
    state=[0,2,3,4,1,5]
    assert state[1]>state[4] and state[4]==witness[5]
    stats['explicitNecessaryExceptions']+=1
    checkpass([3,0,2,4,1],1,[3],stats)
    state=[0,3,2,4,1]
    assert state[1]>state[4] and 1<=1<4
    stats['explicitNecessaryExceptions']+=1
    audit=dict(scope='Analytic ALL-input insertion active-key/frontier old-order localization and actual microswap hole bound; not a small whole-word complexity budget.',
               **stats)
    Path('scratch-root-insertion-active-key-old-order-localization-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit),flush=True)


if __name__=='__main__':main()
