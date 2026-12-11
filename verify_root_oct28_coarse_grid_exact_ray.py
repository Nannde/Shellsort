"""Independent exact ray-quotient identities and finite certificate sums."""
from pathlib import Path
from random import Random
from math import gcd, isqrt
import json


def grid(n,A,B):
    cells=[];a=0;u=1
    while u<n:
        b=0;v=u
        while v<n:
            cells.append((v,a,b));b+=1;v*=B
        a+=1;u*=A
    assert len({c[0] for c in cells})==len(cells)
    return sorted(cells,reverse=True)


def two_semigroup(limit,A,B):
    reachable=bytearray(limit+1);reachable[0]=1
    for t in range(1,limit+1):
        reachable[t]=(t>=A and reachable[t-A]) or (t>=B and reachable[t-B])
    return reachable


def insertion(x,g):
    w=c=0
    for i in range(g,len(x)):
        key=x[i];j=i
        while j>=g:
            c+=1
            if x[j-g]<key:break
            x[j]=x[j-g];j-=g;w+=1
        x[j]=key
    return w,c,max(0,len(x)-g)


def check(n,A,B,rng,thin=False,literal=False):
    assert gcd(A,B)==1
    cells=grid(n,A,B)
    if thin:
        cells=[c for c in cells if c[0]==1 or rng.randrange(2)]
    normalized=two_semigroup(max(n,(A-1)*(B-1)),A,B)
    holes=[k for k in range(1,(A-1)*(B-1)) if not normalized[k]]
    assert len(holes)==(A-1)*(B-1)//2
    reachable=bytearray(n);reachable[0]=1
    ray_checks=bill=scans=W=C=0
    residual=n*(n-1)//2
    cutoff_bill=residual
    x=list(range(n));rng.shuffle(x)
    for g,a,b in cells:
        current=0
        for k in range(1,(n-1)//g+1):
            if not thin:
                assert bool(reachable[k*g])==bool(normalized[k])
            else:
                assert not reachable[k*g] or normalized[k]
            if not reachable[k*g]:current+=n-k*g
            ray_checks+=1
        bill+=current;scans+=n-g
        if literal:
            w,c,s=insertion(x,g)
            assert w<=current
            W+=w;C+=c
        # Independent unbounded positive-combination dynamic programming.
        for t in range(g,n):
            if reachable[t-g]:reachable[t]=1
        next_residual=sum(n-t for t in range(1,n) if not reachable[t])
        assert residual-next_residual>=current
        assert bill+next_residual<=cutoff_bill
        residual=next_residual;cutoff_bill=bill+next_residual
    assert all(reachable)
    if literal:
        assert x==list(range(n)) and C<=W+scans
    double=sum(n-k*g for k in holes for g,_,_ in cells if k*g<n)
    if not thin:
        assert double==bill
        dilations=[k*g for k in holes for g,_,_ in cells if k*g<n]
        assert len(dilations)==len(set(dilations))
        core_bill=0
        for distance in range(1,n):
            core=distance
            while core%A==0:core//=A
            while core%B==0:core//=B
            if not normalized[core]:core_bill+=n-distance
        assert core_bill==bill
    else:assert double<=bill
    return dict(n=n,A=A,B=B,thin=thin,literal=literal,passes=len(cells),
                ray_checks=ray_checks,genus=len(holes),exact_ray_bill=bill,
                base_hole_double_sum=double,scans=scans,
                literal_moves=W if literal else None,
                literal_comparisons=C if literal else None)


def candidate_bases(n):
    h0=(n-1).bit_length()
    q=max(3,isqrt(h0))
    A=2;B=3
    while 2*A<=q:A*=2
    while 3*B<=q:B*=3
    return A,B


def integer_count_sum(n,A,B,multiplier=1):
    # A is a power of two. Counts g with multiplier*g<n without floats.
    assert A&(A-1)==0
    stride=A.bit_length()-1
    count=total=0;v=1
    while multiplier*v<n:
        quotient=(n-1)//(multiplier*v)
        width=(quotient.bit_length()-1)//stride+1
        count+=width
        total+=v*(A**width-1)//(A-1)
        v*=B
    return count,total


def symbolic_candidate(exponent):
    n=1<<exponent;A,B=candidate_bases(n)
    count,total=integer_count_sum(n,A,B)
    normalized=two_semigroup((A-1)*(B-1),A,B)
    holes=[k for k in range(1,len(normalized)) if not normalized[k]]
    ray=0
    for k in holes:
        P,J=integer_count_sum(n,A,B,k)
        ray+=n*P-k*J
    s=A.bit_length()-1;t=0;v=B
    while v>1:v//=3;t+=1
    for u,v in [(1,1),(s,t),(s+1,t+1),(exponent//2,1)]:
        if 4*2**u*3**v<=n:
            a=s*((u-1)//s);b=t*((v-1)//t)
            assert a<u and b<v and 2**(u-a)*3**(v-b)<=A*B
            assert 2**a*3**b<n
    return dict(n_power_of_two=exponent,A=A,B=B,passes=count,genus=len(holes),
                exact_scans=str(n*count-total),exact_ray_bill=str(ray),
                scope='integer symbolic counts only; no length-N input executed')


def main():
    rng=Random(281141)
    pairs=[(2,3),(4,9),(8,9),(8,27),(16,27),(16,81),
           (4,5),(5,8),(6,7),(6,35),(9,10),(25,32)]
    rows=[]
    for A,B in pairs:
        for n in [31,128,257,1025,8193]:
            rows.append(check(n,A,B,rng,literal=n<=257))
        for n in [129,513,2049]:
            rows.append(check(n,A,B,rng,thin=True,literal=n<=513))
    for n in [1,2,3,31,257,4097]:
        A,B=candidate_bases(n)
        assert integer_count_sum(n,A,B)==(len(grid(n,A,B)),sum(g for g,_,_ in grid(n,A,B)))
        rows.append(check(n,A,B,rng,literal=True))
    symbolic=[symbolic_candidate(k) for k in [32,64,128,256,512,1024]]
    result=dict(status='passed',histories=len(rows),
                full_grids=sum(not r['thin'] for r in rows),
                subset_grids=sum(r['thin'] for r in rows),
                actual_complete_histories=sum(r['literal'] for r in rows),
                exact_ray_membership_checks=sum(r['ray_checks'] for r in rows),
                passes=sum(r['passes'] for r in rows),results=rows,
                symbolic_count_cases=len(symbolic),symbolic_results=symbolic)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['results','symbolic_results']}))


if __name__=='__main__':main()
