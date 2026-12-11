"""Exact fixed-word all-input W/C/TOTAL oracle, using registered rank paths.

Specializes the project's existing whole-word marked-rank-path principle to
the full Boolean lattice, with numpy tables for finite constructive search.
No new asymptotic theorem is claimed. Candidate optimization is heuristic.
"""
from __future__ import annotations

import argparse
import itertools
import json
import random
import time

import numpy as np


def literal(x, word):
    x=list(x);w=c=0
    for g in word:
        for i in range(g,len(x)):
            j,v=i,x[i]
            while j>=g:
                c+=1
                if x[j-g]<=v:break
                x[j]=x[j-g];j-=g;w+=1
            x[j]=v
    return x,w,c,sum(max(0,len(x)-g) for g in word)


class Oracle:
    def __init__(self,n):
        assert 2<=n<=23
        self.n=n;self.all=np.arange(1<<n,dtype=np.uint32)
        count=np.bitwise_count(self.all)
        self.layers=[self.all[count==k] for k in range(n)]
        self.origins=[self.all[(self.all&(1<<p))==0] for p in range(n)]
        self.bitindex=np.zeros(1<<n,dtype=np.uint8)
        self.bitindex[1<<np.arange(n,dtype=np.uint32)]=np.arange(n,dtype=np.uint8)
        self.maps={};self.masks={}

    def table(self,g):
        if g in self.maps:return self.maps[g],self.masks[g]
        n=self.n
        image=np.zeros(len(self.all),dtype=np.uint32)
        for r in range(min(g,n)):
            positions=list(range(r,n,g));chain=sum(1<<p for p in positions)
            prefixes=np.array([sum(1<<p for p in positions[:k]) for k in range(len(positions)+1)],dtype=np.uint32)
            image|=prefixes[np.bitwise_count(self.all&chain)]
        left=np.array([sum(1<<i for i in range(p-g,-1,-g)) for p in range(n)],dtype=np.uint32)
        right=np.array([sum(1<<i for i in range(p+g,n,g)) for p in range(n)],dtype=np.uint32)
        self.maps[g]=image;self.masks[g]=(left,right)
        return image,(left,right)

    def evaluate(self,word,objective="comparisons",witness=False):
        assert all(0<g<self.n for g in word) and word[-1]==1
        F=self.all.copy()
        action=np.zeros((self.n,len(self.all)),dtype=np.uint16)
        for g in word:
            image,(left,right)=self.table(g)
            for p,S in enumerate(self.origins):
                T=F[S]
                diff=F[S|(1<<p)]^T
                r=self.bitindex[diff]
                inv=np.bitwise_count(T&right[r]).astype(np.uint16)
                if objective=="moves":fee=inv
                elif objective=="comparisons":fee=inv+(T&left[r]!=0)
                elif objective=="total":fee=2*inv+(T&left[r]!=0)
                else:raise ValueError(objective)
                action[p,S]+=fee
            F=image[F]
        dp=np.zeros(len(self.all),dtype=np.int32)
        for layer in self.layers:
            for p in range(self.n):
                S=layer[(layer&(1<<p))==0];T=S|(1<<p)
                dp[T]=np.maximum(dp[T],dp[S]+action[p,S])
        scans=sum(self.n-g for g in word)
        value=int(dp[-1])+(scans if objective=="total" else 0)
        if not witness:return value
        S=(1<<self.n)-1;rev=[]
        while S:
            p=next(p for p in range(self.n) if S&(1<<p)
                   and dp[S^(1<<p)]+action[p,S^(1<<p)]==dp[S])
            rev.append(p);S^=1<<p
        x=[0]*self.n
        for rank,p in enumerate(reversed(rev)):x[p]=rank
        y,w,c,b=literal(x,word)
        actual={"moves":w,"comparisons":c,"total":w+c+b}[objective]
        assert y==list(range(self.n)) and value==actual,(value,actual,x,word)
        return value,x,{"moves":w,"comparisons":c,"scans":b,"total":w+c+b}


def normalize(n,word):
    held=[False]*n;held[0]=True;out=[]
    for g in word:
        if not 0<g<n:continue
        if not held[g]:
            out.append(g)
            for k in range(g,n):held[k]=held[k] or held[k-g]
        if g==1:break
    if not out or out[-1]!=1:out.append(1)
    return tuple(out)


def pratt(n):
    out=set();a=1
    while a<n:
        b=a
        while b<n:out.add(b);b*=3
        a*=2
    return tuple(sorted(out,reverse=True))


def search(n,rounds,objective,seed):
    o=Oracle(n);rng=random.Random(seed)
    bestword=pratt(n);best=o.evaluate(bestword,objective)
    current,cur=bestword,best
    for iteration in range(rounds):
        p=list(current[:-1]);mode=rng.randrange(4)
        if mode==0 and p:del p[rng.randrange(len(p))]
        elif mode==1 and p:
            i,j=rng.randrange(len(p)),rng.randrange(len(p));p[i],p[j]=p[j],p[i]
        elif mode==2 and p:p[rng.randrange(len(p))]=rng.randrange(2,n)
        else:p.insert(rng.randrange(len(p)+1),rng.randrange(2,n))
        word=normalize(n,tuple(p)+(1,));value=o.evaluate(word,objective)
        if value<best or (value==best and len(word)<len(bestword)):
            best,bestword=value,word
        if value<=cur or rng.random()<0.01:current,cur=word,value
        if iteration%30==29:current,cur=bestword,best
    value,x,cost=o.evaluate(bestword,objective,True)
    return {"n":n,"objective":objective,"exact_finite_worst":value,
            "word":bestword,"witness":x,"witness_cost":cost,
            "candidate_search_exhaustive":False,"rank_subsets":1<<n}


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--n",type=int,default=14)
    p.add_argument("--rounds",type=int,default=200)
    p.add_argument("--seed",type=int,default=241024)
    p.add_argument("--objective",choices=("moves","comparisons","total"),default="comparisons")
    a=p.parse_args();start=time.monotonic()
    r=search(a.n,a.rounds,a.objective,a.seed);r['seconds']=time.monotonic()-start
    print(json.dumps(r),flush=True)
