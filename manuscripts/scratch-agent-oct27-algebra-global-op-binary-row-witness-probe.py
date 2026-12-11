"""Actual cross-row positive witnesses for inert OP kernel levels.

No H-residue AP or float certificate; identities use completed original
macro endpoints, positive binary sums, and nonnegative H multiples.
"""
from pathlib import Path
import json


def ceildiv(a,b):return (a+b-1)//b


def construct(h,t):
    H=1<<h;B=1<<t;p=B-3;ell=B+3
    J,power=0,1
    while power<H:J+=1;power*=p
    depth,power=0,1
    while power<ell:depth+=1;power*=3
    previous=[1<<v for v in range(h)]
    old_c=1;inv=pow(-p,-1,H)
    endpoints=[[ (1<<v)*(H+1) for v in range(h)]]
    coefficients=[1]
    counts={'raw':0,'initial':0,'repeat':0,'crossrow':0,'surviving':0}
    executed=set()
    by_row=[]
    for j in range(1,J+1):
        c=old_c*inv%H
        r=[c*(1<<v)%H for v in range(h)]
        current=[0]*h;gaps=[0]*h;witnesses=0
        for v in reversed(range(h)):
            rn=r[v+1] if v+1<h else 0;rf=r[v+t] if v+t<h else 0
            ro=old_c*(1<<v)%H
            qn=current[v+1] if v+1<h else 0;qf=current[v+t] if v+t<h else 0
            k2=(2*r[v]-rn)//H;kl=(ell*r[v]-ro-2*rf)//H
            q=max(1,ceildiv(qn-k2,2),ceildiv(previous[v]+2*qf-kl,ell))
            current[v]=q;gaps[v]=H*q+r[v];g=gaps[v]
            modulus=1<<(h-v);inv_c=pow(c,-1,modulus)
            for b in reversed(range(depth)):
                n=3**b;gap=n*g;counts['raw']+=1
                quotient,residue=divmod(gap,H)
                if quotient>=residue:
                    counts['initial']+=1;continue
                if gap in executed:
                    counts['repeat']+=1;continue
                found=False
                for old,oldcoef in zip(endpoints,coefficients):
                    relative=oldcoef*inv_c%modulus
                    bits=(n-relative)%modulus
                    assert bits%2==0
                    cost=old[v]
                    while bits and cost<=gap:
                        bit=bits&-bits;i=bit.bit_length()-1
                        cost+=gaps[v+i];bits-=bit
                    if bits==0 and cost<=gap:
                        assert (gap-cost)%H==0
                        found=True;break
                if found:
                    counts['crossrow']+=1;witnesses+=1
                else:
                    counts['surviving']+=1;executed.add(gap)
        endpoints.append(gaps);coefficients.append(c)
        previous,old_c=current,c
        by_row.append(witnesses)
    return {'h':h,'t':t,'rows':J,'depth':depth,**counts,
            'crossrow_by_row':by_row,
            'surviving_per_h_squared':counts['surviving']/h**2}


def main():
    results=[]
    for h in (16,32,64,96,128,192,256):
        result=construct(h,max(3,h.bit_length()-1));results.append(result)
        print(json.dumps({k:v for k,v in result.items() if k!='crossrow_by_row'}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'scope':'exact sufficient cross-row inert witnesses; no full-positive-closure or asymptotic claim',
        'results':results},indent=2)+'\n',encoding='utf8')


if __name__=='__main__':main()
