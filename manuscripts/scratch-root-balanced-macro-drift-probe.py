"""Actual whole-word test of the frozen balanced candidate on macro sources.

No prefix reset. Finite evidence only; not a candidate upper or rejection.
"""
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('balanced','scratch-root-balanced-burst-candidate.py')
balanced=importlib.util.module_from_spec(spec);spec.loader.exec_module(balanced)


def step(x,g):
    y=list(x);w=c=0
    for i in range(g,len(y)):
        key=y[i];j=i
        while j>=g:
            c+=1
            if y[j-g]<key:break
            y[j]=y[j-g];j-=g;w+=1
        y[j]=key
    return y,w,c


def tail(x):
    y,r,_=step(x,2);_,s,_=step(y,1)
    return r+s


def source(t):
    p=[2,0,8,1,12,4,3,6,7,11,9,10,13,14,5,15]
    return [p[j]*t+a for layer in [0,8] for a in range(t) for j in range(layer,layer+8)]


def main():
    rows=[]
    for H in range(4,15):
        n=1<<H;t=n//16;q=n//2-1;x=source(t)
        assert sorted(x)==list(range(n))
        isolated,wi,ci=step(x,q)
        drift=tail(isolated)-tail(x)
        assert drift==3*t*t-t
        word,meta=balanced.candidate(n);cur=x;W=C=scans=0;stages=[];target=None
        for g in word:
            before=tail(cur) if g==q else None
            after,w,c=step(cur,g)
            if g==q:
                assert before is not None
                target=dict(q=g,prefixMoves=W,prefixComparisons=C,prefixScans=scans,
                            actualTailBefore=before,actualTailAfter=tail(after),
                            actualDrift=tail(after)-before,actualPassMoves=w,actualPassComparisons=c)
            stages.append(dict(gap=g,moves=w,comparisons=c))
            cur=after;W+=w;C+=c;scans+=n-g
        assert cur==list(range(n)) and target is not None
        row=dict(H=H,n=n,t=t,passes=len(word),K=meta['K'],R=meta['R'],scans=scans,
                 wholeMoves=W,wholeComparisons=C,isolatedDrift=drift,
                 isolatedPassMoves=wi,isolatedPassComparisons=ci,target=target,stages=stages)
        rows.append(row)
        Path('scratch-root-balanced-macro-drift-probe.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
        print(json.dumps({key:row[key] for key in ['H','n','wholeMoves','wholeComparisons','scans','isolatedDrift','target']}),flush=True)


if __name__=='__main__':main()
