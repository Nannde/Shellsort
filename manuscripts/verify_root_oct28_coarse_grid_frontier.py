"""Exact frontier formula and finite common-original histories for full grids."""
from pathlib import Path
from random import Random
from math import gcd
import json


def row_map(i,q,B,R):
    if R==1:return i
    return i+q*((B-1)*(R-1)//2-(B-1)*((pow(B*q,-1,R)*i)%R))


def frontier_values(A,B,heights):
    period=A**max(heights,default=0)
    result=[]
    for i in range(period):
        z=i
        for b in range(len(heights)-1,-1,-1):
            z=row_map(z,B**b,B,A**heights[b])
        result.append(z-i)
    return result


def periodic_pass(v,g):
    R=len(v);M=R//gcd(R,g)
    up=[0]*R;down=[0]*R
    for i in range(R):
        for k in range(1,M):
            j=(i+k*g)%R
            margin=v[i]-v[j]-k*g
            count=max(0,(margin+M*g-1)//(M*g))
            up[i]+=count;down[j]+=count
    out=[None]*R
    for i in range(R):
        jump=up[i]-down[i];j=(i+g*jump)%R
        assert out[j] is None
        out[j]=v[i]-g*jump
    return out,sum(up)


def ell(A,B):
    v=[row_map(i,1,B,A)-i for i in range(A)]
    out,fee=periodic_pass(v,1)
    assert out==[0]*A
    assert 2*fee>=(B-1)*(A*A//4)
    return fee


def rectangle_order(A,B,m,K,rng=None):
    if rng is None:
        return [(a,b) for _,a,b in sorted((A**a*B**b,a,b)
                for a in range(m) for b in range(K))[::-1]]
    heights=[m]*K;order=[]
    while any(heights):
        ready=[b for b in range(K) if heights[b]>0
               and (b==K-1 or heights[b+1]<heights[b])]
        b=rng.choice(ready);a=heights[b]-1
        order.append((a,b));heights[b]-=1
    return order


def periodic_check(A,B,m,K,rng=None):
    R=A**m;heights=[m]*K;v=frontier_values(A,B,heights)
    assert sum(v)==0
    assert len({(i+v[i])%R for i in range(R)})==R
    P=B**K
    assert all(P+v[(i+P)%R]-v[i]>0 for i in range(R))
    expected=R//A*ell(A,B);total=checks=0
    for a,b in rectangle_order(A,B,m,K,rng):
        assert heights[b]==a+1 and (b==K-1 or heights[b+1]<=a)
        g=A**a*B**b
        v,fee=periodic_pass(v,g)
        assert fee==expected
        heights[b]-=1
        formula=frontier_values(A,B,heights)
        assert all(v[i]==formula[i%len(formula)] for i in range(R))
        checks+=R;total+=fee
    assert v==[0]*R and total==m*K*expected
    return dict(A=A,B=B,m=m,K=K,period=R,passes=m*K,
                order='random topological' if rng else 'numeric decreasing',
                exact_period_moves=total,frontier_value_checks=checks)


def full_grid(n,A,B):
    cells=[];a=0;u=1
    while u<n:
        b=0;v=u
        while v<n:cells.append((v,a,b));b+=1;v*=B
        a+=1;u*=A
    return sorted(cells,reverse=True)


def insertion(x,g):
    w=c=0
    for i in range(g,len(x)):
        key=x[i];j=i
        while j>=g:
            c+=1
            if x[j-g]<key:break
            x[j]=x[j-g];j-=g;w+=1
        x[j]=key
    return w,c,max(0,len(x)-g)


def finite_check(A,B,m,K,extra,rng=None):
    R=A**m;P=B**K;n=10*R*P+extra
    heights=[m]*K;v=frontier_values(A,B,heights)
    raw=[i+v[i%R] for i in range(n)]
    values=sorted(raw);rank={v:i for i,v in enumerate(values)}
    assert len(rank)==n
    x=[rank[v] for v in raw]
    grid=full_grid(n,A,B)
    if rng:
        outside=[c for c in grid if c[1]>=m or c[2]>=K]
        rng.shuffle(outside)
        active=[(A**a*B**b,a,b) for a,b in rectangle_order(A,B,m,K,rng)]
        grid=outside[:len(outside)//2]+active+outside[len(outside)//2:]
    F=(A-1)*(B-1);fee=ell(A,B)
    W=C=S=margin=checks=active_count=inert=0;profiles=[]
    for g,a,b in grid:
        w,c,s=insertion(x,g)
        if a>=m or b>=K:
            assert w==0;inert+=1
        else:
            assert heights[b]==a+1 and (b==K-1 or heights[b+1]<=a)
            assert A*w>=(n-5*R*P)*fee
            heights[b]-=1;active_count+=1
            margin+=2*F*g
            formula=frontier_values(A,B,heights)
            for i in range(margin,n-margin):
                assert values[x[i]]==i+formula[i%len(formula)]
                checks+=1
            profiles.append(dict(g=g,moves=w))
        W+=w;C+=c;S+=s
    assert active_count==m*K and x==list(range(n))
    assert 2*A*W>=n*m*K*fee
    assert 4*A*W>=n*m*K*(B-1)*(A*A//4)
    return dict(n=n,A=A,B=B,m=m,K=K,period=R,P=P,
                order='random topological' if rng else 'numeric decreasing',
                passes=len(grid),active_passes=active_count,inert_passes=inert,
                moves=W,comparisons=C,scans=S,central_value_checks=checks,active_profile=profiles)


def main():
    rng=Random(281143)
    periodic=[]
    for A,B in [(2,3),(3,2),(4,3),(4,9),(5,3),(6,5),(8,9)]:
        for m in [1,2,3]:
            for K in [1,2,4]:
                periodic.append(periodic_check(A,B,m,K))
                periodic.append(periodic_check(A,B,m,K,rng))
    finite=[]
    for A,B,m,K in [(2,3,3,3),(3,2,3,3),(4,3,2,3),(4,9,2,2),(5,3,2,2),(8,9,2,2)]:
        finite.append(finite_check(A,B,m,K,0))
        finite.append(finite_check(A,B,m,K,1))
        finite.append(finite_check(A,B,m,K,1,rng))
    # Larger frontier-only instances check the stated RP boundary scale
    # without constructing their ordinary length-n arrays.
    frontier_scale=[]
    for A,B,m,K in [(2,3,6,7),(3,2,5,8),(4,3,4,5),(4,9,3,4),(5,3,3,4),(8,3,3,3)]:
        R=A**m; P=B**K
        h=[m]*K; v=frontier_values(A,B,h)
        assert max(abs(z) for z in v)<R*P/2
        for a,b in rectangle_order(A,B,m,K):
            g=A**a*B**b
            v,fee=periodic_pass(v,g)
            h[b]-=1
            assert max(abs(z) for z in v)<R*P/2
            assert fee==R//A*ell(A,B)
        assert v==[0]*R
        frontier_scale.append(dict(A=A,B=B,m=m,K=K,R=R,P=P))
    result=dict(status='passed',periodic_histories=len(periodic),
                periodic_passes=sum(r['passes'] for r in periodic),
                frontier_value_checks=sum(r['frontier_value_checks'] for r in periodic),
                ordinary_histories=len(finite),ordinary_passes=sum(r['passes'] for r in finite),
                ordinary_active_passes=sum(r['active_passes'] for r in finite),
                ordinary_inert_passes=sum(r['inert_passes'] for r in finite),
                central_value_checks=sum(r['central_value_checks'] for r in finite),
                frontier_scale_cases=len(frontier_scale),frontier_scale_results=frontier_scale,
                periodic_results=periodic,finite_results=finite)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if not k.endswith('_results')}))


if __name__=='__main__':main()
