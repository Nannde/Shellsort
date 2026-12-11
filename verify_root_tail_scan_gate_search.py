"""Independent finite witness audit; no uniform scan gate is claimed."""
from pathlib import Path
import hashlib
import json


def run(x,q):
    a=list(x);w=c=0
    for r in range(q):
        for i in range(r+q,len(a),q):
            key=a[i];j=i
            while j>=q:
                c+=1
                if a[j-q]<key:break
                a[j]=a[j-q];j-=q;w+=1
            a[j]=key
    return a,w,c


def tail(x):
    a,w,_=run(x,2);_,u,_=run(a,1)
    return w+u


def main():
    source=Path('scratch-root-tail-scan-gate-search.json');rows=[]
    for row in json.loads(source.read_text()):
        k=row['k'];x=row['original'];q=row['q'];n=len(x)
        assert sorted(x)==list(range(n)) and n==4*k
        assert all(x[i]<x[i+g] for g in [2*k,2*k+1] for i in range(n-g))
        y,w,c=run(x,q)
        assert y==row['output'] and w==row['moves']
        assert all(y[i]<y[i+g] for g in [2*k,2*k+1] for i in range(n-g))
        gain=tail(y)-tail(x);assert gain==row['gain']
        rows.append(dict(k=k,gain=gain,scans=n-q,moves=w,comparisons=c,
                         unitScanAllowanceFails=gain>n-q,
                         unitComparisonAllowanceFails=gain>c))
    audit=dict(scope='Four finite exact witness checks only; no growing counterfamily or constant scan upper.',
               sourceSHA256=hashlib.sha256(source.read_bytes()).hexdigest(),rows=rows)
    Path('scratch-root-tail-scan-gate-search-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit))


if __name__=='__main__':main()
