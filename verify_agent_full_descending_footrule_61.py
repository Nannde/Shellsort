"""Exact small audit of the full descending move bound and analytic witness."""
import itertools
import json
from pathlib import Path


def footrule(x):
    return sum(abs(value-i) for i,value in enumerate(x))


def prestate(n,h):
    k=n//2; l=n-k
    if h>=l:
        r=n-1-h
        return [k-r+2*i if i<=r else k+i if i<l else i-l if i<h
                else k-r-1+2*(i-h) for i in range(n)]
    p=l-h
    return [i if i<p or i>=l+h else p+1+2*(i-p) if i<l
            else p+2*(i-l) for i in range(n)]


def run(values,witness=False):
    x=list(values); n=len(x); initial=footrule(x); swaps=weighted=0
    for h in range(n-1,0,-1):
        if witness:
            assert x==prestate(n,h)
        touched=set(); count=0
        for end in range(h,n):
            j=end
            while j>=h and x[j-h]>x[j]:
                i=j-h; a,b=x[i],x[j]
                assert i<=b<a<=j
                assert i not in touched and j not in touched
                touched.update((i,j))
                old=abs(a-i)+abs(b-j)
                x[i],x[j]=b,a
                assert old-abs(b-i)-abs(a-j)==2*(a-b)
                weighted+=a-b;swaps+=1;count+=1
                if witness: assert a-b==1
                j-=h
        assert all(x[i]<x[j] for i in range(n) for j in range(i+h,n))
        if witness: assert count==min(h,n-h)
    assert x==list(range(n))
    assert 2*weighted==initial
    assert swaps<=initial//2<=n*n//4
    return swaps


def main():
    inputs=0; maxima=[]
    for n in range(1,9):
        best=0
        for values in itertools.permutations(range(n)):
            best=max(best,run(values)); inputs+=1
        assert best==n*n//4
        maxima.append(dict(n=n,max_moves=best))
    for n in range(2,65):
        k=n//2
        values=tuple(range(k,n))+tuple(range(k))
        assert run(values,witness=True)==n*n//4
    result=dict(exhaustive_inputs=inputs,exhaustive_maxima=maxima,
                analytic_witness_sizes=63,all_checks_passed=True)
    Path('scratch-agent-full-descending-footrule-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__': main()
