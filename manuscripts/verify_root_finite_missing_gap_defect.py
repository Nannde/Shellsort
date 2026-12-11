"""Independent all-input missing-gap defect mapping and unbounded fine births."""
from collections import Counter
from pathlib import Path
import json, random


def ordered(x,g): return all(x[i]<=x[i+g] for i in range(max(0,len(x)-g)))


def fold(x,g):
    out=x[:]
    for a in range(min(g,len(x))):
        indices=list(range(a,len(x),g))
        for i,v in zip(indices,sorted(x[i] for i in indices)):out[i]=v
    return out


def defect(x,d):
    # Count and rank/key-span sum of d-chain inversions independently.
    ordered_values=sorted(set(x)); ranks={v:i+1 for i,v in enumerate(ordered_values)}
    size=len(ordered_values); total=span=0
    for a in range(min(d,len(x))):
        count_bit=[0]*(size+1); sum_bit=[0]*(size+1)
        seen=seen_sum=0
        for value in x[a::d]:
            idx=ranks[value]; k=idx; below=below_sum=0
            while k:
                below+=count_bit[k];below_sum+=sum_bit[k];k-=k&-k
            greater=seen-below;greater_sum=seen_sum-below_sum
            total+=greater;span+=greater_sum-greater*value
            seen+=1;seen_sum+=value;k=idx
            while k<=size:
                count_bit[k]+=1;sum_bit[k]+=value;k+=k&-k
    return total,span


def check_mapping(x,d,p,h,q,s):
    assert ordered(x,p) and ordered(x,h)
    assert p%d==q%d==1 and h%d==s%d
    A=s*q-h;assert A>0
    delta=max(p-q,0)
    K=sum((j*delta+A-1)//A for j in range(1,s))
    hits=Counter();short=W=long_span=0
    for i in range(len(x)):
        for v in range(i+q,len(x),q):
            if x[i]<=x[v]:continue
            W+=1;t=(v-i)//q;k,j=divmod(t,s)
            numerator=k*A-j*(p-q);assert numerator%d==0
            alpha=numerator//d
            if alpha<0:short+=1;continue
            assert alpha>0
            u=i+k*h+j*p
            assert i<=u<v<len(x) and x[i]<=x[u] and x[u]>x[v]
            assert v-u==alpha*d
            assert x[i]-x[v]<=x[u]-x[v]
            hits[u,v]+=1
            assert hits[u,v]<=s
            if t>=s:long_span+=x[i]-x[v]
    Id,Sd=defect(x,d)
    assert short<=len(x)*K and W<=len(x)*K+s*Id
    if s==3 and A>=2*delta:
        assert K<=2 and W<=2*len(x)+3*Id
        assert long_span<=3*Sd
    return W,max(hits.values(),default=0)


def birth(d,M,r):
    assert d>=4 and M%d==0 and M>=4*d
    p,h,q=M+1,M-d+3,M-d+1;n=q+2*d+1
    b=[0]*n
    for i in (0,p,h):b[i]=3
    b[q]=1;b[q+2*d]=2
    y=[(n+1)*value+i for i,value in enumerate(b)]
    ranks={v:i for i,v in enumerate(sorted(y))};x=[ranks[v] for v in y]
    assert len(set(x))==n and ordered(x,p) and ordered(x,h)
    assert 3*q-h>=2*(p-q)
    out=fold(x,q); expected=x[:];expected[0],expected[q]=expected[q],expected[0]
    assert out==expected
    before,S_before=defect(x,d);after,S_after=defect(out,d)
    expected_before=(q-1)//d+4
    assert before==expected_before and after==expected_before+1
    assert S_after<=S_before
    if M>=16*r*d:assert p-q<=2*M//r
    return dict(d=d,M=M,r=r,N=n,p=p,h=h,q=q,
                Id_before=before,Id_after=after,
                rank_span_before=S_before,rank_span_after=S_after,
                fitting=M>=16*r*d,mesh=p-q<=2*M//r,
                unique_q_inversion=True,formula_verified=True)


def main():
    rng=random.Random(2026101133);cases=0;max_mult=0
    for d in (4,8,16):
        M=8*d;p=M+1;q=M//2+1
        for s in range(2,min(d,7)):
            h=M-d+s
            for trial in range(24):
                n=3*M+5*d
                x=list(range(n));rng.shuffle(x)
                x=fold(fold(x,p),h)
                W,mult=check_mapping(x,d,p,h,q,s)
                assert sum(x[i]>x[v] for i in range(n) for v in range(i+q,n,q))==W
                max_mult=max(max_mult,mult);cases+=1
    rows=[birth(d,M,128) for d,M in ((4,32),(4,512),(4,8192),(64,131072))]
    result=dict(all_checks_passed=True,seed=2026101133,
                independently_mapped_arrays=cases,maximum_observed_multiplicity=max_mult,
                exact_birth_family_cases=rows,
                scope='finite attained-p/h single-pass all-input defect certificate and arbitrary-scale fine nonmonotonicity; no temporal upper')
    Path('scratch-root-finite-missing-gap-defect-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))

if __name__=='__main__':main()
