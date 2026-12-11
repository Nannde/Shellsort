"""Probe exact reverse affine maps for a thinned pure (r+1)-power column."""
from math import gcd


def val(x,i):
    r=len(x)
    return x[i%r]+r*(i//r)


def lift(i,r,q,B):
    s=(pow(q,-1,r)*i)%r
    return i+q*((B-1)*(r-1)//2-(B-1)*s)


def build(r,exponents):
    b=r+1;x=tuple(range(r));history=[]
    for lo,hi in zip(exponents,exponents[1:]):
        q=b**lo;B=b**(hi-lo)
        assert gcd(q,r)==1
        y=tuple(val(x,lift(i,r,q,B)) for i in range(r))
        assert all(val(y,i+B*q)>y[i] for i in range(r))
        assert len({v%r for v in y})==r and sum(y)==r*(r-1)//2
        history.append((q,B,x,y));x=y
    return x,history


def ins(x,q):
    a=list(x);w=0
    for i in range(q,len(a)):
        v=a[i];j=i
        while j>=q and a[j-q]>v:a[j]=a[j-q];j-=q;w+=1
        a[j]=v
    return a,w


if __name__=='__main__':
    for r in range(2,9):
        for exps in ([0,1,2],[0,2,3],[0,1,3]):
            x,h=build(r,exps);P=(r+1)**exps[-1];n=20*r*r*P
            a=[val(x,i) for i in range(n)]
            rows=[]
            for q,B,post,pre in reversed(h):
                a,w=ins(a,q)
                lam=(B-1)*(r*r-1)/(6*r)
                rows.append((q,B,round(w/n,5),lam))
            print(r,exps,rows,flush=True)
