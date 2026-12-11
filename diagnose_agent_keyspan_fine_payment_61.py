"""Random retained-filter diagnostics; not a proof of uniform payment."""
import json
import random
from pathlib import Path


def inv(a,g):
    total=0
    for r in range(min(g,len(a))):
        ones=0
        for i in range(r,len(a),g):
            if a[i]: ones+=1
            else: total+=ones
    return total


def gap_sort(a,g):
    b=a[:]
    for r in range(min(g,len(a))):
        ids=range(r,len(a),g)
        count=sum(a[i] for i in ids)
        zeroes=len(ids)-count
        for t,i in enumerate(ids): b[i]=int(t>=zeroes)
    return b


def lag(a,g): return sum(x*(1-y) for x,y in zip(a,a[g:]))


def main():
    rng=random.Random(61)
    rows=[]
    tested=positive=0
    global_best=None
    for d in (4,8,16,32):
        for base in (2*d,4*d,8*d,16*d):
            q=base+1
            for p in (q+d,q+2*d,q+4*d):
                for h in (q+2,q+d+2,max(3,q-2*d+2)):
                    if 3*q-h < 2*(p-q): continue
                    n=6*q+2*d
                    a=[0]*n
                    best=None
                    seen=longpositive=0
                    # Reversible single-site chain on the upward-filter lattice.
                    for sweep in range(100):
                        for _ in range(4*n):
                            i=rng.randrange(n)
                            if a[i]:
                                if all(i<g or not a[i-g] for g in (p,h)):
                                    a[i]=0
                            elif all(i+g>=n or a[i+g] for g in (p,h)):
                                a[i]=1
                        if sweep<20: continue
                        assert all(a[i]<=a[i+g] for g in (p,h) for i in range(n-g))
                        b=gap_sort(a,q)
                        drop=inv(a,d)-inv(b,d)
                        long=inv(a,q)-lag(a,q)-lag(a,2*q)
                        assert drop>=0
                        seen+=1; tested+=1
                        if long:
                            longpositive+=1; positive+=1
                            rec=dict(drop=drop,long=long,input=a[:],output=b)
                            if best is None or drop*best['long']<best['drop']*long:
                                best=rec
                            if global_best is None or drop*global_best['long']<global_best['drop']*long:
                                global_best=dict(d=d,q=q,p=p,h=h,n=n,**rec)
                    rows.append(dict(d=d,q=q,p=p,h=h,n=n,tested=seen,
                        long_positive=longpositive,minimum=None if best is None else
                        {k:v for k,v in best.items() if k not in ('input','output')}))
    audit=dict(tested=tested,long_positive=positive,global_minimum=global_best,rows=rows,
               scope='Random retained binary-filter diagnostics only; no uniform theorem.')
    Path('scratch-agent-keyspan-fine-payment-diagnostic-61.json').write_text(json.dumps(audit,indent=2)+'\n')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'},indent=2))


if __name__=='__main__': main()
