"""Literal complete standard-insertion replay of every saved finite witness.

No C++ runner, search or candidate module imported. Actual key comparison
counts and records are counted independently from genuine stage inputs.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json


def main():
    root=Path(__file__).resolve().parent
    path=root/'scratch-root-burst-unrestricted-source-search.json'
    data=json.loads(path.read_text())
    passes=moves=comparisons=retained_checks=0;summaries=[]
    for row in data:
        n=row['n'];a=row['input'][:];word=row['word']
        assert sorted(a)==list(range(n))
        assert word==sorted(set(word),reverse=True) and word[-1]==1
        assert all(0<q<n for q in word)
        assert row['scans']==sum(n-q for q in word)
        W=C=0;old=[]
        for k,q in enumerate(word):
            records=0
            for r in range(q):
                minimum=a[r]
                for i in range(r+q,n,q):
                    if a[i]<minimum:
                        minimum=a[i];records+=1
            w=c=0
            for i in range(q,n):
                value=a[i];j=i
                while j>=q:
                    c+=1
                    if a[j-q]<value:
                        break
                    a[j]=a[j-q];j-=q;w+=1
                a[j]=value
            assert (w,c,records)==(row['passMoves'][k],row['passComparisons'][k],row['passNonrootRecords'][k])
            assert c==w+n-q-records
            old.append(q)
            for h in old:
                assert all(a[i]<a[i+h] for i in range(n-h))
                retained_checks+=n-h
            W+=w;C+=c;passes+=1
        assert a==list(range(n)) and (W,C)==(row['moves'],row['comparisons'])
        assert F(W,row['scans'])==F(row['moveScanRatio'])
        moves+=W;comparisons+=C
        summary={k:row[k] for k in ['n','seed','iterations','moves','comparisons','scans','moveScanRatio']}
        summaries.append(summary)
        print(json.dumps(summary),flush=True)
    audit=dict(scope='Eight individually verified arbitrary finite source histories, no exhaustive or asymptotic worst-input claim.',
               literalCompleteHistories=len(data),literalCompletePasses=passes,
               actualInsertionMoves=moves,actualKeyComparisons=comparisons,
               retainedOrderCoordinates=retained_checks,rows=summaries,
               dataSHA256=hashlib.sha256(path.read_bytes()).hexdigest())
    (root/'scratch-root-burst-unrestricted-source-search-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
