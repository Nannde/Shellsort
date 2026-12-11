"""Exact actual-state checks of sparse routing and prefix cost barriers."""
from pathlib import Path
from itertools import combinations_with_replacement
from collections import Counter
from math import factorial,gcd
import hashlib,json,random


def insertion(x,q):
    a=list(x);w=c=0
    for i in range(q,len(a)):
        v=a[i];j=i
        while j>=q:
            c+=1
            if a[j-q]<v:break
            a[j]=a[j-q];j-=q;w+=1
        a[j]=v
    return a,w,c


def chain_inv(x,q):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+q,len(x),q))


def poset_input(n,gaps,rng):
    pending=set(range(n));assigned=set();out=[None]*n
    for value in range(n):
        allowed=[i for i in pending if all(i<q or i-q in assigned for q in gaps)]
        i=rng.choice(allowed);out[i]=value;pending.remove(i);assigned.add(i)
    return out


def divisors_count(n):
    p=2;out=1
    while p*p<=n:
        a=0
        while n%p==0:n//=p;a+=1
        out*=a+1;p+=1
    return out*(2 if n>1 else 1)


def main():
    rng=random.Random(20261011296)
    checks=dict(uniform_routes=0,sharp_sources=0,quadratic_anchor_inputs=0,
                finite_product_layers=0)
    for r in range(2,11):
        for d in (1,2,3):
            for n in (d*(r*r+3),d*(3*r*r+1),d*(5*r*r+7)):
                x=poset_input(n,[d*r*r,d*(r+1)],rng)
                y,w,c=insertion(x,d*r)
                z,v,e=insertion(y,d)
                assert 6*w<=n*(r*r-1) and 6*v<=n*(r*r-1)
                assert c+e<=w+v+max(0,n-d*r)+max(0,n-d)
                assert all(z[i]<z[i+d] for i in range(n-d))
                checks['uniform_routes']+=1
    for r in range(2,11):
        k,t=r+1,r-1
        M=r*(r-1)+2
        x=[k*a-(r*r-2)*s for a in range(M) for s in range(k)]
        n=len(x);I=chain_inv(x,1)
        assert all(x[i]<x[i+q] for q in (r*r,r+1) for i in range(n-q))
        assert 24*I==4*n*r*(r-1)*(r+2)-(r+1)*r*(r-1)*(r+2)*(r*r-3)
        y,w,_=insertion(x,r);z,v,_=insertion(y,1)
        assert z==sorted(x) and 3*(w+v)<=n*(r*r-1)
        assert (w+v)*r*(r+2)<=4*(r+1)*I
        checks['sharp_sources']+=1
    for K in range(2,13):
        for q in range(2,10):
            if gcd(K,q)!=1:continue
            T=3;L=q*T;n=K*L
            x=[s*L+a for a in range(L) for s in range(K)]
            assert sorted(x)==list(range(n))
            assert all(x[i]<x[i+K] for i in range(n-K))
            y,w,_=insertion(x,q)
            lower=q*T*(T-1)*K*(K-1)//4
            assert w==chain_inv(x,q) and w>=lower and 16*q*w>=n*n
            checks['quadratic_anchor_inputs']+=1
    layers=[]
    for K,r in ((4,2),(9,3),(16,4),(25,5),(36,6)):
        counts=Counter()
        for indices in combinations_with_replacement(range(r+1),5):
            p=1
            for j in indices:p*=K+j
            weight=factorial(5)
            for m in Counter(indices).values():weight//=factorial(m)
            counts[p]+=weight
        assert sum(counts.values())==(r+1)**5
        for p,multiplicity in counts.items():assert multiplicity<=divisors_count(p)**4
        layers.append(dict(K=K,r=r,distinct_products=len(counts),ordered_tuples=sum(counts.values())))
        checks['finite_product_layers']+=1
    root=Path(__file__).resolve().parent
    names=['scratch-root-sparse-square-entry.md','verify_root_sparse_square_entry.py']
    result=dict(all_checks_passed=True,checks=checks,finite_layers=layers,
                asymptotic_product_proof='analytic divisor bound, not extrapolation',
                cheap_prefix_constructed=False,global_optimality_claimed=False,lean_verified=False,
                hashes={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in names})
    (root/'scratch-root-sparse-square-entry-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
