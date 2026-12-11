"""Independent closed-source diagnostic: rank distance can overprice drift.

Unregistered. No final-complexity theorem is asserted.
"""
from pathlib import Path
import json


def run(x,q):
    y=list(x);w=c=0
    for i in range(q,len(y)):
        key=y[i];j=i
        while j>=q:
            c+=1
            if y[j-q]<key:break
            y[j]=y[j-q];j-=q;w+=1
        y[j]=key
    return y,w,c


def inv(x):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))


def tail(x):
    y,r,_=run(x,2);_,s,_=run(y,1)
    assert s==inv(y)
    return r,s


def family(t):
    first=[];second=[]
    for a in range(t):
        first.extend([a,t+a,5*t+a,3*t+a])
        second.extend([4*t+a,2*t+a,6*t+a,7*t+a])
    return first+second


def main():
    rows=[]
    for t in range(1,65):
        x=family(t);n=8*t;m=4*t;q=m-1
        assert sorted(x)==list(range(n))
        assert all(x[i]<x[i+g] for g in [m,m+1] for i in range(n-g))
        y,w,c=run(x,q)
        assert w==t and c==4*t+1
        expected=list(x)
        for a in range(t):
            i=4*a+2;j=i+q;expected[i],expected[j]=expected[j],expected[i]
        assert y==expected
        assert all(y[i]<y[i+g] for g in [m,m+1] for i in range(n-g))
        pos=[None]*n
        for i,r in enumerate(x):pos[r]=i
        numerical_map=[y[pos[r]] for r in range(n)]
        dist=inv(numerical_map)
        rx,sx=tail(x);ry,sy=tail(y)
        assert dist==5*t*t
        assert (rx,sx)==(4*t*t-2*t,3*t*t)
        assert (ry,sy)==(2*t*t-2*t,2*t*t-2*t)
        assert (ry+sy)-(rx+sx)==-3*t*t-2*t
        rows.append(dict(t=t,n=n,q=q,moves=w,comparisons=c,numericalRankDistance=dist,
                         tailBefore=rx+sx,tailAfter=ry+sy,gain=-3*t*t-2*t))
    audit=dict(scope='Closed family overprices actual tail drift via unsigned rank distance; no exclusion of scan-paid drift.',
               cases=len(rows),rows=rows)
    Path('scratch-root-tail-rank-distance-gate-lab.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(dict(cases=len(rows),first=rows[0],last=rows[-1])))


if __name__=='__main__':main()
