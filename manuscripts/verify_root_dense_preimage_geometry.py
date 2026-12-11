"""Exact fiber constraints, dense finite histories, and nonidentity outputs."""
from pathlib import Path
from itertools import product
from math import gcd
import hashlib,json


def val(r,a,i):return i+a*(r-1-2*(i%r))//2


def insert(x,q):
    y=list(x);w=0
    for i in range(q,len(y)):
        v=y[i];j=i
        while j>=q and y[j-q]>v:y[j]=y[j-q];j-=q;w+=1
        y[j]=v
    return y,w


def sorted_at(x,h):return all(x[i]<x[i+h] for i in range(len(x)-h))


def main():
    checks=dict(fiber_tuples=0,rigid_fibers=0,opposite_sources=0,
                dense_histories=0,dense_passes=0,core_equalities=0,
                actual_moves=0,identity_rigidity_counterexample=0)
    for r in range(2,7):
        found=[]
        for first in product(range(1-r,r),repeat=r-1):
            last=-sum(first)
            if not 1-r<=last<r:continue
            u=first+(last,)
            checks['fiber_tuples']+=1
            if len({(s+u[s])%r for s in range(r)})<r:continue
            if all(u[(s+1)%r]-u[s]>=-1 for s in range(r)):found.append(u)
        assert found==[(0,)*r]
        checks['rigid_fibers']+=1
    for r in (3,5,7,9,11):
        m=(r-1)//2
        for k in (1,2,5,11):
            q=k*r+1;p=q+r-2;M=4*m*k+10;n=r*M
            u=[s-m for s in range(r)]
            x=[i+q*u[(pow(q,-1,r)*i)%r] for i in range(n)]
            assert len(set(x))==n and sorted_at(x,r) and sorted_at(x,p)
            y,w=insert(x,q)
            exact=M*m*(m+1)//2-k*m*(m+1)*(2*m+1)//6-m*(m+1)//2
            assert w==exact
            checks['opposite_sources']+=1
    rows=[]
    for r in range(2,9):
        for L in (2,4,7):
            for kind in ('arithmetic','convex'):
                qs=[1]
                for j in range(L):qs.append(qs[-1]+r*(1 if kind=='arithmetic' else j+1))
                amps=[0]
                for q in qs[:-1]:amps.append(2*q-amps[-1])
                assert all(0<=a<q for a,q in zip(amps,qs))
                assert amps==sorted(amps)
                if kind=='arithmetic':
                    assert all(a==(j*r if j%2==0 else (j-1)*r+2) for j,a in enumerate(amps))
                D=amps[-1]*(r-1)//2;n=21*L*D+3
                x=[val(r,amps[-1],i) for i in range(n)]
                assert sorted_at(x,r) and sorted_at(x,qs[-1])
                B=0;W=pre=0
                for j in reversed(range(L)):
                    q=qs[j]
                    y,w=insert(x,q)
                    assert 2*w>=(r-1)*(n-2*B-2*(r-1)*q)
                    assert 4*w>=n*(r-1)
                    assert all(abs(v-i)<=D for i,v in enumerate(y))
                    B+=4*D
                    for i in range(B,n-B):
                        assert y[i]==val(r,amps[j],i)
                        checks['core_equalities']+=1
                    x=y;W+=w
                    if j:pre+=w
                    checks['dense_passes']+=1
                assert x==sorted(x) and 4*pre>=(L-1)*n*(r-1)
                checks['dense_histories']+=1;checks['actual_moves']+=W
                rows.append(dict(r=r,L=L,kind=kind,n=n,moves=W,prefix=pre))
    r,q,p=5,6,11;v=[5,-5,0,0,0];n=500
    x=[i+v[i%r] for i in range(n)]
    assert sorted_at(x,r) and sorted_at(x,p)
    y,w=insert(x,q)
    assert w>0
    assert all(y[i]==i+[1,-1,0,0,0][i%r] for i in range(20,n-20))
    checks['identity_rigidity_counterexample']+=1
    root=Path(__file__).resolve().parent
    names=['scratch-root-dense-preimage-geometry.md','verify_root_dense_preimage_geometry.py']
    result=dict(all_checks_passed=True,checks=checks,finite_rows=rows,
                identity_fiber_not_all_outputs=True,arbitrary_dense_word_bound_claimed=False,
                unrestricted_optimality_claimed=False,lean_verified=False,
                hashes={n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in names})
    (root/'scratch-root-dense-preimage-geometry-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='finite_rows'}))


if __name__=='__main__':main()
