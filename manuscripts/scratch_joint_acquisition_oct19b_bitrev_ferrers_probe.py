"""Fresh discovery only: fixed dyadic bit-reversal Ferrers color priority."""
import random, math, argparse, json

def colors(q):
    bits=(q-1).bit_length()
    return sorted(range(1,q),key=lambda d:int(f'{d:0{bits}b}'[::-1],2))

def service(l,r,order):
    l=l[:];r=r[:];cost=0
    for d in order:
        for i in range(len(l)-d):
            j=i+d
            if l[i]>r[j]:l[i],r[j]=r[j],l[i];cost+=1
    return cost

def run(q,steps,seed):
    rng=random.Random(seed);order=colors(q);p=rng.sample(range(2*q),2*q)
    def normalize(z):
        return [min(z[i],z[q+i]) for i in range(q)]+[max(z[i],z[q+i]) for i in range(q)]
    p=normalize(p);score=service(p[:q],p[q:],order);best=score;witness=p[:]
    for step in range(steps):
        if step%1000==0:p=normalize(rng.sample(range(2*q),2*q));score=service(p[:q],p[q:],order)
        z=p[:]
        if rng.randrange(2):
            v=rng.randrange(2*q-1);a,b=z.index(v),z.index(v+1)
            if abs(a-b)==q:continue
            z[a],z[b]=z[b],z[a]
        else:
            a,b=rng.sample(range(2*q),2);z[a],z[b]=z[b],z[a];z=normalize(z)
        value=service(z[:q],z[q:],order)
        temp=1.5*(1-(step%1000)/1000)
        if value>score or rng.random()<math.exp(min(0,(value-score)/max(.01,temp))):p=z;score=value
        if value>best:best=value;witness=z[:]
    return dict(q=q,steps=steps,cost=best,per_q=best/q,per_q_log2q=best/q/math.log2(q),left=witness[:q],right=witness[q:])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('q',type=int);p.add_argument('--steps',type=int,default=10000);p.add_argument('--seed',type=int,default=191019730)
    a=p.parse_args();print(json.dumps(run(a.q,a.steps,a.seed)))
