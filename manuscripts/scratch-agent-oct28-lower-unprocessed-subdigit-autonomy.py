"""Fresh physical-bijection, exact equivariance and carried-bank UA checks."""
from math import gcd
from random import Random
from collections import Counter
from pathlib import Path
import json


def layout(H,B):
    ds=[]; bs=[]; d=1
    while d<H: ds.append(d); bs.append(min(B,H//d)); d*=B
    return ds,bs


def complete(height,ids,g):
    H=len(height); D=gcd(H,g); L=H//D; T=L*g; out=[None]*H; tags=[None]*H; W=0
    for r in range(D):
        positions=[r+k*g for k in range(L)]
        z=[p+height[p%H] for p in positions]
        ident=[p+ids[p%H] for p in positions]
        q=[a//T for a in z]; pairs=[(a%T,ident[k]-T*q[k],k) for k,a in enumerate(z)]
        ordered=sorted(pairs); rank=[0]*L
        for k,(_,__,source) in enumerate(ordered): rank[source]=k
        K=sum(q)
        for k,a in enumerate(z):
            dest=r+g*(L*q[k]+rank[k]-K)
            assert out[dest%H] is None
            out[dest%H]=a-dest; tags[dest%H]=ident[k]-dest
            W+=sum(abs(q[j]-q[k]-(rank[j]<rank[k])) for j in range(k+1,L))
    return out,tags,W


def pi(H,B,M,c,l):
    ds,bs=layout(H,B); d=ds[l]; b=bs[l]; q=min(M,b); inv=pow(c,-1,H)
    delta=[]
    for i in range(H):
        u=(inv*i%H//d)%b
        delta.append(c*q*d if u<b-q else c*(q-b)*d)
    assert sum(delta)==0
    assert len({(i+delta[i])%H for i in range(H)})==H
    return [(i+delta[i])%H for i in range(H)],delta


def moment(v,perm,p): return sum(abs(v[perm[i]]-v[i])**p for i in range(len(v)))


def main():
    rng=Random(281037); totals=Counter(); examples=[]
    for H,B,M in [(16,4,2),(64,4,2),(64,8,4),(128,8,4),(256,16,4),(512,8,2)]:
        ds,bs=layout(H,B)
        for trial in range(8):
            c=rng.randrange(1,H,2)
            for l in range(len(ds)-1):
                perm,delta=pi(H,B,M,c,l)
                raw=[rng.randrange(-32*H,32*H+1) for _ in range(H)]; ids=[0]*H
                changed=[raw[perm[i]] for i in range(H)]
                for k in range(l+1,len(ds)):
                    # Arbitrary higher-frame odd unit; only divisibility is used.
                    unit=rng.randrange(1,H,2); g=H+(unit*ds[k])%H
                    assert g%(bs[l]*ds[l])==0
                    assert all(delta[(i+g)%H]==delta[i] for i in range(H))
                    assert all((i+g+delta[(i+g)%H])==(i+delta[i]+g) for i in range(H))
                    out,_,w=complete(raw,ids,g); alt,_,_=complete(changed,ids,g)
                    assert alt==[out[perm[i]] for i in range(H)]
                    for p in [1,2,3]:
                        assert moment(out,perm,p)<=moment(raw,perm,p)
                        totals['contractive_p_moments']+=1
                    totals.update(exact_action_equivariance=1,equivariance_values=H,actual_moves=w)
                totals['physical_blocked_bijections']+=1
            # Arbitrary nonlinear low-subdigit source, full actual row.
            qs=[min(M,b) for b in bs]; oldinv=pow(c,-1,H)
            table={}
            def source(i):
                key=tuple((oldinv*i%H//d)%q for d,q in zip(ds,qs))
                if key not in table: table[key]=rng.randrange(-16*H,16*H+1)
                return table[key]
            v=[source(i) for i in range(H)]; ids=[0]*H; newc=rng.randrange(1,H,2)
            for j in range(len(ds)-1,-1,-1):
                for l in range(j+1):
                    perm,delta=pi(H,B,M,c,l)
                    assert v==[v[p] for p in perm]
                    totals['unprocessed_nonlinear_invariances']+=H
                g=H+(newc*ds[j])%H; v,ids,w=complete(v,ids,g)
                totals.update(nonlinear_row_passes=1,nonlinear_row_moves=w)
            totals['nonlinear_complete_histories']+=1
    H=16; B=4; M=2
    v=[32*(i%2)*((i//4)%2) for i in range(H)]; ids=[0]*H
    explicit=[]; perm,_=pi(H,B,M,1,0)
    assert moment(v,perm,1)==0
    for g in [16,20,17]:
        v,ids,w=complete(v,ids,g)
        explicit.append(dict(gap=g,moves=w,height=v[:],blocked_bank=moment(v,perm,1)))
    assert [r['moves'] for r in explicit]==[0,4,4]
    assert v==[3,12,0,12,0,17,3,17,3,12,0,12,0,17,3,17]
    assert explicit[1]['blocked_bank']==0 and explicit[2]['blocked_bank']>0
    assert v[0]!=v[2]
    N=4096; raw=[i+32*(i%2)*((i//4)%2) for i in range(N)]
    ordered=sorted(raw); ranks={a:i for i,a in enumerate(ordered)}
    assert len(ranks)==N; x=[ranks[a] for a in raw]; finitepasses=[]
    for g in [16,20,17,1]:
        W=C=0
        for root in range(g,N):
            at=root; key=x[at]
            while at>=g:
                C+=1
                if x[at-g]<key: break
                x[at]=x[at-g]; at-=g; W+=1
            x[at]=key
        finitepasses.append(dict(gap=g,moves=W,comparisons=C,scans=N-g))
        if g==17:
            for i in range(512,N-512):
                assert ordered[x[i]]-i==v[i%H]
                totals['finite_nonclosure_bulk_checks']+=1
            assert ordered[x[2048]]-2048==3
            assert ordered[x[2050]]-2050==0
        totals.update(finite_nonclosure_moves=W,finite_nonclosure_comparisons=C,finite_nonclosure_scans=N-g)
    assert x==list(range(N))
    result=dict(scope='UA actual integer-line blocked digit bijections, true higher-runner affine-corrected equivariance, convex power-bank contraction and exact unprocessed old-subdigit invariance through whole nonlinear rows.',totals=dict(totals),exact_nonclosure=explicit,finite_nonclosure=dict(N=N,passes=finitepasses))
    Path('scratch-agent-oct28-lower-unprocessed-subdigit-autonomy-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals))))


if __name__=='__main__': main()
