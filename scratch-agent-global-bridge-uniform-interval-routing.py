# Uniform interval routing verification, independent direct insertion.
from pathlib import Path
from random import Random
from itertools import product
from math import gcd
import hashlib,json

def inv(x):
    def rec(a):
        if len(a)<2:return a,0
        l,c=rec(a[:len(a)//2]);r,d=rec(a[len(a)//2:]);o=[];i=j=0;c+=d
        while i<len(l) and j<len(r):
            if l[i]<=r[j]:o.append(l[i]);i+=1
            else:o.append(r[j]);j+=1;c+=len(l)-i
        return o+l[i:]+r[j:],c
    return rec(list(x))[1]

def insert(x,q):
    x=list(x);w=c=0
    for i in range(q,len(x)):
        a=x[i];j=i
        while j>=q:
            c+=1
            if x[j-q]<=a:break
            x[j]=x[j-q];j-=q;w+=1
        x[j]=a
    return x,w,c

def sorted_at(x,g):return all(x[i]<x[i+g] for i in range(len(x)-g))

def entry(n,gaps,rng):
    # Uniformly choose available next poset element, without presorting.
    parents=[{i-g for g in gaps if i>=g} for i in range(n)]
    todo=set(range(n));done=set();x=[None]*n
    for rank in range(n):
        avail=[i for i in todo if parents[i]<=done]
        i=rng.choice(avail);x[i]=rank;todo.remove(i);done.add(i)
    return x

def main():
    rng=Random(20261011305);cases=[];checks=0
    for d in (1,2,3):
      for m in range(2,7):
       for r in range(2,8):
        K=m*r;gaps=[d*g for g in range(K,K+r+1)]
        for n in (d*(K+r+3),d*(3*K+1),d*(6*K+5)):
         x=entry(n,gaps,rng);assert all(sorted_at(x,g) for g in gaps)
         y,w,c=insert(x,d*r);z,v,e=insert(y,d)
         assert all(sorted_at(y,g) for g in gaps)
         assert 6*w<=n*(m*m-1)
         holes=[a*r+b for a in range(m) for b in range(1,r)]
         cap=sum(max(0,n-d*h) for h in holes)
         assert v<=cap
         assert 2*v<=n*m*(r-1)
         assert c+e<=w+v+2*n-d*(r+1)
         assert sorted_at(z,d)
         if d==1:assert z==list(range(n))
         cases.append(dict(d=d,m=m,r=r,n=n,first=w,last=v,capacity=cap));checks+=1
    edge_checks=0
    for r in range(2,7):
      for m in range(1,4):
       for ns in product(range(-m,m+1),repeat=r-1):
        a=(0,)+ns;b=[r*z+i for i,z in enumerate(a)]
        bp=b.copy();bp[0]+=r
        V=sum((b[i]-b[j])**2 for i in range(r) for j in range(i+1,r))
        Vp=sum((bp[i]-bp[j])**2 for i in range(r) for j in range(i+1,r))
        assert Vp-V==-2*r*r*sum(ns)
        assert 2*sum(max(0,z) for z in ns)<=m*(r-1)+sum(ns)
        edge_checks+=1
    endpoints=0
    for r in range(2,31):
      V0=sum((i-j)**2 for i in range(r) for j in range(i+1,r))
      for n in range(4*r):
        b=[r*(n//r+(i<n%r))+i for i in range(r)]
        assert sorted(b)==list(range(n,n+r))
        assert sum((b[i]-b[j])**2 for i in range(r) for j in range(i+1,r))==V0
        endpoints+=1
    apery_checks=0
    identity_checks=0
    for r in range(2,12):
      for p in range(r+1,4*r):
       if gcd(r,p)!=1:continue
       n=7*r+3;x=entry(n,[r,p],rng)
       cs=[0]+[((d*pow(p,-1,r)%r)*p-d)//r for d in range(1,r)]
       bound=sum(max(cs[d],cs[r-d]) for d in range(1,r))
       assert 2*inv(x)<=n*bound
       pos=[0]*n
       for i,z in enumerate(x):pos[z]=i
       a=[0]*r;twice=0
       for i in pos:
         s=i%r
         twice+=sum(abs(a[t]-a[s]-(t<s)) for t in range(r) if t!=s)
         a[s]+=1
       assert twice==2*inv(x)
       apery_checks+=1;identity_checks+=1
    audit=dict(seed=20261011305,cases=checks,quadratic_edge_checks=edge_checks,terminal_checks=endpoints,apery_checks=apery_checks,rank_identity_checks=identity_checks,verified=['uniform cubic first-pass bound','retention of interval orders','exact semigroup-hole tail bound','half-genus quadratic residual bound','comparison overhead','completed d-sort','general Apery bound','exact symmetric rank-clock identity'],max_m=6,max_r=7,max_d=3)
    Path('scratch-agent-global-bridge-uniform-interval-routing-audit.json').write_text(json.dumps(audit,indent=2)+'\n')
    print(json.dumps(audit,indent=2))
if __name__=='__main__':main()
