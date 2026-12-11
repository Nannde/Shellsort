"""Paid intrinsic runner stocks on contiguous OP valuation blocks.

Every block starts at its REAL common macro endpoint. Stocks are purchased
again, explicitly, when frames change. Pure imports; no old audit writes.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from scratch_root_oct27_selective_fold_compilation import load, packet_price
from scratch_root_oct27_selective_op_price_probe import stock
from scratch_root_oct27_interleaved_geometric_acquisition import adjoin


def row_price(H, mods, w):
    h = H.bit_length()-1
    entries=[]; caps=[]; kernels=[]
    for g,_,_,_,kernel in mods:
        entries.append(w[:])
        # No ell cutoff is needed: a positive held 2g makes the holes
        # precisely an initial segment of the positive odd multiples.
        u=0
        while (2*u+1)*g < w[((2*u+1)*g)%H]: u+=1
        caps.append(u)
        actual=[]
        for z in kernel:
            if z < w[z%H]:
                actual.append(z); w=adjoin(w,z,H)
        kernels.append(actual)
    best=[F(0)]+[None]*h; paths=[[] for _ in range(h+1)]
    intervals=[]
    for end in range(1,h+1):
        e=1<<(h-end); M=H//e
        for start in range(end):
            local=[entries[start][e*r]//e for r in range(M)]
            assert all(entries[start][e*r]%e==0 for r in range(M))
            V=stock(local,M)
            gs=[mods[i][0]//e for i in range(start,end)]
            U=max(caps[start:end]); length=end-start
            b,cost=min(((b,2*packet_price(U,b,True)+V/(min(gs)*(1<<b))+2*length)
                        for b in range(2*h+9)),key=lambda z:z[1])
            choices=[(cost,'intrinsic_packets'),
                     (F(sum(caps[start:end])+2*length),'direct_holes'),
                     (F(3*sum(map(len,kernels[start:end]))),'pruned_kernels')]
            cost,method=min(choices)
            record={'start':start,'end':end,'frame':e,'variance':str(V),
                    'width_log2':b,'price':str(cost),'method':method,
                    'packet_price':str(choices[0][0])}
            intervals.append(record)
            if best[end] is None or best[start]+cost<best[end]:
                best[end]=best[start]+cost;paths[end]=paths[start]+[record]
    baseline=min(F(sum(caps)+2*h),F(3*sum(map(len,kernels))))
    assert best[h]<=baseline
    return w,{'price':str(best[h]),'baseline':str(baseline),
              'blocks':paths[h], 'caps':caps,'all_intervals':intervals}


def main():
    op=load('op','scratch-agent-oct27-global-build-odd-parent-geometric-package.py')
    results=[]
    for h,t in ((4,3),(6,3),(8,3),(10,3),(10,4),(12,4),(14,4)):
        H=1<<h;pg=op.construct(h,t);w=[r*(H+1) for r in range(H)];rows=[]
        for j in range(pg['J']):
            w,row=row_price(H,pg['modules'][j*h:(j+1)*h],w)
            rows.append(row)
        result={'h':h,'t':t,'rows':rows,
                'total_price':str(sum(F(r['price']) for r in rows)),
                'baseline':str(sum(F(r['baseline']) for r in rows))}
        results.append(result)
        print(json.dumps({k:v for k,v in result.items() if k!='rows'}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'scope':'Uniform certificate using paid entry stocks, not actual worst cost or asymptotic improvement.',
        'results':results},indent=2),encoding='utf8')


if __name__=='__main__':main()
