"""Exact fixed-field whole-color drift components for new derivations."""
import math,random,argparse
from scratch_root_oct19_variational_threshold_probe import color
from scratch_joint_acquisition_oct19b_balanced_field_probe import field

def components(l,r,t,harmonic=False):
    q=len(l);p=0.;m=0
    for i,c in enumerate(t):
        if l[i]>=c:
            a=sum(c<=r[j]<l[i] for j in range(i,q));b=sum(r[j]<c for j in range(i,q))
        elif r[i]<c:
            a=sum(r[i]<l[j]<c for j in range(i+1));b=sum(l[j]>=c for j in range(i+1))
        else:continue
        p+=sum(1/k for k in range(b+1,b+a+1)) if harmonic else math.log1p(a/(b+1));m+=1
    return p,m

def drift(l,r,harmonic=False):
    t=field(l,r);p,m=components(l,r,t,harmonic);dp=0.;dm=0;w=0
    for d in range(1,len(l)):
        ll,rr,ww=color(l,r,d);pp,mm=components(ll,rr,t,harmonic)
        dp+=p-pp;dm+=m-mm;w+=ww
    return dp,dm,w,p,m,t

def optimize(q,steps,seed,harmonic=False):
    rng=random.Random(seed);best=None
    p=rng.sample(range(2*q),2*q)
    for i in range(q):p[i],p[q+i]=sorted((p[i],p[q+i]))
    cur=drift(p[:q],p[q:],harmonic)
    def score(z):return (z[0]+10*z[1])/max(1,z[2])
    for s in range(steps):
        a=p[:];i,j=rng.sample(range(2*q),2);a[i],a[j]=a[j],a[i]
        for k in {i%q,j%q}:a[k],a[q+k]=sorted((a[k],a[q+k]))
        z=drift(a[:q],a[q:],harmonic);tem=.001+.08*(1-s/steps)
        if score(z)<score(cur) or rng.random()<math.exp(min(0,(score(cur)-score(z))/tem)):
            p,cur=a,z
        if z[2] and (best is None or score(z)<best['ratio']):
            best=dict(ratio=score(z),left=a[:q],right=a[q:],drift=z)
    return dict(q=q,steps=steps,best=best)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('q',type=int);ap.add_argument('--steps',type=int,default=1000);ap.add_argument('--harmonic',action='store_true')
    args=ap.parse_args();print(optimize(args.q,args.steps,778+args.q,args.harmonic),flush=True)
