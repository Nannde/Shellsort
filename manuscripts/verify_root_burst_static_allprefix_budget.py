"""Independent byte-DP retained semigroups and finite half-hole budgets.

No candidate or bitset probe import. Every finite table is an upper only.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import random
import sys


def construct(n,balanced=False):
    H=(n-1).bit_length();K=1
    while (1<<K)<H+2:K+=1
    seed=332061
    if balanced:
        K=1
        while (K+1)*(1<<(K+1))<=H:K+=1
        seed=345061
    R=(H+K-1)//K;rng=random.Random(seed+n*1000003);gaps={1}
    for j in range(H):
        m=1<<(H-j)
        for q in [m,m-1]:
            if 0<q<n:gaps.add(q)
        if j%K:continue
        width=m//2;count=min(R,width)
        for t in range(count):
            q=rng.randrange(width+t*width//count,width+(t+1)*width//count)
            if q<n:gaps.add(q)
    return sorted(gaps,reverse=True)


def main():
    root=Path(__file__).resolve().parent
    balanced='--balanced' in sys.argv
    basename='scratch-root-balanced-burst-static-allprefix-budget' if balanced else 'scratch-root-burst-static-allprefix-budget'
    path=root/(basename+'-probe.json')
    data=json.loads(path.read_text())
    states=updates=budgets=0;results=[]
    for c in data:
        n=c['n'];word=construct(n,balanced)
        assert word==c['word']
        reach=bytearray(n);reach[0]=1;prefix=0;options=[]
        for row,q in zip(c['rows'],word):
            holes=n-reach.count(1)
            assert holes==row['oldFittingHoles']
            reserve=n*holes//2
            assert reserve==row['ordinaryReserve']
            options.append((prefix+reserve,row['index'],'ordinary-reserve',reserve))
            lengths=[len(range(r,n,q)) for r in range(q)]
            short=min(lengths);long=max(lengths)
            short_holes=sum(not reach[t*q] for t in range(1,short))
            long_holes=sum(not reach[t*q] for t in range(1,long))
            # When N is exactly divisible byq no long chain exists; the
            # driver's second field is then the same short-hole count.
            assert short_holes==row['shortQuotientHoles']
            assert long_holes==row['longQuotientHoles']
            cap=sum(L*sum(not reach[t*q] for t in range(1,L)) for L in lengths)//2
            intrinsic=sum(L*(L-1)//2 for L in lengths)
            assert (cap,intrinsic,min(cap,intrinsic))==(
                row['halfHoleUpper'],row['intrinsicUpper'],row['chosenUpper'])
            assert prefix==row['prefixUpperBefore']
            prefix+=min(cap,intrinsic);budgets+=1;states+=n
            for t in range(q,n):
                if reach[t-q]:reach[t]=1
                updates+=1
        assert reach.count(1)==n and prefix==c['allStageUpper']
        options.append((prefix,len(word),'all-stage',0))
        for b in range(1,c['H']):
            m=1<<b;cut=word.index(m-1)+1
            base={q for j in range(1,b) for q in [1<<j,(1<<j)-1]}
            upper=2*sum(n*((1<<j)-1)//2 for j in range(1,b))
            for q in word[cut:]:
                if q in base:continue
                s=1<<q.bit_length()
                upper+=n*(((s-1)*(s-2)-1)//q)//2
            options.append((sum(r['chosenUpper'] for r in c['rows'][:cut])+upper,cut,'dyadic-tail',upper))
        best=min(options)
        assert best==(c['bestHybridUpper'],c['bestCut'],c['bestTailType'],c['bestTailUpper'])
        scan=sum(n-q for q in word)
        assert scan==c['scans'] and F(prefix,scan)==F(c['allStageToScans'])
        result={k:c[k] for k in ['H','n','scans','allStageUpper','allStageToScans','bestHybridUpper']}
        results.append(result);print(json.dumps(result),flush=True)
    audit=dict(scope='Seven finite all-input upper tables; finite growth does not prove an asymptotic price lower.',
               independentSchedules=len(results),residuePrefixStateCoordinates=states,
               independentByteDPUpdates=updates,exactStageBudgets=budgets,rows=results,
               dataSHA256=hashlib.sha256(path.read_bytes()).hexdigest())
    (root/(basename+'-audit.json')).write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
