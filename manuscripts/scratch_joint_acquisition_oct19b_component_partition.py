"""Actual legal component toggle cube and canonical HC interactions."""
from math import log
from random import Random
from scratch_joint_acquisition_oct19b_direct_probe import gap


def held(a,g):
    return all(a[i-g]<a[i] for i in range(g,len(a)))


def H(a,K,Q):
    buckets=[sum(j%K==r for j in range(Q)) for r in range(K)]
    position=[0]*len(a)
    for i,v in enumerate(a):position[v]=i
    value=0.
    for p in position:
        r=p%K
        assert buckets[r]>0,(a,K,Q,p,buckets)
        value+=log(buckets[r]);buckets[r]-=1;buckets[(p+Q)%K]+=1
    return value


def trial(a,K,Q,g,extra):
    assert 2*g>=len(a)
    before=a.copy()
    parents={K,Q}|({K-1} if extra else set())
    assert all(held(a,s) for s in parents)
    gates=[(p,p+g,a[p+g],a[p]) for p in range(len(a)-g) if a[p]>a[p+g]]
    if not gates:return None
    n=len(gates);uf=list(range(n))
    def root(i):
        while uf[i]!=i:i=uf[i]
        return i
    for i in range(n):
        for j in range(i):
            p,_,lo,hi=gates[i];q,_,lj,hj=gates[j]
            if abs(p-q) in parents and max(lo,lj)<min(hi,hj):
                uf[root(i)]=root(j)
    comps={}
    for i in range(n):comps.setdefault(root(i),[]).append(i)
    comps=list(comps.values())
    if len(comps)>14:return None
    values=[]
    for mask in range(1<<len(comps)):
        b=a.copy()
        for j,c in enumerate(comps):
            if mask>>j&1:
                for i in c:
                    p,q,_,_=gates[i];b[p],b[q]=b[q],b[p]
        assert all(held(b,s) for s in parents),(a,K,Q,g,comps,mask,b)
        values.append(H(b,K,Q))
    deficit=(values[0]+values[-1])/2-sum(values)/len(values)
    return deficit,dict(K=K,Q=Q,g=g,extra=extra,entry=a,gates=gates,
                        components=comps,H=values)


if __name__=='__main__':
    rng=Random(21854);count=0;worst=0
    for N in range(6,25):
        for K in range(2,N//2+1):
            Q=K+1
            for extra in (False,True):
                for _ in range(50):
                    a=list(range(N));rng.shuffle(a)
                    for s in ([Q,K-1,K] if extra else [Q,K]):gap(a,s)
                    for g in range((N+1)//2,N):
                        t=trial(a,K,Q,g,extra)
                        if t:
                            count+=1
                            if t[0]>worst+1e-10:
                                worst=t[0]
                                print('new deficit',worst,t[1],flush=True)
    print('histories',count,'max_deficit',worst,flush=True)
