"""Fresh initial-field construction discovery; no registered verifier imports."""
import math, random, argparse

def sweep_field(left, right, quantile=0.5):
    q=len(left)
    p=max(0,min(q-1,int(quantile*q)))
    cuts=[]
    for i in range(q):
        pool=sorted(right[:i]+left[i:])
        cuts.append(pool[p]+0.5)
    return cuts

def fee(left,right,cuts):
    q=len(left); total=0.; mistakes=0
    for i,t in enumerate(cuts):
        if left[i]>t:
            a=sum(t<right[j]<left[i] for j in range(i,q))
            m=sum(right[j]<t for j in range(i,q))
        elif right[i]<t:
            a=sum(right[i]<left[j]<t for j in range(i+1))
            m=sum(left[j]>t for j in range(i+1))
        else:
            continue
        mistakes+=1; total+=math.log1p(a/(m+1))
    return total,mistakes

def random_state(q,rng):
    a=list(range(2*q));rng.shuffle(a)
    pairs=[sorted(a[2*i:2*i+2]) for i in range(q)]
    return [p[0] for p in pairs],[p[1] for p in pairs]

def optimize(q,steps,seed):
    rng=random.Random(seed);left,right=random_state(q,rng)
    def score(l,r):return fee(l,r,sweep_field(l,r))[0]
    z=score(left,right);best=(z,left[:],right[:]);accepted=0
    for step in range(steps):
        newl=left[:];newr=right[:]
        i,j=rng.sample(range(2*q),2)
        a=newl+newr;a[i],a[j]=a[j],a[i]
        newl,newr=a[:q],a[q:]
        for k in {i%q,j%q}:
            if newl[k]>newr[k]:newl[k],newr[k]=newr[k],newl[k]
        nz=score(newl,newr)
        temperature=.02+.2*(1-step/steps)
        if nz>=z or rng.random()<math.exp(max(-700,(nz-z)/temperature)):
            z,left,right=nz,newl,newr;accepted+=1
            if z>best[0]:best=(z,left[:],right[:])
    return {'q':q,'phi':best[0],'ratio':best[0]/q,'left':best[1],'right':best[2]}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--steps',type=int,default=2000)
    ap.add_argument('--q',type=int,nargs='+',default=[8,16,32]);args=ap.parse_args()
    for q in args.q:
        result=optimize(q,args.steps,70+q)
        print(result,flush=True)
