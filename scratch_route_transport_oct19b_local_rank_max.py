"""Fresh initial-capacity search for the joint local rank max candidate."""
import random,math,argparse

def potential(l,r):
    q=len(l);out=0.;edges=[]
    for i in range(q):
        for j in range(i,q):
            if l[i]<=r[j]:continue
            a=sum(x<=r[j] for x in r[i:])
            b=sum(x>=l[i] for x in l[:j+1])
            out+=1/max(a,b);edges.append((i,j,a,b))
    return out,edges

def search(q,steps,seed):
    rng=random.Random(seed);p=rng.sample(range(2*q),2*q)
    for i in range(q):p[i],p[q+i]=sorted((p[i],p[q+i]))
    z=potential(p[:q],p[q:])[0];best=(z,p[:])
    for s in range(steps):
        a=p[:];i,j=rng.sample(range(2*q),2);a[i],a[j]=a[j],a[i]
        for k in {i%q,j%q}:a[k],a[q+k]=sorted((a[k],a[q+k]))
        nz=potential(a[:q],a[q:])[0];temp=.01+.15*(1-s/steps)
        if nz>=z or rng.random()<math.exp(min(0,(nz-z)/temp)):z,p=nz,a
        if nz>best[0]:best=nz,a[:]
    return dict(q=q,phi=best[0],ratio=best[0]/q,left=best[1][:q],right=best[1][q:])

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('q',type=int);ap.add_argument('--steps',type=int,default=2000)
    a=ap.parse_args();print(search(a.q,a.steps,331+a.q),flush=True)
