"""Fresh exact checks of ordinary signed-tail and common exponential payment."""
from collections import Counter
from itertools import permutations
from pathlib import Path
from random import Random
import json


def potential(a):
    n=len(a)
    return sum(4**(n+i-v)+4**(n-i+v) for i,v in enumerate(a))


def run(x,word,counts):
    a=list(x);n=len(a);entry=potential(a);weighted=0
    for g in word:
        if g>=n:continue
        ds=[i-v for i,v in enumerate(a)]
        inv=sum(a[i]>a[j] for i in range(n) for j in range(i+g,n,g))
        tail=sum(2*abs(d)>k*g for d in ds for k in range(1,n))
        assert inv<=tail
        assert g*inv<=2*sum(map(abs,ds))
        w=c=0
        for i in range(g,n):
            j=i
            while j>=g:
                c+=1
                if a[j-g]<a[j]:break
                p=j-g;b=a[j];aa=a[p];delta=aa-b
                before=potential(a)
                # 2*4^n times the RHS of exact cosh formula (5).
                # cosh(lambda*m)=(2^(2m)+2^(-2m))/2.
                two_m=p+j-aa-b
                core=(4**g-1)*(4**delta-1)
                exact=core*(2**(2*n-g-delta+two_m)+2**(2*n-g-delta-two_m))
                assert 2*n-g-delta-abs(two_m)>=0
                a[p],a[j]=a[j],a[p]
                after=potential(a)
                assert before-after==exact
                lower=6*delta*2**(2*n-g-1)*(4**g-1)
                assert exact>=lower
                weighted+=lower
                assert weighted<=entry-after
                w+=1;j-=g
        assert w==inv and c<=w+n-g
        counts['passes']+=1;counts['moves']+=w
        counts['comparisons']+=c;counts['scans']+=n-g
    assert weighted<=entry-2*n*4**n
    counts['histories']+=1


def main():
    rng=Random(271027);counts=Counter()
    for n in range(2,8):
        for x in permutations(range(n)):
            word=list(range(n-1,0,-1))
            rng.shuffle(word)
            word+=list(range(2,n))+[1]
            run(x,word,counts)
    for n in (9,17,31,65,129):
        for _ in range(5):
            x=list(range(n));rng.shuffle(x)
            run(x,[rng.randrange(1,n) for _ in range(20)]+[1],counts)
    out={'counts':dict(counts),'scope':'Exact ordinary full-pass fees, exact micro exponential drop and one mixed-history bank; no new full sorting rate.'}
    Path(__file__).with_name('scratch-root-oct27-convex-transport-batch-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
