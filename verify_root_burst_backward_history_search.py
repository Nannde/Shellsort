"""Independent literal execution of backward-compatible source witnesses.

All finite intermediate old-order constraints and original gap fees are
checked forward; this does not certify optimality of the backward search.
"""
from pathlib import Path
import hashlib
import json
import sys


def main():
    root=Path(__file__).resolve().parent
    basename='scratch-root-burst-backward-history-beam' if '--beam' in sys.argv else 'scratch-root-burst-backward-history-search'
    path=root/(basename+'.json')
    data=json.loads(path.read_text())
    passes=coordinates=moves=comparisons=0;rows=[]
    for c in data:
        n=c['n'];a=c['input'][:];word=c['word'];old=[];W=C=0
        assert sorted(a)==list(range(n))
        assert word==sorted(set(word),reverse=True) and word[-1]==1
        for k,q in enumerate(word):
            for h in old:
                assert all(a[i]<a[i+h] for i in range(n-h))
                coordinates+=n-h
            w=comp=0
            for i in range(q,n):
                v=a[i];j=i
                while j>=q:
                    comp+=1
                    if a[j-q]<v:break
                    a[j]=a[j-q];j-=q;w+=1
                a[j]=v
            assert w==c['passMoves'][k]
            old.append(q);W+=w;C+=comp;passes+=1
        assert a==list(range(n)) and W==c['moves']
        assert c['scans']==sum(n-q for q in word)
        moves+=W;comparisons+=C
        row=dict(n=n,moves=W,actualComparisons=C,scans=c['scans'],moveScanRatio=c['moveScanRatio'])
        rows.append(row);print(json.dumps(row),flush=True)
    audit=dict(scope='Five verified finite inverse-history sources; no exhaustive worst cost or uniform complexity claim.',
               completeLiteralHistories=len(rows),literalPasses=passes,
               actualMoves=moves,actualComparisons=comparisons,
               intermediateOldOrderCoordinates=coordinates,rows=rows,
               dataSHA256=hashlib.sha256(path.read_bytes()).hexdigest())
    (root/(basename+'-audit.json')).write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
