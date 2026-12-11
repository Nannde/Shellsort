"""Exact positive Pascal-cone witnesses for already-held OP odd helpers."""
from pathlib import Path
from math import comb
import json


def ceildiv(a,b):return (a+b-1)//b


def construct(h,t):
    H=1<<h;B=1<<t;p=B-3;ell=B+3
    J,power=0,1
    while power<H:J+=1;power*=p
    depth,power=0,1
    while power<ell:depth+=1;power*=3
    previous=[1<<v for v in range(h)];old_c=1;inv=pow(-p,-1,H)
    endpoints=[[(1<<v)*(H+1) for v in range(h)]]
    counts={'raw':0,'pascal_skips':0,'surviving':0};byrow=[]
    for j in range(1,J+1):
        c=old_c*inv%H;r=[c*(1<<v)%H for v in range(h)]
        current=[0]*h;gaps=[0]*h;row_skip=0
        for v in reversed(range(h)):
            rn=r[v+1] if v+1<h else 0;rf=r[v+t] if v+t<h else 0
            ro=old_c*(1<<v)%H
            qn=current[v+1] if v+1<h else 0;qf=current[v+t] if v+t<h else 0
            q=max(1,ceildiv(qn-(2*r[v]-rn)//H,2),
                  ceildiv(previous[v]+2*qf-(ell*r[v]-ro-2*rf)//H,ell))
            current[v]=q;gaps[v]=H*q+r[v];g=gaps[v]
            for b in reversed(range(depth)):
                n=3**b;counts['raw']+=1;found=False
                for d in range(1,min(b,j)+1):
                    cost=0
                    for k in range(d+1):
                        index=v+t*(d-k)
                        if index>=h:continue
                        endpoint=gaps[index] if k==0 else endpoints[j-k][index]
                        cost+=3**(b-d)*comb(d,k)*endpoint
                    assert (n*g-cost)%H==0
                    if cost<=n*g:
                        found=True;break
                if found:counts['pascal_skips']+=1;row_skip+=1
                else:counts['surviving']+=1
        endpoints.append(gaps);previous,old_c=current,c;byrow.append(row_skip)
    return {'h':h,'t':t,'rows':J,'depth':depth,**counts,'skips_by_row':byrow,
            'surviving_per_h_squared':counts['surviving']/h**2}


def main():
    results=[]
    for h in (16,32,64,128,256,512):
        r=construct(h,max(3,h.bit_length()-1));results.append(r)
        print(json.dumps({k:v for k,v in r.items() if k!='skips_by_row'}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'scope':'exact positive identities; sufficient inert deletes only; no rate claim',
        'results':results},indent=2)+'\n',encoding='utf8')


if __name__=='__main__':main()
