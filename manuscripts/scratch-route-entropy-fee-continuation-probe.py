"""Unregistered same-input periodic neutral-pass and spatial-window diagnostics.

Exact integer affine states and entropy histograms; floating logarithms only
calibrate positive losses. This is not an ordinary all-input fee theorem.
"""
from collections import Counter
from math import log
import scratch_root_periodic_entropy_fee as P


def gaps(q):
    c=q*(q-1)
    out=set()
    p=1
    while p<c:
        g=p
        while g<c:
            if g>=q and g//q<g%q: out.add(g)
            g*=3
        p*=2
    return sorted(out,reverse=True)


def rank_chips(v):
    q=len(v);a=[(-x+q-1)//q for x in v];pos=[0]*q
    for r,x in enumerate(v):pos[x%q]=r
    out=[]
    for u in range(q):
        z=(2+a[-1]-a[0],)+tuple(1+a[r-1]-a[r] for r in range(1,q))
        assert min(z)>=0 and sum(z)==q+1
        out.append(z);a[pos[u]]+=1
    return out


def histogram(v,h=1):
    q=len(v);out=Counter()
    for z in rank_chips(v):
        for r in range(q):out[sum(z[(r-j)%q] for j in range(h))]+=1
    return out


def window_bank(v,h=1):
    q=len(v)
    return sum(n*(x/h)*log(x/h) for x,n in histogram(v,h).items() if x)/(q*q)


def integrated_quadratic_bank(v):
    """Per-key bank; a spatial-window second moment with O(1) capacity."""
    import numpy as np
    q=len(v);z=np.array(rank_chips(v),dtype=np.int64)
    doubled=np.tile(z,(1,2))
    pref=np.concatenate((np.zeros((q,1),dtype=np.int64),np.cumsum(doubled,axis=1)),axis=1)
    total=0.0
    for h in range(1,q):
        mass=pref[:,q:q+q]-pref[:,q-h:q+q-h]
        total+=float((mass*mass).sum())/h
    return total/(q*q*q*(q+1))


def neutral_witness(q=32):
    v=tuple(-(q-1)*r for r in range(q))
    for g in gaps(q):
        out,w=P.matching_pass(v,g)
        same=histogram(v)==histogram(out)
        if w and same:
            assert P.held(v,q) and P.held(v,q+1)
            assert P.held(v,2*g) and P.held(v,3*g)
            print(dict(q=q,g=g,W_per_period=w,before=v,after=out,
                       exact_entropy_histogram=sorted(histogram(v).items()),
                       rankwise_histograms_equal=all(Counter(a)==Counter(b) for a,b in zip(rank_chips(v),rank_chips(out))),
                       held=[q,q+1,2*g,3*g]),flush=True)
            print('window_losses',[(h,window_bank(v,h)-window_bank(out,h)) for h in range(1,q)],flush=True)
            return v,out,g
        v=out


def ordinary_restriction(v,n):
    q=len(v)
    values=[v[r%q]+q*(r//q) for r in range(n)]
    rank={value:r for r,value in enumerate(sorted(values))}
    return tuple(rank[value] for value in values)


def ordinary_probe(v,g,lengths=(128,512,2048,8192,32768)):
    from scratch_root_quadratic_entropy_fee_probe import chip_bank
    from scratch_root_rank_window_entropy import statistics,actual_pass,held
    q=len(v)
    for n in lengths:
        x=ordinary_restriction(v,n)
        assert all(held(x,h) for h in (q,q+1,2*g,3*g))
        y,w=actual_pass(x,g)
        db=chip_bank(x,q)-chip_bank(y,q)
        dp=statistics(x,q)['entropy']-statistics(y,q)['entropy']
        print(dict(ordinary_n=n,q=q,g=g,W=w,spatial_loss=db,
                   rankwindow_loss=dp,square_ratio=w*w/(n*(db+dp))),flush=True)


def triangular_probe(q):
    # Actual affine permutation; raw spatial chips are two constant blocks 0,2.
    z=[0]*(q//2)+[2]*(q//2);a=[0]
    for r in range(1,q):a.append(a[-1]+1-z[r])
    v=tuple(r-q*a[r] for r in range(q))
    for t in range(max(1,q//4-3),q//4+4):
        g=t*q+q//2
        if not (P.held(v,2*g) and P.held(v,3*g)):continue
        out,w=P.matching_pass(v,g)
        db=window_bank(v)-window_bank(out)
        dq=integrated_quadratic_bank(v)-integrated_quadratic_bank(out)
        print(dict(triangular_q=q,t=t,g=g,fee=w/q,bankdrop=db,
                   quadratic_drop=dq,quadratic_ratio=(w/q)**2/dq if dq>1e-15 else 'inf',
                   exact_neutral=histogram(v)==histogram(out),
                   ratio=(w/q)**2/db if db>1e-12 else 'inf'),flush=True)


def isolated_column_probe(q,B):
    H=q//2;d=(3**(B+1)-1)//2
    if d%2==0:d+=1
    A=(d+1)//2
    assert A<H
    a=[0]*H+[min(r+1,A) for r in range(H)]
    v=tuple(r-q*a[r] for r in range(q))
    assert P.held(v,q) and P.held(v,q+1)
    rows=[];rho=0.0;square=0.0
    for b in range(B,0,-1):
        g=H*3**b
        out,W=P.matching_pass(v,g)
        rho+=W/q;square+=(W/q)**2;rows.append((b,g,W))
        assert P.held(out,q+1)
        v=out
    print(dict(isolated_top_column_q=q,B=B,A=A,
               plateau_fraction=(H-A)/H,passes=rows,rho=rho,square=square,
               scope='actual isolated top-column word, not full smooth prefix'),flush=True)

    # The SAME original source, now with every actual preceding smooth pass.
    v=tuple(r-q*a[r] for r in range(q));whole=top_square=top_rho=0.0
    top_rows=[]
    for g in gaps(q):
        out,W=P.matching_pass(v,g);v=out;whole+=(W/q)**2
        odd=g;val=0
        while odd%2==0:odd//=2;val+=1
        if val==q.bit_length()-2:
            top_square+=(W/q)**2;top_rho+=W/q
            if W:top_rows.append((g,W))
    print(dict(full_smooth_same_input_q=q,B=B,top_column_rho=top_rho,
               top_column_square=top_square,whole_square=whole,
               active_top_column=top_rows),flush=True)


if __name__=='__main__':
    import sys
    q=int(sys.argv[1]) if len(sys.argv)>1 else 32
    if '--column' in sys.argv:isolated_column_probe(q,int(sys.argv[-1]))
    elif '--triangular' in sys.argv: triangular_probe(q)
    else:
        v,out,g=neutral_witness(q)
        if '--ordinary' in sys.argv: ordinary_probe(v,g)
