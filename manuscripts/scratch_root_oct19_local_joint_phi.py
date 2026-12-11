"""Discovery for actual local two-sided inverse ranks. Not a theorem."""
import math,random,argparse
from scratch_root_oct19_variational_threshold_probe import color

def phi(l,r):
    q=len(l);value=0.
    for i in range(q):
        for j in range(i+1,q):
            if l[i]>r[j]:
                a=sum(x<=r[j] for x in r[i:])
                b=sum(x>=l[i] for x in l[:j+1])
                value+=1/max(a,b)
    return value

def evaluate(p):
    q=len(p)//2;l=p[:q];r=p[q:];v=phi(l,r);drop=0.;w=0
    for d in range(1,q):
        ll,rr,z=color(l,r,d);drop+=v-phi(ll,rr);w+=z
    return drop/max(w,1),v,drop,w

def search(q,steps,seed):
    rng=random.Random(seed);p=rng.sample(range(2*q),2*q)
    def canonical(p):
        for i in range(q):p[i],p[q+i]=sorted((p[i],p[q+i]))
        return p
    p=canonical(p);cur=evaluate(p);best=cur;witness=p[:]
    for s in range(steps):
        if s%1000==0:p=canonical(rng.sample(range(2*q),2*q));cur=evaluate(p)
        pp=p[:];i,j=rng.sample(range(2*q),2);pp[i],pp[j]=pp[j],pp[i];canonical(pp);z=evaluate(pp)
        temp=.001+.04*(1-(s%1000)/1000)
        if z[0]<cur[0] or rng.random()<math.exp(min(0,(cur[0]-z[0])/temp)):p=pp;cur=z
        if z[3] and z[0]<best[0]:best=z;witness=pp[:]
        if best[0]<-1e-8:break
    return dict(q=q,steps=s+1,best=best,left=witness[:q],right=witness[q:])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('q',type=int);p.add_argument('--steps',type=int,default=1000);p.add_argument('--seed',type=int,default=191019)
    a=p.parse_args();print(search(a.q,a.steps,a.seed),flush=True)
