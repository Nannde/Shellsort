"""Fresh arithmetic and real-runner checks of the conditional TOTAL reduction."""
import json
import math
from collections import Counter
from pathlib import Path
from random import Random


def run(x,word):
    a=list(x);w=c=scans=0;n=len(a)
    for g in word:
        scans+=max(0,n-g)
        for i in range(g,n):
            j=i
            while j>=g:
                c+=1
                if a[j-g]<a[j]:break
                a[j-g],a[j]=a[j],a[j-g];w+=1;j-=g
    return a,(w,c,scans)


def cells(n,q):
    out=set();a=1
    while a<n:
        b=a
        while b<n:out.add(b);b*=q+1
        a*=q
    return sorted(out,reverse=True)


def main():
    rng=Random(271031);counts=Counter()
    for n in range(2,80):
        for H in (1,2,3,7,16,81):
            x=list(range(n));rng.shuffle(x)
            word=[rng.randrange(1,12) for _ in range(7)]+[1]
            a,fee=run(x,[H*g for g in word]);total=[0,0,0];b=list(x)
            for r in range(min(H,n)):
                vals=x[r::H];order={v:i for i,v in enumerate(sorted(vals))}
                ranks=[order[v] for v in vals]
                _,f=run(ranks,word)
                yy,ff=run(vals,word);assert f==ff
                b[r::H]=yy;total=[s+t for s,t in zip(total,f)]
            assert a==b and tuple(total)==fee
            counts['uneven_runner_histories']+=1
    for q in range(2,40):
        for k in (2,3,4,6):
            for n in (q**k,q**k+1,q**(k+1)-1):
                cc=cells(n,q)
                assert len(cc)<=(k+1)*(k+2)//2
                seen=set()
                for h in cc:
                    assert q*h>=n or q*h in seen
                    assert (q+1)*h>=n or (q+1)*h in seen
                    seen.add(h)
                counts['coarse_grid_cases']+=1
    rows=[]
    for s in (1.1,1.25,1.35,1.4):
        k=next(k for k in range(2,500) if (k+1)*(k+2)*s*s<2*k*k)
        factor=(k+1)*(k+2)*s*s/(2*k*k)
        assert factor<1
        rows.append({'s':s,'k':k,'limit_source_coefficient':factor})
    out={'counts':dict(counts),'parameter_checks':rows,'scope':'Conditional reduction arithmetic and exact literal runner stitching; no compression-prefix existence claim.'}
    Path(__file__).with_name('scratch-root-oct27-paid-soft-total-bootstrap-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
