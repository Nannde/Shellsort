"""Exact original-input energy/coarea and covariance audit, no law reset."""
from fractions import Fraction as F
from itertools import permutations
from math import factorial, comb, gcd
from pathlib import Path
import json


def binary_pass(z,g):
    z=list(z)
    for r in range(g):
        idx=list(range(r,len(z),g));count=sum(z[i] for i in idx)
        for j,i in enumerate(idx):z[i]=int(j<count)
    return tuple(z)


def rank_pass(x,g):
    x=list(x)
    for i in range(g,len(x)):
        key=x[i];j=i
        while j>=g and x[j-g]>key:
            x[j]=x[j-g];j-=g
        x[j]=key
    return x


def beta(a,b):
    return F(factorial(a)*factorial(b),factorial(a+b+1))


def audit(n,prefix,g):
    first=[[0]*g for _ in range(n+1)]
    second=[0]*(n+1);moment=[0]*(n+1)
    samples=[]
    for mask in range(1<<n):
        z=tuple((mask>>i)&1 for i in range(n));t=sum(z)
        for h in prefix:z=binary_pass(z,h)
        assert sum(z)==t
        L=[sum(z[r::g]) for r in range(g)]
        for r in range(g):first[t][r]+=L[r]
        second[t]+=sum(v*v for v in L)
        out=binary_pass(z,g)
        M=sum(i*v for i,v in enumerate(out))-t*(t-1)//2
        assert 2*M==g*sum(v*v for v in L)-t*t+sum((2*r-g+1)*L[r] for r in range(g))
        moment[t]+=M;samples.append((t,z,L,M))
    integral_mean_squares=sum(first[t][r]*first[u][r]*beta(t+u,2*n-t-u)
                              for t in range(n+1) for u in range(n+1) for r in range(g))
    integral_second=sum(second[t]*beta(t,n-t) for t in range(n+1))
    integral_linear=sum((F(r)-F(g-1,2))*first[t][r]*beta(t,n-t)
                        for r in range(g) for t in range(n+1))
    integral_D=g*(integral_second-integral_mean_squares)-F(n,6)
    constant=F(g*g-1,24)
    integral_A=F(g,2)*integral_mean_squares-F(n*n,6)+integral_linear+constant
    integral_M=sum(moment[t]*beta(t,n-t) for t in range(n+1))
    assert integral_M==integral_A+integral_D/2-constant
    assert 0<=integral_D<=F((g-1)*n,6)
    assert integral_A>=0
    # Exhaustive original uniform rank-input average, independent numeric sort.
    sumQ=0
    for x in permutations(range(n)):
        for h in tuple(prefix)+(g,):x=rank_pass(x,h)
        sumQ+=sum((i-v)**2 for i,v in enumerate(x))
    meanQ=F(sumQ,factorial(n))
    assert meanQ==2*(n+1)*integral_M
    association_checks=0
    for a,b in [(1,2),(1,3),(2,3)]:
        den=b**n;weights=[a**t*(b-a)**(n-t) for t,_,_,_ in samples]
        meanZ=[F(sum(w*z[i] for w,(_,z,_,_) in zip(weights,samples)),den)
               for i in range(n)]
        cov=[]
        for i in range(n):
            row=[]
            for j in range(n):
                value=F(sum(w*z[i]*z[j] for w,(_,z,_,_) in zip(weights,samples)),den)-meanZ[i]*meanZ[j]
                assert value>=0;association_checks+=1;row.append(value)
            cov.append(row)
        assert sum(map(sum,cov))==n*F(a,b)*(1-F(a,b))
        D=g*sum(cov[i][j] for i in range(n) for j in range(n) if (i-j)%g==0)-sum(map(sum,cov))
        assert 0<=D<=(g-1)*n*F(a,b)*(1-F(a,b))
        expectedM=F(sum(w*M for w,(_,_,_,M) in zip(weights,samples)),den)
        mu=[sum(meanZ[r::g]) for r in range(g)]
        bs=[r+g*mu[r] for r in range(g)];center=sum(bs)/g
        A=sum((x-center)**2 for x in bs)/(2*g)
        assert expectedM==A+D/2-constant
    # Independent reveal-martingale covariance factorization at p=1/2.
    matrix=[[F(0) for _ in range(n)] for _ in range(n)]
    factors=0;contrast=F(0)
    output_by_mask=[z for _,z,_,_ in samples]
    for v in range(n):
        for history in range(1<<v):
            diff=[0]*n
            for rest in range(1<<(n-v-1)):
                mask=history+(rest<<(v+1))
                z0=output_by_mask[mask];z1=output_by_mask[mask|(1<<v)]
                for i in range(n):diff[i]+=z1[i]-z0[i]
            influence=[F(x,1<<(n-v-1)) for x in diff]
            assert all(x>=0 for x in influence) and sum(influence)==1
            weight=F(1,4*(1<<v))
            for i in range(n):
                for j in range(n):matrix[i][j]+=weight*influence[i]*influence[j]
            residue=[sum(influence[r::g]) for r in range(g)]
            contrast+=weight*(g*sum(x*x for x in residue)-1)
            factors+=1
    den=1<<n
    mu=[F(sum(z[i] for z in output_by_mask),den) for i in range(n)]
    direct=[[F(sum(z[i]*z[j] for z in output_by_mask),den)-mu[i]*mu[j]
             for j in range(n)] for i in range(n)]
    assert matrix==direct
    assert contrast==g*sum(matrix[i][j] for i in range(n) for j in range(n)
                           if (i-j)%g==0)-F(n,4)
    one_pass_formula=None
    if len(prefix)==1:
        h=prefix[0];direct_formula=F(0)
        for r in range(h):
            length=len(range(r,n,h))
            for u in range(length):
                probs=[F(0)]*g
                for k in range(u+1):probs[(h*k)%g]+=F(comb(u,k),1<<u)
                direct_formula+=F(1,4)*(g*sum(x*x for x in probs)-1)
        assert direct_formula==contrast
        d=gcd(h,g)
        lower=F((d-1)*n,4)
        upper=lower+F(h,12)*(F(g*g,d)-d)
        assert lower<=contrast<=upper
        if h%g==0:assert contrast==F((g-1)*n,4)
        one_pass_formula=str(direct_formula)
    return dict(n=n,prefix=prefix,g=g,mean_Q=str(meanQ),
                integral_mean_profile=str(integral_A),
                integral_covariance_contrast=str(integral_D),
                association_checks=association_checks,rank_inputs=factorial(n),
                reveal_probability_vectors=factors,one_pass_contrast=one_pass_formula)


if __name__=='__main__':
    cases=[(n,[],g) for n in range(2,8) for g in range(1,n)]
    cases += [(8,[7],6),(8,[6],7),(8,[7,5],3),(8,[7,5,3],1),
              (7,[6,5],3),(7,[6,4],2),(6,[2,5],3),
              (8,[6],3),(8,[6],4),(8,[5],3),(8,[4],3),(7,[4],2)]
    rows=[audit(*case) for case in cases]
    # Equal runner lengths: exact one-pass uniform-input energy.
    for row in rows:
        n=row['n'];g=row['g']
        if not row['prefix'] and n%g==0:
            assert F(row['mean_Q'])==F(n*(n+1)*(g-1),6)
    record=dict(status='PASS',scope='exact finite audit of all-word identities',rows=rows)
    Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',cases=len(rows),
                         rank_inputs=sum(r['rank_inputs'] for r in rows),
                         association_checks=sum(r['association_checks'] for r in rows),
                         reveal_vectors=sum(r['reveal_probability_vectors'] for r in rows))))
