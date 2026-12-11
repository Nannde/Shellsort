"""Fresh signed weighted moments, true prefix closure and WF/MD history checks."""
from fractions import Fraction
from math import ceil
from heapq import heappush,heappop,heapify
from collections import Counter
from pathlib import Path
from random import Random
import json


def radices(H,B):
    bs=[]; d=1
    while d<H: bs.append(min(B,H//d)); d*=B
    return bs


def digits(u,H,B): return [(u//B**j)%b for j,b in enumerate(radices(H,B))]


def weighted(u,H,B,M,gamma):
    return sum(g*(d%M) for g,d in zip(gamma,digits(u%H,H,B)))


def closure(v,gaps):
    H=len(v); y=v[:]; heap=[(a,i) for i,a in enumerate(y)]; heapify(heap)
    while heap:
        a,i=heappop(heap)
        if a!=y[i]: continue
        for g in gaps:
            source=(i-g)%H; candidate=a+g
            if candidate<y[source]: y[source]=candidate; heappush(heap,(candidate,source))
    assert all(y[i]<=v[i] for i in range(H))
    assert all(y[i]<=g+y[(i+g)%H] for i in range(H) for g in gaps)
    return y


def periodic_pass(v,ids,g):
    H=len(v); D=max(abs(a-i) for i,a in enumerate(v)); out=[None]*H; tags=[None]*H; W=0
    def key(i): return v[i%H]+H*(i//H),ids[i%H]+H*(i//H)
    for i,a in enumerate(v):
        current=(a,ids[i]); right=left=0
        for ell in range(1,int(2*D//g)+2):
            right+=current>key(i+ell*g); left+=key(i-ell*g)>current
        dest=i+g*(right-left); assert out[dest%H] is None
        out[dest%H]=a-H*(dest//H); tags[dest%H]=ids[i]-H*(dest//H); W+=right
    return out,tags,W


def moment_checks(totals):
    rng=Random(281034)
    for H,B,M in [(32,8,2),(64,8,4),(128,8,4),(64,16,4),(256,16,4)]:
        gamma=[rng.randrange(0,4*H+1) if b==B else 0 for b in radices(H,B)]
        F=[weighted(u,H,B,M,gamma) for u in range(H)]
        for beta in rng.sample(list(range(H)),min(48,H)):
            w=sum(x>0 for x in digits(beta,H,B))
            for sign in [-1,1]:
                for z in [2,3]:
                    if z>=B: continue
                    moment=sum((Fraction(z)**ceil(Fraction(F[(u+sign*beta)%H]-F[u],4*H*M)) for u in range(H)),Fraction())/H
                    bound=z*Fraction(z*z*(B-1),B-z)**w
                    assert moment<=bound
                    totals['exact_signed_weighted_moments']+=1
        for _ in range(160):
            pos=rng.randrange(H); neg=rng.randrange(H); z=2
            w=sum(x>0 for x in digits(pos,H,B))+sum(x>0 for x in digits(neg,H,B))
            moment=sum((Fraction(z)**ceil(Fraction(F[(u+pos-neg)%H]-F[u],4*H*M)) for u in range(H)),Fraction())/H
            assert moment<=B*(B*B)**w
            totals['combined_signed_shift_moments']+=1


def prefix(H,B,R,rho,depth,c_top):
    anchors=[H*R**k for k in range(depth,-1,-1)]; cs=[c_top%anchors[0]]
    for anchor in anchors[1:]: cs.append(cs[-1]*pow(rho-B,-1,anchor)%anchor)
    gaps=[]
    for anchor,c in zip(anchors[:-1],cs[:-1]):
        gaps.append(anchor); d=1
        while d<anchor: gaps.append(anchor+(c*d)%anchor); d*=B
    return gaps,cs[-1]


def history(H,B,R,M,rho,depth,c_top,totals):
    gaps,c=prefix(H,B,R,rho,depth,c_top); inv=pow(c,-1,H); bs=radices(H,B)
    gs=[H+(c*B**j)%H for j in range(len(bs))]
    beta=[H//4 if b==B else 0 for b in bs]
    gamma=[2*g-be if be else 0 for g,be in zip(gs,beta)]
    base=[i-weighted(inv*i%H,H,B,M,gamma) for i in range(H)]
    heights=[base[i]-i for i in range(H)]; patched_height=closure(heights,gaps+[H])
    patched=[i+patched_height[i] for i in range(H)]
    E=sum(base[i]-patched[i] for i in range(H)); ids=list(range(H)); pids=ids[:]
    totalbase=totalpatch=0; rows=[]; C=0
    for j in range(len(bs)-1,-1,-1):
        g=gs[j]; expected=H*(M-1)//2 if gamma[j] else 0
        base,ids,w=periodic_pass(base,ids,g)
        patched,pids,pw=periodic_pass(patched,pids,g)
        assert w==expected
        assert all(patched[i]<=base[i] for i in range(H))
        assert sum(base[i]-patched[i] for i in range(H))==E
        if gamma[j]:
            C+=(g-gamma[j])*(M-1); gamma[j]=beta[j]
        assert base==[i+C-weighted(inv*i%H,H,B,M,gamma) for i in range(H)]
        totalbase+=w; totalpatch+=pw
        rows.append(dict(gap=g,baseline_moves=w,patched_moves=pw,conserved_mass=E))
        totals.update(real_periodic_passes=1,baseline_moves=w,patched_moves=pw,ordered_coupling_values=H)
    totals.update(prefix_histories=1,prefix_patch_phases=sum(heights[i]!=patched_height[i] for i in range(H)),prefix_patch_mass=E)
    return dict(H=H,B=B,R=R,M=M,rho=rho,depth=depth,c_current=c,patch_mass=E,row=rows)


def main():
    totals=Counter(); moment_checks(totals); rows=[]
    for case in [(64,8,2,2,7,3,1),(512,8,2,2,7,3,3),(256,16,4,4,15,3,1),(1024,32,4,4,31,3,7)]:
        rows.append(history(*case,totals))
    for t in range(16,65):
        B=1<<t; m=16*B**4; q=Fraction(2**64,B**30)
        assert 4*m*q<=1
        assert 32*B*m*m*q<Fraction(1,1024)
        for k in [1,2,3,4,8,16,32,64]: assert 1024**(k-1)>=k
        totals['exact_production_mass_parameters']+=1
    result=dict(scope='WP exact signed weighted and combined-shift moments; genuine full prior positive-cost closure; coupled same-original row histories with WF baseline endpoint and MD conserved defect; symbolic large-production thresholds.',totals=dict(totals),histories=rows)
    Path('scratch-agent-oct28-lower-exact-wave-prefix-patch-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals),history_cases=len(rows))))


if __name__=='__main__': main()
