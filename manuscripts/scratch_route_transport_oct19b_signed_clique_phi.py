"""Signed maximal-rectangle complete-Phi differences; fresh discovery."""
import math,random,argparse

def complete_phi(l,r):
    ll=sorted(l,reverse=True);rr=sorted(r)
    return sum(1/max(i+1,j+1) for i,a in enumerate(ll) for j,b in enumerate(rr) if a>b)

def potential(l,r):
    q=len(l);out=0.
    for k in range(q):
        v=l[k];p=0;b=sum(x<v for x in r)
        for j in range(q):
            p+=l[j]>=v
            if r[j]<v:
                b-=1
                if j>=k:out+=1/max(p,b+1)
    return out

def color(l,r,d):
    l=l[:];r=r[:];w=0
    for i in range(len(l)-d):
        j=i+d
        if l[i]>r[j]:l[i],r[j]=r[j],l[i];w+=1
    return l,r,w

def examine(q,samples,seed):
    rng=random.Random(seed);maxp=0.;minratio=math.inf;worst=None
    for _ in range(samples):
        a=rng.sample(range(2*q),2*q);l=[min(a[i],a[q+i]) for i in range(q)];r=[max(a[i],a[q+i]) for i in range(q)]
        p=potential(l,r);drop=0.;w=0
        for d in range(1,q):
            ll,rr,ww=color(l,r,d);drop+=p-potential(ll,rr);w+=ww
        maxp=max(maxp,p/q)
        if w and drop/w<minratio:minratio=drop/w;worst=dict(l=l,r=r,p=p,drop=drop,w=w)
    return dict(q=q,samples=samples,maxp=maxp,minratio=minratio,worst=worst)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('q',type=int);ap.add_argument('--samples',type=int,default=500)
    a=ap.parse_args();print(examine(a.q,a.samples,881+a.q),flush=True)
