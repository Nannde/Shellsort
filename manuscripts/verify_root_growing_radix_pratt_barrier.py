"""Independent all-input comparison obstruction for full (2,b) Pratt grids.
Actual inert source + exact mandatory budget, arbitrary order/repeats;
large-N grid arithmetic is integral and does not simulate enormous arrays.
"""
from pathlib import Path
import random
import json
from math import log


def grid(n,b):
    gaps=set();power=1
    while power<n:
        q=power
        while q<n:gaps.add(q);q*=2
        power*=b
    return tuple(sorted(gaps,reverse=True))


def exact_budget(n,b):
    # For odd b each tower has distinct 2-adic valuation and odd part.
    assert b>=3 and b%2
    power=1;count=total=0
    while power<n:
        length=((n-1)//power).bit_length()
        count+=length
        total+=power*((1<<length)-1)
        power*=b
    return n*count-total,count


def source(n,b):
    m=n//2;eps=n%2
    j=min((b-1)//2,m) if b%2 else m
    colors=[1]*j+[r for _ in range(m-j) for r in (0,1)]+[0]*(j+eps)
    counts=[0,0];x=[None]*n
    for rank,r in enumerate(colors):
        x[r+2*counts[r]]=rank;counts[r]+=1
    moves=m*j-j*(j-1)//2
    return tuple(x),moves,j


def run(x,word):
    y=list(x);W=C=R=0
    for q in word:
        w=c=r=0
        for i in range(q,len(y)):
            key=y[i];t=i;failed=False
            while t>=q:
                c+=1
                if y[t-q]<key:failed=True;break
                y[t]=y[t-q];t-=q;w+=1
            y[t]=key
            if not failed:r+=1
        if q!=1:assert w==0
        W+=w;C+=c;R+=r
    return tuple(y),W,C,R


def main():
    rng=random.Random(327)
    actualcases=nonunit_checks=budgets=0
    for n in range(2,129):
        choices=set(range(3,min(n+8,25),2))|{n+1 if n%2==0 else n+2}
        for b in sorted(choices):
            x,moves,j=source(n,b)
            assert all(x[i]<x[i+2] for i in range(n-2))
            assert all(x[i]<x[i+b] for i in range(max(0,n-b)))
            g=grid(n,b)
            B,count=exact_budget(n,b)
            assert B==sum(n-q for q in g) and count==len(g)
            budgets+=1
            for style in range(3):
                word=list(g)
                if style==1:word=list(reversed(word))
                if style==2:
                    rng.shuffle(word)
                    word+=rng.choices(list(g),k=4)
                    extra=[q for q in range(2,n) if any((q-b*t)>=0 and (q-b*t)%2==0 for t in range(q//b+1))]
                    if extra:word+=rng.choices(extra,k=3)
                    word+=[n+2]
                actualB=sum(max(0,n-q) for q in word)
                out,W,C,R=run(x,word)
                assert out==tuple(range(n)) and W==moves and R==1
                assert C==actualB+moves-1
                actualcases+=1
                nonunit_checks+=sum(q!=1 for q in word)
    even_cases=0
    for n in range(2,100):
        for b in (2,4,6,10,20):
            x,moves,j=source(n,b)
            g=grid(n,b)
            out,W,C,R=run(x,g)
            assert W==n//2*(n//2+1)//2 and W==moves
            even_cases+=1
    large_rows=[]
    for exponent in (32,64,128,256,512,1024,2048,4096):
        n=1<<exponent;H=exponent*log(2);ell=log(H)
        b=max(3,int(H*H/(ell*ell)))
        if b%2==0:b+=1
        B,count=exact_budget(n,b)
        m=n//2;j=min((b-1)//2,m)
        moves=m*j-j*(j-1)//2
        lower=B+moves-1
        # At these exact dyadic N and polynomial-radix values, error from
        # integral triangle and geometric tower budget is well inside 3NH.
        # Avoid converting astronomical n to double: scale all exact values.
        ratioB=B/n
        assert abs(ratioB-H*H/(2*log(2)*log(b)))<=3*H
        target=H*H/ell
        large_rows.append(dict(log2N=exponent,radix=b,pass_count=count,
                               mandatory_budget_per_N=ratioB,
                               inert_source_moves_per_N=moves/n,
                               witness_lower_over_NH2_div_logH=(lower/n)/target,
                               calibration_limit=1/(4*log(2))))
    result=dict(actual_same_source_order_repeat_semigroup_cases=actualcases,
                all_nonunit_inert_pass_checks=nonunit_checks,
                exact_odd_radix_grid_budget_cases=budgets,
                even_radix_quadratic_actual_sources=even_cases,
                large_integer_radix_calibrations=large_rows,passed=True,
                scope='Full generalized Pratt grid 2^a b^j, b odd allowed to grow with N: exact single-source C=B+W1-1 and uniform Omega(N log^2 N/loglogN) lower over all radix choices. Sharp leading constant only for the budget-plus-this-witness lower certificate, not for actual minimax upper; no unrestricted matching claim.')
    Path('scratch-root-growing-radix-pratt-barrier-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='large_integer_radix_calibrations'},ensure_ascii=False))


if __name__=='__main__':main()
