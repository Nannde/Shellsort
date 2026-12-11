"""Frontier identities for arbitrary Ferrers/downset product-grid supports."""
from pathlib import Path
from random import Random
from math import gcd
import json


def row_map(i,q,B,R):
    if R==1:return i
    return i+q*((B-1)*(R-1)//2-(B-1)*((pow(B*q,-1,R)*i)%R))


def state(A,B,h,period=None):
    R=period or A**max(h,default=0); values=[]
    for i in range(R):
        z=i
        for b in range(len(h)-1,-1,-1):
            z=row_map(z,B**b,B,A**h[b])
        values.append(z-i)
    return values


def ppass(v,g):
    R=len(v);M=R//gcd(R,g);up=[0]*R;down=[0]*R
    for i in range(R):
        for k in range(1,M):
            j=(i+k*g)%R; margin=v[i]-v[j]-k*g
            z=max(0,(margin+M*g-1)//(M*g));up[i]+=z;down[j]+=z
    out=[None]*R
    for i in range(R):
        jump=up[i]-down[i];j=(i+g*jump)%R
        assert out[j] is None;out[j]=v[i]-g*jump
    return out,sum(up)


def ell(A,B):
    v=state(A,B,[1]);out,fee=ppass(v,1)
    assert out==[0]*A
    return fee


def order(A,B,h,rng=None):
    cells={(a,b) for b,z in enumerate(h) for a in range(z)}
    if rng is None:return sorted(cells,key=lambda x:A**x[0]*B**x[1],reverse=True)
    out=[];left=set(cells)
    while left:
        ready=[c for c in left if all(z not in left for z in
              ((c[0]+1,c[1]),(c[0],c[1]+1)))]
        c=rng.choice(ready);out.append(c);left.remove(c)
    return out


def periodic_check(A,B,h,rng=None):
    R=A**max(h,default=0);v=state(A,B,h);E=ell(A,B);checks=0;total=0
    remaining=list(h)
    for a,b in order(A,B,h,rng):
        assert remaining[b]==a+1
        out,fee=ppass(v,A**a*B**b)
        assert fee==R//A*E
        remaining[b]-=1
        expected=state(A,B,remaining,R)
        assert out==expected
        v=out;total+=fee;checks+=R
    assert v==[0]*R and total==len([c for z in h for c in range(z)])*R//A*E
    return dict(A=A,B=B,heights=h,period=R,passes=sum(h),fee=E,
                periodic_moves=total,frontier_value_checks=checks,
                order='topological random' if rng else 'numeric')


def full_grid(n,A,B):
    cells=[];a=0;u=1
    while u<n:
        b=0;v=u
        while v<n:cells.append((v,a,b));b+=1;v*=B
        a+=1;u*=A
    return cells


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


def finite_check(A,B,h,extra,rng=None):
    R=A**max(h,default=0);P=B**len(h);n=10*R*P+extra
    v=state(A,B,h);raw=[i+v[i%R] for i in range(n)]
    values=sorted(raw);rank={z:i for i,z in enumerate(values)};assert len(rank)==n
    x=[rank[z] for z in raw];allowed={(a,b) for b,z in enumerate(h) for a in range(z)}
    if rng:
        cells=[(A**a*B**b,a,b) for a,b in order(A,B,h,rng)]
    else:
        cells=[(A**a*B**b,a,b) for a,b in order(A,B,h)]
    E=ell(A,B);W=C=S=0;checks=active=0;remaining=list(h);margin=0
    for g,a,b in cells:
        w,c,s=insertion(x,g)
        assert remaining[b]==a+1
        remaining[b]-=1;active+=1
        assert A*w>=(n-5*R*P)*E
        expected=state(A,B,remaining,R)
        margin+=2*(A-1)*(B-1)*g
        for i in range(margin,n-margin):
            assert values[x[i]]==i+expected[i%R];checks+=1
        assert all(x[i]<x[i+R] for i in range(n-R))
        W+=w;C+=c;S+=s
    assert x==list(range(n))
    return dict(A=A,B=B,heights=h,n=n,period=R,passes=active,moves=W,
                comparisons=C,scans=S,central_checks=checks)


def main():
    rng=Random(281145);periodic=[]
    shapes=[[1],[2,1],[3,2,1],[4,4,2],[5,3,3,1],[6,5,2,2],
            [4,3,3,2,1],[7,4,4,4,1],[2,2,2,2,2]]
    for A,B in [(2,3),(3,2),(4,3),(4,9),(5,3),(8,3)]:
        for h in shapes:
            if A**max(h)>1024: continue
            periodic.append(periodic_check(A,B,h))
            periodic.append(periodic_check(A,B,h,rng))
    finite=[]
    for A,B,h in [(2,3,[3,2,1]),(3,2,[3,2,1]),(4,3,[3,2,1]),
                  (4,9,[2,2,1]),(5,3,[2,2,1]),(8,3,[2,1,1])]:
        finite += [finite_check(A,B,h,0),finite_check(A,B,h,1),finite_check(A,B,h,1,rng)]
    result=dict(status='passed',periodic_histories=len(periodic),periodic_passes=sum(r['passes'] for r in periodic),
                periodic_checks=sum(r['frontier_value_checks'] for r in periodic),
                ordinary_histories=len(finite),ordinary_passes=sum(r['passes'] for r in finite),
                central_checks=sum(r['central_checks'] for r in finite),
                periodic_results=periodic,finite_results=finite)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if not k.endswith('_results')}))


if __name__=='__main__':main()
