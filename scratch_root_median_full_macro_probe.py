"""Exact finite common-input DP for a proposed full macro order.

Unregistered exploration. No global or growing-parameter upper inferred.
No registered files/audits are changed. Word gaps are in [H,2H).
"""
from scratch_root_halfband_marker_probe import median

def fees(B,n,word):
    sites=[r for r in range(n) if not (B>>r)&1]
    z=sites[:];f=[0]*len(sites)
    for g in word:
        for j,p in enumerate(z):
            if p>=g:
                low=(B>>(p-g))&1
                f[j]+=1-low;z[j]=p-g+g*low
            else:z[j]=p+g*((B>>(p+g))&1)
        I=(~B)&(B>>g)
        assert not I&(I<<g)
        B=(B|I)&~(I<<g)
        assert all(not (B>>p)&1 for p in z)
    return tuple(zip(sites,f))

def exact(H):
    n=2*H;word=median(tuple(range(H,2*H)));dp=[-1]*(1<<n);dp[0]=0
    parent=[None]*len(dp)
    for B in range(1<<n):
        for r,w in fees(B,n,word):
            D=B|(1<<r);value=dp[B]+w
            if value>dp[D]:dp[D]=value;parent[D]=(B,r)
    B=(1<<n)-1;positions=[]
    while B:
        B,r=parent[B];positions.append(r)
    positions.reverse();x=[0]*n
    for rank,p in enumerate(positions):x[p]=rank
    a=x[:];moves=0
    for g in word:
        for i in range(g,n):
            key=a[i];j=i
            while j>=g and a[j-g]>key:a[j]=a[j-g];j-=g;moves+=1
            a[j]=key
    assert moves==dp[-1]
    print(dict(H=H,word=word,exact_worst_moves=dp[-1],witness=x,
               scope='finite exact SAME-input maximum only'),flush=True)

if __name__=='__main__':
    import sys
    for H in tuple(map(int,sys.argv[1:])) or range(2,10):exact(H)
