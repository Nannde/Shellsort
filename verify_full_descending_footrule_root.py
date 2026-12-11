"""Independent audit via chain images and pre-pass inversion matchings."""
from itertools import permutations
from pathlib import Path
import hashlib, json


def inv(x):
    return sum(a>b for i,a in enumerate(x) for b in x[i+1:])


def F(x):
    return sum(abs(a-i) for i,a in enumerate(x))


def audit(x):
    n=len(x); start=F(x); total=weighted=0; stages=0
    for h in range(n-1,0,-1):
        assert all(x[i]<x[j] for i in range(n) for j in range(i+h+1,n))
        edges=[(i,i+h) for i in range(n-h) if x[i]>x[i+h]]
        assert len({i for e in edges for i in e})==2*len(edges)
        cost=sum(inv(x[r::h]) for r in range(h))
        assert cost==len(edges)
        y=list(x)
        for r in range(h):
            y[r::h]=sorted(x[r::h])
        z=list(x)
        w=0
        for i,j in edges:
            a,b=z[i],z[j]
            assert i<=b<a<=j
            w+=a-b
            z[i],z[j]=b,a
            assert all(z[u]<z[v] for u in range(n) for v in range(u+h+1,n))
        assert z==y
        assert F(x)-F(y)==2*w
        assert all(y[i]<y[j] for i in range(n) for j in range(i+h,n))
        total+=cost; weighted+=w; stages+=1; x=tuple(y)
    assert x==tuple(range(n))
    assert 2*weighted==start
    assert total<=start//2<=n*n//4
    return total, stages


def main():
    inputs=stages=0; maxima=[]
    for n in range(1,8):
        best=0
        for x in permutations(range(n)):
            w,s=audit(x); best=max(best,w); inputs+=1; stages+=s
        assert best==n*n//4
        maxima.append([n,best])
    result=dict(inputs=inputs,stages=stages,maxima=maxima,passed=True,
                method='sorted chain images, inversion counts, elementary span audits')
    Path('scratch-full-descending-footrule-root-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__': main()
