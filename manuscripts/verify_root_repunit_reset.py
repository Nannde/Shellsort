"""Exact reset, finite end effects, and the surviving neighboring source."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import hashlib,json,random


def invsort(a):
    if len(a)<2:return list(a),0
    mid=len(a)//2;l,c=invsort(a[:mid]);r,d=invsort(a[mid:])
    out=[];i=j=0;c+=d
    while i<len(l) and j<len(r):
        if l[i]<r[j]:out.append(l[i]);i+=1
        else:out.append(r[j]);j+=1;c+=len(l)-i
    return out+l[i:]+r[j:],c


def qsort(x,q):
    y=list(x);w=0
    for a in range(min(q,len(y))):
        part,c=invsort(y[a::q]);y[a::q]=part;w+=c
    return y,w


def literal(x,q):
    y=list(x);w=0
    for i in range(q,len(y)):
        v=y[i];j=i
        while j>=q and y[j-q]>v:y[j]=y[j-q];j-=q;w+=1
        y[j]=v
    return y,w


def source(r,A,n):return [i+A*((r-1)//2-i%r) for i in range(n)]


def poset_entry(n,gaps,rng):
    todo=set(range(n));done=set();x=[None]*n
    for rank in range(n):
        avail=[i for i in todo if all(i<h or i-h in done for h in gaps)]
        i=rng.choice(avail);x[i]=rank;todo.remove(i);done.add(i)
    return x


def main():
    checks=dict(exact_phase_counts=0,finite_resets=0,core_equalities=0,
                literal_crosschecks=0,neighbor_sources=0,uniform_entry_cases=0,
                quotient_hole_cases=0)
    rows=[]
    for r in (3,5,7,9):
        for R in (2,3,4):
            if gcd(R,r)!=1:continue
            b=r+1;P=b**R;q=(P-1)//r;A=P-1;c=(r-1)//2
            assert q%r==R%r and gcd(q,r)==1
            D=A*c;lam=F(r*r-1,6)
            for s in range(r):
                def v(i):return i+A*(c-i%r)
                L=sum(v(s+q*ell)<v(s) for ell in range(1,r*(r-1)))
                E=sum(v(s-q*ell)>v(s) for ell in range(1,r*(r-1)))
                assert L==(r-1-s)*(r-s)//2 and E==s*(s+1)//2
                assert q*(L-E)==A*(c-s)
                checks['exact_phase_counts']+=1
            # Keep full large examples bounded; phase algebra covers every case.
            if P>1500:continue
            for n in (r*((2*D)//r+3),r*((12*D)//r+3)):
                x=source(r,A,n);y,w=qsort(x,q);_,residual=invsort(y)
                assert w<=n*lam and residual<=50*D*D
                assert all(y[i]==i for i in range(3*D,n-3*D))
                checks['core_equalities']+=max(0,n-6*D)
                positions={value:i for i,value in enumerate(x)}
                assert all(abs(i-positions[value])<=D for i,value in enumerate(y))
                assert all(abs(value-i)<=2*D for i,value in enumerate(y))
                if n>=10*D:assert residual<=25*D*D
                if n<5000:
                    z,wl=literal(x,q);assert z==y and wl==w
                    z,w1=literal(y,1);assert z==sorted(x) and w1==residual
                    checks['literal_crosschecks']+=1
                checks['finite_resets']+=1
                rows.append(dict(r=r,R=R,n=n,q=q,moves=w,residual=residual))
    rng=random.Random(20261011299)
    for r in range(2,10):
        for q in range(r,3*r+1):
            if gcd(q,r)!=1:continue
            P=r*q+1
            # Explicit DP for <r,P>, independent of the closed hole test.
            limit=q*r*r+1;reach=[False]*(limit+1);reach[0]=True
            for n in range(1,limit+1):
                reach[n]=(n>=r and reach[n-r]) or (n>=P and reach[n-P])
            holes=[ell for ell in range(1,r*r+1) if not reach[ell*q]]
            assert len(holes)==r*(r-1)//2
            checks['quotient_hole_cases']+=1
            n=3*P+7;x=poset_entry(n,[r,P],rng);y,w=qsort(x,q)
            assert 2*w<=n*r*(r-1)
            if q%r==1:assert 6*w<=n*(r*r-1)
            checks['uniform_entry_cases']+=1
    for r in (3,5,7,9):
        for t in (1,2,5):
            q=t*r+1;P=r*q+1;M=t*(r-1)+3;n=r*M
            x=source(r,q-1,n)
            assert all(x[i]<x[i+h] for h in (r,q,P) for i in range(n-h))
            y,w=qsort(x,q);assert y==x and w==0
            _,residual=invsort(x)
            exact=F(n*t*(r*r-1),6)-F(r*t*(r*r-1)*(t*r-2),24)
            assert residual==exact
            checks['neighbor_sources']+=1
    root=Path(__file__).resolve().parent
    names=['scratch-root-repunit-reset.md','verify_root_repunit_reset.py']
    result=dict(all_checks_passed=True,checks=checks,actual_rows=rows,
                uniform_two_pass_bound_claimed=False,unrestricted_optimality_claimed=False,
                lean_verified=False,hashes={n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in names})
    (root/'scratch-root-repunit-reset-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='actual_rows'}))


if __name__=='__main__':main()
