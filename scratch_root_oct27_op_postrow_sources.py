"""One original held-poset source for each true OP prefix image."""
from heapq import heappush,heappop
from pathlib import Path
import json
from scratch_root_oct27_op_direct_key_trajectory import load


def rightmost(n,gaps):
    gaps=sorted({g for g in gaps if g<n});degree=[sum(i>=g for g in gaps) for i in range(n)]
    ready=[-i for i in range(n) if degree[i]==0]
    from heapq import heapify
    heapify(ready);x=[0]*n
    for rank in range(n):
        i=-heappop(ready);x[i]=rank
        for g in gaps:
            j=i+g
            if j<n:
                degree[j]-=1
                if degree[j]==0:heappush(ready,-j)
    return x


def main():
    op=load();rows=[]
    for h in range(4,9):
        for t in sorted({3,min(h,5)}):
            pg=op.construct(h,t);H=1<<h;n=4*H*H+3
            direct=[x[0] for x in pg['modules']]
            for prefixrows in range(min(3,pg['J'])):
                prefix=direct[:h*prefixrows]
                x=rightmost(n,[H,H+1]+prefix);a=x[:];fees=[0,0,0];byrow=[]
                assert op.held(a,H) and op.held(a,H+1)
                for i,g in enumerate(direct):
                    assert op.held(a,2*g) and op.held(a,pg['ell']*g)
                    f=op.rawpass(a,g)
                    if i<len(prefix):assert not f[0] and a==x
                    if i%h==0:byrow.append(0)
                    byrow[-1]+=f[0];fees=[s+t for s,t in zip(fees,f)]
                row={'h':h,'t':t,'n':n,'held_prefix_rows':prefixrows,'fee':fees,'row_moves':byrow}
                rows.append(row);print(json.dumps(row),flush=True)
    Path(__file__).with_name('scratch-root-oct27-op-postrow-sources-lab.json').write_text(json.dumps({'rows':rows,'scope':'Each row is a separate fixed original input holding the entire stated prefix; no per-pass maxima are added.'},indent=2),encoding='utf8')


if __name__=='__main__':main()
