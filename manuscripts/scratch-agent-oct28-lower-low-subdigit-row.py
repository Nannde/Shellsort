"""Fresh weighted-carry and exact named-key whole-row checks of SD."""
from collections import Counter
from pathlib import Path
from fractions import Fraction
from math import ceil
from random import Random
import json
import numpy as np


def radices(H,B):
    bs=[]; d=1
    while d<H: bs.append(min(B,H//d)); d*=B
    return bs


def digits(u,H,B): return [(u//B**j)%b for j,b in enumerate(radices(H,B))]


def low_sum(u,H,B,M): return sum(x%M for x in digits(u%H,H,B))


def zero_carries(u,beta,H,B):
    carry=count=0; bs=radices(H,B)
    for j,(first,second,b) in enumerate(zip(digits(u,H,B),digits(beta,H,B),bs)):
        carry=(first+second+carry)//b
        if j<len(bs)-1 and second==0 and carry: count+=1
    return count


def moment_checks(totals):
    rng=Random(281033)
    for H,B,M in [(16,4,2),(64,4,4),(32,8,2),(64,8,4),(128,8,4),(256,16,4)]:
        for beta in range(H):
            w=sum(x>0 for x in digits(beta,H,B))
            for z in [2,3]:
                if z>=B: continue
                moment=Fraction(0)
                for u in range(H):
                    loss=low_sum(u,H,B,M)-low_sum(u+beta,H,B,M)
                    C0=zero_carries(u,beta,H,B)
                    assert loss<=M*(2*w+C0+1)
                    moment+=Fraction(z)**ceil(Fraction(loss,M))
                    totals['weighted_loss_checks']+=1
                moment/=H
                bound=z*(Fraction(z*z*(B-1),B-z)**w)
                assert moment<=bound
                totals['exact_weighted_carry_moments']+=1
        for _ in range(3000):
            u=rng.randrange(H); beta=rng.randrange(H)
            w=sum(x>0 for x in digits(beta,H,B))
            assert low_sum(u,H,B,M)-low_sum(u-beta,H,B,M)<=M*w
            totals['negative_shift_digit_support_checks']+=1


def periodic_pass(v,ids,g,H):
    D=int(np.max(np.abs(v-np.arange(H,dtype=np.int64))))
    at=np.arange(H,dtype=np.int64); right=np.zeros(H,dtype=np.int64); left=right.copy()
    for ell in range(1,2*D//g+2):
        pos=at+ell*g; q=pos//H; r=pos%H
        rv=v[r]+H*q; ri=ids[r]+H*q
        right+=(v>rv)|((v==rv)&(ids>ri))
        pos=at-ell*g; q=pos//H; r=pos%H
        lv=v[r]+H*q; li=ids[r]+H*q
        left+=(lv>v)|((lv==v)&(li>ids))
    dest=at+g*(right-left)
    assert len(np.unique(dest%H))==H
    out=np.empty(H,dtype=np.int64); tag=out.copy()
    out[dest%H]=v-H*(dest//H); tag[dest%H]=ids-H*(dest//H)
    return out,tag,int(right.sum())


def whole_row(H,B,R,M,rho,c,totals,formal):
    bs=radices(H,B); m=len(bs); a=R*H//4; inv=pow(c,-1,H)
    at=np.arange(H,dtype=np.int64); u=(inv*at)%H
    v=at.copy()
    for j,b in enumerate(bs): v+=a*((u//B**j)%b%M)
    ids=at.copy(); oldc=(rho-B)*c%(R*H)
    original=v.copy(); rows=[]; W=0
    ds=[B**j for j in range(m)]
    for d in ds:
        g=R*H+(oldc*d)%(R*H); pos=at+g
        assert np.all(v[pos%H]+H*(pos//H)>v)
        totals['last_table_phase_orders']+=H
    L=R*M//64
    for j in range(m-1,-1,-1):
        g=H+(c*B**j)%H
        # All lower complete digit functions remain literally additive at this real entry.
        height=v-at
        rem=height.copy()
        for l in range(j+1): rem-=a*((u//B**l)%bs[l]%M)
        higher=u//B**(j+1)
        order=np.argsort(higher,kind='stable'); sorted_h=higher[order]; sorted_rem=rem[order]
        assert np.all((sorted_h[1:]!=sorted_h[:-1])|(sorted_rem[1:]==sorted_rem[:-1]))
        totals['actual_lower_function_preservation_checks']+=H
        selected=0
        if bs[j]==B and M>=4:
            current=(u//B**j)%B
            good=(current%M>=3*M//4)&(current<B-L)
            ells=[ell for ell in range(1,L) if M//4<=ell%M<M//2]
            for ell in ells:
                pos=at+ell*g
                margins=v-(v[pos%H]+H*(pos//H))
                assert np.all(margins[good]>=a*M//8)
                selected+=int(good.sum())
                totals['robust_selected_entry_inversions']+=int(good.sum())
            if formal:
                assert len(ells)==L//4 and selected>=H*L//32
        v,ids,w=periodic_pass(v,ids,g,H); W+=w
        assert w>=selected
        rows.append(dict(gap=g,moves=w,selected=selected))
    totals.update(periodic_histories=1,periodic_passes=m,periodic_moves=W)
    return dict(H=H,B=B,R=R,M=M,rho=rho,c=c,formal_parameters=formal,moves=W,rows=rows)


def main():
    totals=Counter(); moment_checks(totals); rows=[]
    # The first two cases satisfy the theorem's exact M=R/64 choice; with a full top
    # digit SD3 also supplies that top pass even when m=1.
    for params in [(1024,1024,256,4,1023,73,True),(2048,2048,512,8,2047,31,True),
                   (65536,256,64,4,255,73,False),(32768,256,64,4,255,37,False)]:
        rows.append(whole_row(*params[:-1],totals,params[-1]))
    for t in range(10,65):
        B=1<<t
        for rlog in range(8,min(t-1,17)):
            R=1<<rlog; M=R//64; L=M*M
            if 2*L>B: continue
            m=16*B**4; q=Fraction(4,B**126)
            assert q<=Fraction(1,2) and 4*m*q<=1
            assert 4096*B*m*m*q<=1
            for k in [3,5,7,9,17,33]: assert R**(k-1)>=k*M//4
            totals['symbolic_subdigit_mass_thresholds']+=1
    result=dict(scope='SD exact weighted carry moments, signed-shift support bounds, old-table orders, actual whole-row lower-function preservation and robust entry inversions. Formal-parameter one-digit cases plus wider two-digit component checks are distinguished.',totals=dict(totals),periodic_histories=rows)
    Path('scratch-agent-oct28-lower-low-subdigit-row-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals),periodic_cases=len(rows))))


if __name__=='__main__': main()
