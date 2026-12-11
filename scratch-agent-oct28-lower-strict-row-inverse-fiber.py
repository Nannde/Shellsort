"""Fresh exact commuting physical inverse row fibers with arbitrary endpoints."""
from itertools import product
from random import Random
from math import gcd
from collections import Counter
from pathlib import Path
import json


def layout(H,B):
    ds=[]; bs=[]; d=1
    while d<H: ds.append(d); bs.append(min(B,H//d)); d*=B
    return ds,bs


def fullpass(v,ids,g):
    H=len(v); e=gcd(H,g); L=H//e; T=L*g; out=[None]*H; tags=[None]*H; W=0
    for root in range(e):
        pos=[root+k*g for k in range(L)]
        z=[v[i%H]+H*(i//H) for i in pos]; ident=[ids[i%H]+H*(i//H) for i in pos]
        q=[a//T for a in z]; pairs=[(a%T,ident[k]-T*q[k],k) for k,a in enumerate(z)]
        rank=[None]*L
        for k,(_,__,source) in enumerate(sorted(pairs)): rank[source]=k
        K=sum(q)
        for k,a in enumerate(z):
            dest=root+g*(L*q[k]+rank[k]-K)
            assert out[dest%H] is None
            out[dest%H]=a-H*(dest//H); tags[dest%H]=ident[k]-H*(dest//H)
            W+=sum(abs(q[j]-q[k]-(rank[j]<rank[k])) for j in range(k+1,L))
    return out,tags,W


def permutation(H,B,M,c,selected):
    ds,bs=layout(H,B); inv=pow(c,-1,H); gs=[H+(c*d)%H for d in ds]
    def pi(i,j):
        z=(inv*i%H//ds[j])%bs[j]%M
        return i+gs[j]*(M-1-2*z)
    for j in selected:
        assert bs[j]==B
        assert all(pi(pi(i,j),j)==i for i in range(H))
        for k in selected:
            assert all(pi(pi(i,j),k)==pi(pi(i,k),j) for i in range(H))
    mapping=[i+sum(gs[j]*(M-1-2*((inv*i%H//ds[j])%bs[j]%M)) for j in selected) for i in range(H)]
    assert len({i%H for i in mapping})==H
    assert sum(mapping)==H*(H-1)//2
    return gs,mapping


def source_from_endpoint(Y,mapping):
    H=len(Y)
    return [Y[i%H]+H*(i//H) for i in mapping]


def fixed_end_permutation(H,B,M,c,selected):
    ds,bs=layout(H,B); inv=pow(c,-1,H); gs=[H+(c*d)%H for d in ds]
    def p(z): return z if z in [0,M-1] else M-1-z
    def tau(u): return sum(gs[j]*(p((u//ds[j])%bs[j]%M)-(u//ds[j])%bs[j]%M) for j in selected)
    mapping=[i+tau(inv*i%H) for i in range(H)]
    assert len({i%H for i in mapping})==H
    assert sum(mapping)==H*(H-1)//2
    for j in selected:
        assert bs[j]==B
    return gs,mapping,tau


def fixed_end_audit(totals,rng):
    cases=[]
    for H,B,M,R,rho in [(16,4,4,1024,3),(64,8,4,1024,7),(128,8,4,1024,7),(256,16,4,1024,15)]:
        ds,bs=layout(H,B); chosen=[j for j,b in enumerate(bs) if b==B]
        depth=4; topanchor=R**depth*H; ctop=rng.randrange(1,topanchor,2)
        anchors=[R**k*H for k in range(depth,-1,-1)]; cs=[ctop]
        for anchor in anchors[1:]: cs.append(cs[-1]*pow(rho-B,-1,anchor)%anchor)
        c=cs[-1]; inv=pow(c,-1,H)
        gs,mapping,tau=fixed_end_permutation(H,B,M,c,chosen)
        Y=rng.sample(range(H),H); X=source_from_endpoint(Y,mapping)
        for k,(anchor,oldc) in enumerate(zip(anchors[:-1],cs[:-1])):
            d=1
            while d<anchor:
                g=anchor+(oldc*d)%anchor
                for i in range(H):
                    displacement=g+tau(inv*(i+g)%H)-tau(inv*i%H)
                    assert 32*displacement>=31*g and displacement>=H
                    assert X[(i+g)%H]+H*((i+g)//H)>X[i]
                    totals['exact_fullprefix_held_phase_pairs']+=1
                d*=B
        for ell,d in enumerate(ds):
            for digit in range(1,bs[ell]):
                for u in range(H):
                    assert abs(tau((u+digit*d)%H)-tau(u))<=8*H*M
                    assert abs(tau((u-digit*d)%H)-tau(u))<=8*H*M
                    totals['single_digit_carry_stop_bounds']+=2
        v=X[:]; ids=list(range(H)); W=0
        invp=(M-2)*(M-3)//2
        for j in [-1]+list(range(len(ds)-1,-1,-1)):
            g=H if j==-1 else gs[j]
            v,ids,w=fullpass(v,ids,g)
            assert w==(H*invp//M if j in chosen else 0)
            W+=w; totals['fixed_endpoint_real_passes']+=1
        assert v==Y
        totals.update(fixed_endpoint_fibers=1,fixed_endpoint_moves=W)
        cases.append(dict(H=H,B=B,M=M,R=R,rho=rho,c=c,selected=chosen,moves=W))
    # P8-compatible numerical parent parameters, with a true arbitrary endpoint
    # and one full digit. Use the all-inversion-partner operator only on its
    # bounded M-block source, so no giant old modulus is materialized.
    H=B=4096; R=1024; M=4; rho=4095; c=73
    Y=list(range(H)); Y[1],Y[2]=Y[2],Y[1]
    gs,mapping,tau=fixed_end_permutation(H,B,M,c,[0]); X=source_from_endpoint(Y,mapping)
    v,ids,w=fullpass(X,list(range(H)),gs[0])
    assert v==Y and w==H//4
    totals.update(p8_parameter_endpoint_checks=H,fixed_endpoint_moves=w,fixed_endpoint_real_passes=1)
    # Exact huge-exponent phase arithmetic exercises long carry strings without
    # allocating a period-sized array or extrapolating from small phases.
    for B,m,R,M,rho in [(8,64,1024,4,7),(4096,12,1024,4,4095),(16,96,2048,8,15)]:
        H=B**m; ds=[B**j for j in range(m)]; c=3
        gs=[H+(c*d)%H for d in ds]
        def p(z): return z if z in [0,M-1] else M-1-z
        def tau(u): return sum(gs[j]*(p((u//d)%B%M)-(u//d)%B%M) for j,d in enumerate(ds))
        for ell in [0,1,m//2,m-1]:
            d=ds[ell]
            for digit in [1,B//2,B-1]:
                for u in [0,H-1,H-d,H-d*digit,(B**min(m,ell+12)-1)%H,rng.randrange(H)]:
                    for sign in [-1,1]:
                        assert abs(tau((u+sign*digit*d)%H)-tau(u))<=8*H*M
                        totals['encoded_long_carry_bounds']+=1
        for k in [1,2,3,4,8,16]:
            alpha=(rho-B)**k
            for d in ds[::max(1,m//8)]:
                for u in [0,H-1,(-alpha*d)%H,rng.randrange(H)]:
                    assert abs(tau((u+alpha*d)%H)-tau(u))<=8*H*M*k
                    totals['encoded_depth_displacement_bounds']+=1
    for H,B,M,R,rho in [(64,8,4,16,7),(256,16,4,16,15),(4096,64,4,16,63)]:
        c=3; ds,bs=layout(H,B); selected=[j for j,b in enumerate(bs) if b==B]
        gs,mapping,tau=fixed_end_permutation(H,B,M,c,selected)
        assert R>=16*(M-3)
        for k in [1,2,3,4]:
            alpha=(rho-B)**k
            for d in ds:
                for phase in range(H):
                    change=tau((phase+alpha*d)%H)-tau(phase)
                    assert abs(change)<=8*H*(M-3)*k
                    assert R**k*H+change>=H
                    totals['sharp_guard_phase_displacements']+=1
        Y=list(range(H)); Y[1],Y[2]=Y[2],Y[1]
        X=source_from_endpoint(Y,mapping); ids=list(range(H)); W=0
        for j in [-1]+list(range(len(ds)-1,-1,-1)):
            g=H if j==-1 else gs[j]
            X,ids,w=fullpass(X,ids,g); W+=w
        assert X==Y and W==H*len(selected)*(M-2)*(M-3)//(2*M)
        totals.update(sharp_guard_fibers=1,sharp_guard_moves=W)
    return cases


def fixed_finite(totals):
    H=64; B=8; M=4; R=1024; rho=7; N=262144; c=3
    ds,bs=layout(H,B); selected=[j for j,b in enumerate(bs) if b==B]
    gs,mapping,tau=fixed_end_permutation(H,B,M,c,selected)
    Y=list(range(H)); Y[1],Y[2]=Y[2],Y[1]
    X=source_from_endpoint(Y,mapping)
    original=[X[i%H]+H*(i//H) for i in range(N)]
    ordered=sorted(original); ranks={v:i for i,v in enumerate(ordered)}
    assert len(ranks)==N; x=[ranks[a] for a in original]
    cold=(rho-B)*c%(R*H)
    old=[R*H]+table_values(R*H,B,cold)
    records=[]
    for g in old+[H]+gs[::-1]+[1]:
        W=C=0
        for root in range(g,N):
            at=root; key=x[at]
            while at>=g:
                C+=1
                if x[at-g]<key: break
                x[at]=x[at-g]; at-=g; W+=1
            x[at]=key
        if g in old: assert W==0
        if g==gs[0]:
            left=32768; right=N-32768
            for i in range(left,right):
                assert ordered[x[i]]==Y[i%H]+H*(i//H)
                totals['fixed_finite_endpoint_checks']+=1
            rawout=[ordered[v] for v in x]
            assert max(rawout[:left])<left
            assert min(rawout[right:])>=right
            assert all(set(rawout[a:a+H])==set(range(a,a+H)) for a in range(left,right,H))
            totals['fixed_finite_global_rank_separated_blocks']+=(right-left)//H
        records.append(dict(gap=g,moves=W,comparisons=C,scans=max(0,N-g)))
        totals.update(fixed_finite_moves=W,fixed_finite_comparisons=C,fixed_finite_scans=max(0,N-g))
    assert x==list(range(N))
    return dict(N=N,H=H,B=B,M=M,R=R,rho=rho,c=c,passes=records)


def table_values(H,B,c):
    ds,_,_=table_for_finite(H,B,c)
    return [H+(c*d)%H for d in ds]


def table_for_finite(H,B,c):
    ds,bs=layout(H,B)
    return ds,bs,[H+(c*d)%H for d in ds]


def arbitrary_unit_rows(totals,rng):
    rows=[]
    for H,B,M in [(16,4,4),(64,4,4),(128,8,4),(256,16,4)]:
        ds,bs=layout(H,B); full=[j for j,b in enumerate(bs) if b==B]
        for trial in range(8):
            c=rng.randrange(1,H,2); inv=pow(c,-1,H)
            gs=[rng.choice([g for g in range(H,2*H) if g%d==0 and (g//d)%2]) for d in ds]
            permutations={}; oddunits={}; fees={}
            for j in full:
                unit=((inv*gs[j])%H//ds[j])%M; ui=pow(unit,-1,M)
                fixed={0,(-ui)%M}; remaining=[z for z in range(M) if z not in fixed]
                p=list(range(M))
                for a,b in zip(remaining,remaining[::-1]): p[a]=b
                permutations[j]=p; oddunits[j]=ui
                fees[j]=sum(p[a]>p[b] for a in range(M) for b in range(a+1,M))
                assert fees[j]>=(M-2)*(M-3)//2
            def delta(i,j):
                z=(oddunits[j]*(inv*i%H//ds[j]))%M
                return gs[j]*(permutations[j][z]-z)
            mapping=[]
            for i in range(H):
                position=i
                for j in full[::-1]: position+=delta(position,j)
                assert position==i+sum(delta(i,j) for j in full)
                mapping.append(position)
            assert len({i%H for i in mapping})==H
            tau=lambda u:sum(delta(c*u%H,j) for j in full)
            for j,d in enumerate(ds):
                for digit in [1,bs[j]-1]:
                    for u in range(H):
                        assert abs(tau((u+digit*d)%H)-tau(u))<=8*H*M
                        totals['arbitrary_unit_digit_bounds']+=1
            Y=rng.sample(range(H),H); X=source_from_endpoint(Y,mapping); ids=list(range(H)); W=0
            for j in [-1]+list(range(len(ds)-1,-1,-1)):
                g=H if j==-1 else gs[j]
                X,ids,w=fullpass(X,ids,g)
                assert w==(H*fees[j]//M if j in full else 0)
                W+=w
            assert X==Y
            totals.update(arbitrary_unit_row_fibers=1,arbitrary_unit_endpoint_values=H,arbitrary_unit_moves=W)
            rows.append(dict(H=H,B=B,M=M,reference_unit=c,gaps=gs,permutations=permutations,moves=W))
    return rows


def main():
    rng=Random(281043); totals=Counter(); rows=[]
    for H,B,M in [(16,4,2),(64,4,2),(64,8,4),(128,8,4),(256,16,4)]:
        ds,bs=layout(H,B); full=[j for j,b in enumerate(bs) if b==B]
        for trial in range(12):
            c=rng.randrange(1,H,2); selected=[j for j in full if rng.randrange(2)]
            if not selected: selected=[full[0]]
            gs,mapping=permutation(H,B,M,c,selected)
            # Arbitrary rank-separated block endpoint, and an arbitrary nontrivial
            # current-table image from a genuine prior execution.
            if trial%2:
                Y=rng.sample(range(H),H)
            else:
                Y=[i+H*rng.randrange(-3,4) for i in range(H)]; ids=list(range(H))
                for g in [H]+gs[::-1]: Y,ids,_=fullpass(Y,ids,g)
            assert len({y%H for y in Y})==H
            for g in [H]+gs:
                assert all(Y[i]<Y[(i+g)%H]+H*((i+g)//H) for i in range(H))
            X=source_from_endpoint(Y,mapping); v=X[:]; ids=list(range(H)); W=0
            for j in [-1]+list(range(len(ds)-1,-1,-1)):
                g=H if j==-1 else gs[j]
                v,ids,w=fullpass(v,ids,g)
                assert w==(H*(M-1)//2 if j in selected else 0)
                W+=w; totals['real_periodic_passes']+=1
            assert v==Y and W==H*len(selected)*(M-1)//2
            totals.update(endpoint_fibers=1,endpoint_values=H,actual_moves=W)
            if trial<2: rows.append(dict(H=H,B=B,M=M,c=c,selected=selected,moves=W))
    H=16; B=4; M=2; c=3; selected=[0,1]
    gs,mapping=permutation(H,B,M,c,selected); Y=[15-i for i in range(H)]
    X=source_from_endpoint(Y,mapping); N=8192
    original=[X[i%H]+H*(i//H) for i in range(N)]; sortedraw=sorted(original); rank={v:i for i,v in enumerate(sortedraw)}
    assert len(rank)==N; x=[rank[a] for a in original]; finite=[]
    for g in [H]+gs[::-1]+[1]:
        W=C=0
        for root in range(g,N):
            at=root; key=x[at]
            while at>=g:
                C+=1
                if x[at-g]<key: break
                x[at]=x[at-g]; at-=g; W+=1
            x[at]=key
        finite.append(dict(gap=g,moves=W,comparisons=C,scans=N-g))
        if g==gs[0]:
            for i in range(1024,N-1024):
                assert sortedraw[x[i]]==Y[i%H]+H*(i//H)
                totals['finite_endpoint_bulk_checks']+=1
        totals.update(finite_moves=W,finite_comparisons=C,finite_scans=N-g)
    assert x==list(range(N))
    fixed_cases=fixed_end_audit(totals,rng)
    fixed_original=fixed_finite(totals)
    arbitrary_rows=arbitrary_unit_rows(totals,rng)
    result=dict(scope='RF arbitrary current-table-held affine-periodic endpoints, exact physical commuting blocked inverse permutations, all actual row fees and a finite once-ranked boundary-aware realization with real final1. RF5 endpoint-fixed block inverses additionally retain the exact full old rotating prefix; RF6 permits arbitrary current units with an explicitly ordered composition.',totals=dict(totals),fiber_examples=rows,finite_example=dict(N=N,passes=finite),fixed_endpoint_prefix_cases=fixed_cases,fixed_endpoint_finite_original=fixed_original,arbitrary_unit_row_examples=arbitrary_rows)
    Path('scratch-agent-oct28-lower-strict-row-inverse-fiber-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals),examples=len(rows))))


if __name__=='__main__': main()
