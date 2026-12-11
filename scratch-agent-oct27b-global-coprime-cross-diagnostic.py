"""Common-poset periodic sources for the q=1 GS normalized gate.

Finite diagnostics only.  Actual passes and ordinary rank-standardized
finite histories are used; no per-runner independent maxima.
"""
import heapq,json,math,random


def rawpass(x,g):
    w=c=0
    for i in range(g,len(x)):
        val=x[i];z=i
        while z>=g:
            c+=1
            if x[z-g]<val:break
            x[z]=x[z-g];z-=g;w+=1
        x[z]=val
    return w,c,max(0,len(x)-g)


def held(x,g):return all(x[i]<x[i+g] for i in range(max(0,len(x)-g)))
def M(x,q=1):return sum(max(0,x[i]-x[i+q]) for i in range(max(0,len(x)-q)))


def random_extension(n,g,rng):
    parents=(g-1,g+1);indeg=[0]*n;adj=[[] for _ in range(n)]
    for i in range(n):
        for p in parents:
            if i+p<n:adj[i].append(i+p);indeg[i+p]+=1
    ready=[i for i,d in enumerate(indeg) if d==0];x=[0]*n
    for rank in range(n):
        choice=rng.randrange(len(ready));i=ready.pop(choice);x[i]=rank
        for j in adj[i]:
            indeg[j]-=1
            if indeg[j]==0:ready.append(j)
    return x


def main():
    rng=random.Random(2710276);rows=[];cases=0;maxratio=0;best=None
    for g in [3,4,5,8,12,16,24,32]:
        for mult in [4,8,16,32]:
            n=g*mult
            sources=[]
            if g%2==1:
                L=n//2
                sources.append([L+i//2 if i%2==0 else i//2 for i in range(n)])
            for rep in range(20):sources.append(random_extension(n,g,rng))
            for x in sources:
                assert held(x,g-1) and held(x,g+1)
                y=x[:];before=M(x);w,c,s=rawpass(y,g);drop=before-M(y)
                changed=[i for i in range(n) if x[i]!=y[i]]
                for i in changed:
                    if 0<i<n-1:
                        assert (x[i]-x[i-1])*(x[i+1]-x[i])<0
                        if x[i]>x[i-1]:assert y[i]<x[i]
                        else:assert y[i]>x[i]
                assert w<=drop
                ratio=w/(n+drop/(g-1));cases+=1
                if ratio>maxratio:
                    maxratio=ratio;best=dict(g=g,n=n,w=w,drop=drop,ratio=ratio)
            rows.append(dict(g=g,n=n))
    out=dict(cases=cases,maxratio=maxratio,best=best,status='all checks passed; diagnostics only')
    with open('scratch-agent-oct27b-global-coprime-cross-diagnostic-audit.json','w') as f:json.dump(out,f,indent=2)
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
