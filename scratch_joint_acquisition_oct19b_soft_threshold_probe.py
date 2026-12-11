"""Fresh discovery only: full path partition threshold potential."""
import random,math,json,argparse
from scratch_root_oct19_variational_threshold_probe import color

def lse(a,b):
    if a==-math.inf:return b
    if b==-math.inf:return a
    z=max(a,b);return z+math.log(math.exp(a-z)+math.exp(b-z))

def logz(l,r,base=10,beta=1,harmonic=False):
    q=len(l);n=2*q;prev=[0.]+[-math.inf]*n;H=[0.]
    for a in range(1,q+1):H.append(H[-1]+1/a)
    for i in range(q):
        curr=[];prefix=-math.inf
        for t in range(n+1):
            prefix=lse(prefix,prev[t]);fee=0.
            if l[i]>=t:
                d=sum(v<l[i] for v in r[i:]);m=sum(v<t for v in r[i:])
                fee=base+(H[d]-H[m] if harmonic else math.log((d+1)/(m+1)))
            elif r[i]<t:
                d=sum(v>r[i] for v in l[:i+1]);m=sum(v>=t for v in l[:i+1])
                fee=base+(H[d]-H[m] if harmonic else math.log((d+1)/(m+1)))
            curr.append(prefix-beta*fee)
        prev=curr
    out=-math.inf
    for z in prev:out=lse(out,z)
    return out

def run(q,count,seed,base,beta,harmonic):
    rng=random.Random(seed);worst=(math.inf,None)
    for z in range(count):
        p=rng.sample(range(2*q),2*q);l=[min(p[i],p[q+i]) for i in range(q)];r=[max(p[i],p[q+i]) for i in range(q)]
        before=logz(l,r,base,beta,harmonic);gain=0.;w=0
        for d in range(1,q):
            a,b,k=color(l,r,d);gain+=logz(a,b,base,beta,harmonic)-before;w+=k
        if w and gain/w<worst[0]:worst=(gain/w,dict(left=l,right=r,gain=gain,w=w))
        if w and gain<0:break
    return dict(q=q,checked=z+1,base=base,beta=beta,harmonic=harmonic,worst=worst)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('q',type=int);p.add_argument('--count',type=int,default=100)
    p.add_argument('--seed',type=int,default=191019731);p.add_argument('--base',type=float,default=10);p.add_argument('--beta',type=float,default=1);p.add_argument('--harmonic',action='store_true')
    a=p.parse_args();print(json.dumps(run(a.q,a.count,a.seed,a.base,a.beta,a.harmonic)))
