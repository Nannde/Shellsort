"""Exact affine lifts, actual histories, arbitrary inert insertions and thinning costs."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import hashlib,json


def value(x,i):
    r=len(x)
    return x[i%r]+r*(i//r)


def lift(r,q,B,i):
    s=pow(q,-1,r)*i%r
    return i+q*((B-1)*(r-1)//2-(B-1)*s)


def build(r,qs):
    x=tuple(range(r));hist=[]
    for q,Q in zip(qs,qs[1:]):
        assert Q%q==0
        B=Q//q
        assert B>1 and (B-1)%r==0 and gcd(q,r)==1
        y=tuple(value(x,lift(r,q,B,i)) for i in range(r))
        assert len({z%r for z in y})==r and sum(y)==r*(r-1)//2
        assert all(value(y,i+Q)>y[i] for i in range(r))
        hist.append((q,B,x,y));x=y
    return x,hist


def insert(x,q):
    y=list(x);w=c=0
    for i in range(q,len(y)):
        v=y[i];j=i
        while j>=q:
            c+=1
            if y[j-q]<v:break
            y[j]=y[j-q];j-=q;w+=1
        y[j]=v
    return y,w,c


def compositions(n):
    if n==0:
        yield ()
    else:
        for d in range(1,n+1):
            for tail in compositions(n-d):yield (d,)+tail


def main():
    checks=dict(exact_phase_counts=0,large_affine_levels=0,actual_histories=0,
                active_passes=0,inert_insertions=0,core_equalities=0,
                actual_moves=0,thinning_comparisons=0)
    for r in range(2,17):
        for t in range(1,9):
            B=1+t*r;span=(r-1)*(B-1)
            C=(B-1)*(r-1)//2
            def H(z):return z+C-(B-1)*(z%r)
            for s in range(r):
                later=sum(H(s+d)<H(s) for d in range(1,span+1))
                earlier=sum(H(s-d)>H(s) for d in range(1,span+1))
                assert later==t*(r-1-s)*(r-s)//2
                assert earlier==t*s*(s+1)//2
                assert s+later-earlier==H(s)
                assert H(s+B)>H(s)
                checks['exact_phase_counts']+=1
    for r in range(2,21):
        qs=[1]
        for j in range(20):qs.append(qs[-1]*(1+r*(j%5+1)))
        build(r,qs);checks['large_affine_levels']+=20
    rows=[]
    for r in range(2,8):
        b=r+1
        for exps in ([0,1,2],[0,2,3],[0,1,3],[1,2,3]):
            qs=[b**e for e in exps];P=qs[-1]
            window,hist=build(r,qs)
            if r%2 and qs[0]==1:
                assert window==tuple(i+(P-1)*((r-1)//2-i) for i in range(r))
            n=12*r*P+5
            x=[value(window,i) for i in range(n)]
            assert all(x[i]<x[i+r] for i in range(n-r))
            # Powers above entry, and arbitrary r multiples, are actually inert.
            for h in (P*b,2*r,P):
                y,w,c=insert(x,h);assert y==x and w==0
                checks['inert_insertions']+=1
            D=0;W=0;total=F(0)
            for q,B,post,pre in reversed(hist):
                assert all(x[i]==value(pre,i) for i in range(D,n-D))
                y,w,c=insert(x,q)
                lam=F((B-1)*(r*r-1),6*r)
                assert w>=lam*(n-5*r*P)
                assert w<=lam*n
                assert w+n-r*q<=c<=w+n-q
                D+=2*((r-1)*(B-1)-1)*q
                for i in range(D,n-D):
                    assert y[i]==value(post,i)
                    checks['core_equalities']+=1
                x=y;W+=w;total+=lam
                for h in (r,q*b,q,r*(b+1)):
                    z,u,v=insert(x,h);assert z==x and u==0
                    checks['inert_insertions']+=1
                checks['active_passes']+=1
            assert W>=(n-5*r*P)*total
            assert all(x[i]<x[i+qs[0]] for i in range(n-qs[0]))
            if qs[0]==1:assert x==sorted(x)
            checks['actual_histories']+=1;checks['actual_moves']+=W
            rows.append(dict(r=r,exponents=exps,n=n,moves=W,density=str(total),lower=str((n-5*r*P)*total)))
    for r in range(2,12):
        b=r+1;factor=F(r*r-1,6*r)
        for M in range(1,9):
            dense=M*(factor*r+1)
            for ds in compositions(M):
                actual=sum(factor*(b**d-1)+1 for d in ds)
                assert actual>=dense
                assert (actual==dense)==(all(d<=2 for d in ds) if r==2 else all(d==1 for d in ds))
                checks['thinning_comparisons']+=1
    root=Path(__file__).resolve().parent
    names=['scratch-root-thinning-column-obstruction.md','verify_root_thinning_column_obstruction.py']
    result=dict(all_checks_passed=True,checks=checks,actual_rows=rows,
                proof_scope='exact nested ratio chain; arbitrary-order divisor-plus-power alphabet',
                unrestricted_optimality_claimed=False,lean_verified=False,
                hashes={n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in names})
    (root/'scratch-root-thinning-column-obstruction-audit.json').write_text(
        json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='actual_rows'}))


if __name__=='__main__':main()
