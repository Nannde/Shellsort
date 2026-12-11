"""Independent finite all-entry samples, exact sources, and dense prefix compatibility."""
from pathlib import Path
from math import gcd
import random,hashlib,json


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


def entry(n,gaps,rng):
    todo=set(range(n));done=set();x=[None]*n
    for rank in range(n):
        allowed=[i for i in todo if all(i<h or i-h in done for h in gaps)]
        i=rng.choice(allowed);x[i]=rank;todo.remove(i);done.add(i)
    return x


def sharp_value(r,q,i):
    if r==1:return i
    s=pow(q,-1,r)*i%r
    assert (q+1)*(r-1-2*s)%2==0
    return i+(q+1)*(r-1-2*s)//2


def main():
    rng=random.Random(20261011303)
    checks=dict(semigroup_lags=0,uniform_actual_inputs=0,noncoprime_inputs=0,
                sharp_actual_inputs=0,output_core_checks=0,
                dense_prefix_histories=0,dense_actual_passes=0)
    for r in range(2,11):
        for t in range(1,4):
            for q in range(1,3*r+2):
                g=gcd(r,q);m=r//g
                if q<t*(r-g):continue
                p=q+t*r;Q=q//g;P=p//g
                for ell in range(m,5*m+3):
                    a,d=divmod(ell,m)
                    assert ell*Q==d*P+m*(a*Q-d*t)
                    assert a*Q-d*t>=0
                    checks['semigroup_lags']+=1
                n=3*p+7
                x=entry(n,[r,p],rng);y,w,c=insert(x,q)
                assert 2*w<=n*(m-1)
                assert c<=w+max(0,n-q)
                assert c>=w+n-m*q
                checks['uniform_actual_inputs']+=1
                checks['noncoprime_inputs']+=g>1
                n=6*r*q+g+1
                x=[g*sharp_value(m,Q,i//g)+i%g for i in range(n)]
                assert len(set(x))==n
                assert all(x[i]<x[i+h] for h in (r,p) for i in range(n-h))
                y,w,c=insert(x,q)
                assert 2*w<=n*(m-1)
                assert 2*w>=n*(m-1)-2*q*(m-1)**2
                if m>1:
                    for i in range(2*r*q,n-2*r*q):
                        j=i//g;s=pow(Q,-1,m)*j%m
                        expected=g*(j+(Q-1)*(m-1-2*s)//2)+i%g
                        assert y[i]==expected
                        checks['output_core_checks']+=1
                checks['sharp_actual_inputs']+=1
    for r in range(2,11):
        for L in (2,4,7):
            qs=[1+j*r for j in range(L+1)];P=qs[-1]
            a=0
            for q in qs[:-1]:a=2*q-a
            D=a*(r-1)//2;n=21*L*D+7
            source=[i+a*(r-1-2*(i%r))//2 for i in range(n)]
            for x in (source,entry(3*P+11,[r,P],rng)):
                N=len(x);wtotal=ctotal=0
                for q in reversed(qs[1:-1]):
                    x,w,c=insert(x,q)
                    assert 2*w<=N*(r-1)
                    assert w+N-r*q<=c<=w+N-q
                    wtotal+=w;ctotal+=c;checks['dense_actual_passes']+=1
                assert 2*wtotal<=(L-1)*N*(r-1)
                checks['dense_prefix_histories']+=1
    root=Path(__file__).resolve().parent
    names=['scratch-root-dense-pass-linear-arity.md','verify_root_dense_pass_linear_arity.py']
    result=dict(all_checks_passed=True,checks=checks,
                proof_method='semigroup long-lag closure plus exact quadratic rank potential',
                full_input_uniform_bound=True,global_optimality_claimed=False,lean_verified=False,
                hashes={n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in names})
    (root/'scratch-root-dense-pass-linear-arity-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
