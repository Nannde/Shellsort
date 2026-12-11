"""Independent finite whole-word audit: chain inversions plus record costs.

No constructor, discovery insertion, or earlier verifier imports.
This mutable finite audit does not establish an asymptotic upper/lower.
"""
from pathlib import Path
import hashlib
import json
import random


def word(n):
    H=(n-1).bit_length();K=1
    while (K+1)*2**(K+1)<=H:K+=1
    R=(H+K-1)//K;rng=random.Random(345061+n*1000003);s={1}
    for j in range(H):
        m=2**(H-j)
        s.update(g for g in [m,m-1] if 0<g<n)
        if j%K==0:
            width=m//2;count=min(R,width)
            for a in range(count):
                lo=width+(a*width)//count
                hi=width+((a+1)*width)//count
                g=rng.randrange(lo,hi)
                if 0<g<n:s.add(g)
    return sorted(s,reverse=True),K,R


def inv(x):
    if len(x)<2:return 0
    if len(x)==2:return int(x[0]>x[1])
    rank={v:i+1 for i,v in enumerate(sorted(x))};bit=[0]*(len(x)+1);answer=seen=0
    for v in x:
        r=rank[v];at=r;less=0
        while at:
            less+=bit[at];at-=at&-at
        answer+=seen-less;at=r
        while at<len(bit):bit[at]+=1;at+=at&-at
        seen+=1
    return answer


def sorted_pass(x,g):
    y=list(x);W=C=0
    for r in range(min(g,len(x))):
        chain=x[r::g]
        w=inv(chain);records=0
        if chain:
            low=chain[0]
            for key in chain[1:]:
                if key<low:records+=1;low=key
        W+=w;C+=w+max(len(chain)-1,0)-records
        y[r::g]=sorted(chain)
    return y,W,C


def tail(x):
    a=sorted(x[::2]);b=sorted(x[1::2]);y=[v for pair in zip(a,b) for v in pair]
    return inv(x[::2])+inv(x[1::2])+inv(y)


def main():
    source=Path('scratch-root-balanced-macro-drift-probe.json');results=[];passes=coords=Wtotal=Ctotal=0
    for row in json.loads(source.read_text()):
        n=row['n'];t=row['t'];q=n//2-1
        # Construct from explicit named first/second groups, not discovery code.
        f=[2,0,8,1,12,4,3,6];h=[7,11,9,10,13,14,5,15]
        x=[g*t+a for groups in [f,h] for a in range(t) for g in groups]
        assert sorted(x)==list(range(n))
        assert all(x[i]<x[i+g] for g in [n//2,n//2+1] for i in range(n-g))
        y,w,c=sorted_pass(x,q)
        assert tail(y)-tail(x)==row['isolatedDrift']==3*t*t-t
        assert w==row['isolatedPassMoves'] and c==row['isolatedPassComparisons']
        gaps,K,R=word(n)
        assert K==row['K'] and R==row['R'] and gaps==[r['gap'] for r in row['stages']]
        cur=x;W=C=B=0;found=None
        for g,stage in zip(gaps,row['stages']):
            before=tail(cur) if g==q else None
            cur,ww,cc=sorted_pass(cur,g)
            assert (ww,cc)==(stage['moves'],stage['comparisons'])
            if g==q:
                found=dict(q=q,prefixMoves=W,prefixComparisons=C,prefixScans=B,
                           actualTailBefore=before,actualTailAfter=tail(cur),
                           actualDrift=tail(cur)-before,actualPassMoves=ww,actualPassComparisons=cc)
                assert found==row['target']
            W+=ww;C+=cc;B+=n-g;passes+=1;coords+=n
        assert cur==list(range(n)) and (W,C,B)==(row['wholeMoves'],row['wholeComparisons'],row['scans'])
        Wtotal+=W;Ctotal+=C
        results.append(dict(H=row['H'],n=n,passes=len(gaps),moves=W,comparisons=C,scans=B,
                            target=found))
    audit=dict(scope='All 11 finite actual balanced words fully audited, including every prefix/sample/connector. No asymptotic upper or rejection.',
               sourceSHA256=hashlib.sha256(source.read_bytes()).hexdigest(),cases=len(results),
               completePasses=passes,actualCheckpointCoordinates=coords,
               actualWholeMoves=Wtotal,actualWholeComparisons=Ctotal,rows=results)
    Path('scratch-root-balanced-macro-drift-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({key:audit[key] for key in audit if key!='rows'}))


if __name__=='__main__':main()
