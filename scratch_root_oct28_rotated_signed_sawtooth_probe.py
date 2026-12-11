"""Exact fresh same-source rotated row probe; no rate inferred from table."""
from pathlib import Path
from math import gcd
import json


def ds_for(H,B):
    ds=[]
    d=1
    while d<H:
        ds.append(d); d*=B
    return ds


def digit_sum(u,H,B):
    out=0
    for d in ds_for(H,B):
        out+=(u//d)%min(B,H//d)
    return out


def field(H,B,R,cold):
    rho=2*R+3
    assert rho<B
    c=cold*pow(rho-B,-1,H)%H
    inv=pow(c,-1,H)
    maxsum=sum(min(B,H//d)-1 for d in ds_for(H,B))
    K=maxsum+1
    A=(R*H*K-1)//(B-rho)
    while gcd(A,K)!=1:
        A-=1
    assert A*(B-rho)<R*H*K
    v=[A*digit_sum(inv*i%H,H,B) for i in range(H)]
    return K,A,c,v


def held(v,K,g):
    H=len(v)
    return all(K*g+v[(i+g)%H]>v[i] for i in range(H))


def fullpass(v,K,g):
    H=len(v)
    span=max(v)-min(v)
    bound=span//(K*g)+1
    out=[None]*H
    W=0
    for i,a in enumerate(v):
        right=left=0
        for ell in range(1,bound+1):
            right+=K*ell*g+v[(i+ell*g)%H]<a
            left+=a+K*ell*g<v[(i-ell*g)%H]
        dest=i+g*(right-left)
        j=dest%H
        assert out[j] is None
        out[j]=a+K*(i-dest)
        W+=right
    assert held(out,K,g)
    return out,W


def literal(x,g):
    W=C=0
    for root in range(g,len(x)):
        key=x[root]; j=root
        while j>=g:
            C+=1
            if x[j-g]<key:
                break
            x[j]=x[j-g]; j-=g; W+=1
        x[j]=key
    return W,C,max(0,len(x)-g)


def run(B,m,R,cold=1,finite=False):
    H=B**m
    K,A,c,v=field(H,B,R,cold)
    original=v[:]
    old=[R*H]+[R*H+cold*d%(R*H) for d in ds_for(R*H,B)[::-1]]
    assert all(held(v,K,g) for g in old)
    assert held(v,K,H)
    rows=[]
    for d in ds_for(H,B)[::-1]:
        g=H+c*d%H
        assert held(v,K,B*g) and held(v,K,(2*R+3)*g)
        # Retained upper translation inequalities for every digit.
        for step in ds_for(H,B):
            physical=c*step%H
            assert all(v[(i+physical)%H]-v[i]<=A for i in range(H))
        # The SAME actual entry retains only the lower additive terms;
        # no full output additivity is assumed.
        high={}
        for u in range(H):
            residual=v[c*u%H]-A*digit_sum(u%(B*d),B*d,B)
            index=u//(B*d)
            if index in high:
                assert high[index]==residual
            else:
                high[index]=residual
        Lminus=min(B-1,(A*(B-1)-1)//(K*g+A))
        v,W=fullpass(v,K,g)
        assert W*2*B>=H*Lminus*(Lminus+1)
        rows.append(dict(g=g,moves=W,moves_per_period=W/H,span=max(v)-min(v),
                         lower_L=Lminus,proved_lower=H*Lminus*(Lminus+1)//(2*B)))
    first=rows[0]
    g=first['g']
    L=(A*B-1)//(K*g+A)
    assert L<B
    assert first['moves']*2*B==H*L*(L+1)
    result=dict(B=B,m=m,R=R,H=H,K=K,A=A,cold=cold,c=c,
                a=A/K,L_top=L,top_exact_moves=H*L*(L+1)//(2*B),rows=rows,
                total_row_moves=sum(z['moves'] for z in rows),
                total_per_period=sum(z['moves'] for z in rows)/H)
    if finite:
        # Literal one-original-input acquisition, whole row, and final1.
        # Old prefix inertness is checked, and every comparison/scan paid.
        D=(max(original)-min(original)+K-1)//K
        T=len(old)+1+m+1
        N=H*((32*D*(T+1)+16*H+H-1)//H)
        raw=[K*i+original[i%H] for i in range(N)]
        order=sorted(raw); assert len(set(raw))==N
        rank={v:i for i,v in enumerate(order)}
        x=[rank[v] for v in raw]
        pw=original[:]
        W=C=S=rowW=checks=0
        gaps=[(g,'old') for g in old]+[(H,'anchor')]+[(z['g'],'row') for z in rows]+[(1,'tail')]
        for t,(g,kind) in enumerate(gaps):
            nextv,periodW=fullpass(pw,K,g)
            w,cc,ss=literal(x,g)
            if kind in ('old','anchor'):
                assert w==periodW==0
            if kind=='row':
                rowW+=w
                margin=4*D*(t+1)
                for i in range(margin,N-margin):
                    assert order[x[i]]==K*i+nextv[i%H]
                    checks+=1
            W+=w; C+=cc; S+=ss; pw=nextv
        assert x==list(range(N))
        assert rowW>=N*result['total_per_period']/2
        result['finite']=dict(N=N,passes=T,moves=W,row_moves=rowW,comparisons=C,scans=S,bulk_checks=checks)
    return result


def main():
    records=[]
    for B,m,R in [(16,2,2),(32,2,4),(64,2,8),(128,2,16),(32,3,4)]:
        record=run(B,m,R,finite=(B==16))
        records.append(record)
        print(json.dumps(record),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='same signed original source, real acquired old prefix, exact rotated row; local row evidence only',records=records),indent=2),encoding='utf8')


if __name__=='__main__':
    main()
