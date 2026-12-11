"""Exact lexicographic periodic coupling, true-price prefix closure, MD2."""
from pathlib import Path
from heapq import heapify, heappop, heappush
from collections import Counter
from math import gcd
import json


def places(H,B):
    ds=[]; d=1
    while d<H:
        ds.append(d); d*=B
    return ds


def source(H,B,R,c,exact=False):
    ds=places(H,B); inv=pow(c,-1,H)
    K=1 if exact else len(ds)*(B-1)+1
    A=R*H//B if exact else K*(R*H//B)-1
    assert gcd(A,K)==1
    v=[A*sum(((inv*i%H)//d)%B for d in ds) for i in range(H)]
    return K,A,v


def oldgaps(H,B,R,c,depth):
    rho=2*R+3; lam=rho-B
    gaps=[H]
    for a in range(1,depth+1):
        oldH=H*R**a
        cold=(pow(lam,a,oldH)*c)%oldH
        gaps.append(oldH)
        gaps.extend(oldH+cold*d%oldH for d in places(oldH,B))
    return sorted(set(gaps))


def closure(v,K,gaps):
    H=len(v); y=v[:]
    queue=[(value,i) for i,value in enumerate(y)]
    heapify(queue)
    while queue:
        value,j=heappop(queue)
        if value!=y[j]: continue
        for g in gaps:
            i=(j-g)%H; candidate=value+K*g
            if candidate<y[i]:
                y[i]=candidate
                heappush(queue,(candidate,i))
    assert all(K*g+y[(i+g)%H]>=y[i] for g in gaps for i in range(H))
    return y


def pass_graph(v,z,K,g,tau=None):
    H=len(v); bound=(max(v)-min(v))//(K*g)+1
    outv=[None]*H; outz=[None]*H
    W=selected=L=0
    for i,a in enumerate(v):
        right=left=marked=0
        for ell in range(1,bound+1):
            shift=ell*g; j=(i+shift)%H; before=(i-shift)%H
            delta=K*shift+v[j]-a
            inv=delta<0 or (delta==0 and shift+z[j]-z[i]<0)
            right+=inv
            if tau is not None and -delta>=tau:
                assert inv
                marked+=1
            delta_left=a+K*shift-v[before]
            left+=delta_left<0 or (delta_left==0 and shift+z[i]-z[before]<0)
        dest=i+g*(right-left); j=dest%H
        assert outv[j] is None
        outv[j]=a+K*(i-dest)
        outz[j]=z[i]+i-dest
        W+=right; selected+=marked; L=max(L,marked)
    assert sum(outv)==sum(v) and sum(outz)==sum(z)
    assert all((K*g+outv[(i+g)%H]-outv[i],g+outz[(i+g)%H]-outz[i])>(0,0) for i in range(H))
    return outv,outz,W,selected,L


def main():
    totals=Counter(); records=[]
    for B,m,R,depth,exact in [(8,3,2,2,False),(8,4,2,3,False),(16,3,2,2,False),(16,4,2,3,False),(32,3,4,3,False),(8,4,2,3,True),(16,3,2,2,True)]:
        H=B**m; c=1
        K,A,x=source(H,B,R,c,exact)
        gaps=oldgaps(H,B,R,c,depth)
        y=closure(x,K,gaps)
        E=sum(a-b for a,b in zip(x,y))
        changed=sum(a!=b for a,b in zip(x,y))
        assert all(a>=b for a,b in zip(x,y))
        assert E>=0
        zx=[0]*H; zy=[0]*H
        rows=[]
        for d in places(H,B)[::-1]:
            g=H+c*d%H
            # XS lower-digit invariance, including carried ORIGINAL tie ids.
            high={}
            for u in range(H):
                low=sum((u//dd)%B for dd in places(B*d,B))
                state=(x[c*u%H]-A*low,zx[c*u%H])
                index=u//(B*d)
                if index in high:
                    assert high[index]==state
                else:
                    high[index]=state
            for dd in places(H,B):
                step=c*dd%H
                assert all(x[(i+step)%H]-x[i]<=A for i in range(H))
            tau=max(1,K*R*H//4)
            xx,zzx,wx,selected,L=pass_graph(x,zx,K,g,tau)
            yy,zzy,wy,_,_=pass_graph(y,zy,K,g)
            assert wy*tau>=selected*tau-L*E
            assert all(a>=b for a,b in zip(xx,yy))
            assert sum(a-b for a,b in zip(xx,yy))==E
            totals.update(passes=1,baseline_moves=wx,patched_moves=wy,
                          positive_margin_inversions=selected,pointwise_checks=H)
            rows.append(dict(gap=g,baseline_moves=wx,patched_moves=wy,selected=selected,L=L,tau=tau))
            x,y,zx,zy=xx,yy,zzx,zzy
        records.append(dict(B=B,m=m,R=R,H=H,depth=depth,K=K,A=A,exact_integer_amplitude=exact,changed_phases=changed,
                            scaled_defect_mass=E,physical_defect_mass=E/K,rows=rows))
        totals.update(histories=1,changed_phases=changed)
        print(json.dumps(records[-1]),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='MD exact lexicographic affine-periodic source closure and coupled whole-row mass transfer; no asymptotic patch-mass claim',totals=dict(totals),records=records),indent=2),encoding='utf8')
    print(json.dumps(totals))


if __name__=='__main__':
    main()
