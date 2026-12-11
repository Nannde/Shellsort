"""Fresh discovery: balanced prefix-L/suffix-R threshold field."""
import random, json, argparse, itertools, math
from scratch_root_oct19_variational_threshold_probe import at_field

def field(l,r):
    q=len(l);out=[]
    for i in range(q):
        z=sorted(l[:i]+r[i:])
        # i-th zero-based selected key, just below that key.
        out.append(z[i])
    assert all(a<=b for a,b in zip(out,out[1:]))
    return out

def run(q,count,seed):
    rng=random.Random(seed);best=(-1,None)
    for _ in range(count):
        p=rng.sample(range(2*q),2*q)
        l=[min(p[i],p[q+i]) for i in range(q)]
        r=[max(p[i],p[q+i]) for i in range(q)]
        t=field(l,r);v=at_field(l,r,t,cost=0)/q
        if v>best[0]:best=(v,dict(left=l,right=r,field=t))
    return dict(q=q,count=count,best=best)

def check(l,r):
    q=len(l);t=field(l,r)+[math.inf];hl=lr=0.
    for i in range(q):
        m=sum(v<t[i] for v in r[i:])
        assert m==sum(v>=t[i] for v in l[:i])
        if l[i]>=t[i]:
            d=sum(v<l[i] for v in r[i:]);a=sum(v>=l[i] for v in l[:i])
            e=next(k for k in range(i+1,q+1) if t[k]>l[i])
            assert d-m<=d-a<=e-i
            hl+=math.log((d+1)/(m+1))
        elif r[i]<t[i]:
            n=sum(v>=t[i] for v in l[:i+1])
            assert n==m and sum(v<t[i] for v in r[i+1:])==n-1
            d=sum(v>r[i] for v in l[:i+1]);c=sum(v<r[i] for v in r[i:])
            f=max(k for k in range(i) if t[k]<=r[i])
            assert d-n<=d-c-1<=i-f-1
            lr+=math.log((d+1)/(n+1))
    assert hl<=q+1e-9 and lr<=q+1e-9
    return hl,lr

def verify(seed):
    rng=random.Random(seed);count=0;maxratio=0.
    for p in itertools.permutations(range(8)):
        l,r=list(p[:4]),list(p[4:])
        if all(a<b for a,b in zip(l,r)):
            z=check(l,r);count+=1;maxratio=max(maxratio,sum(z)/4)
    for q in [8,16,32,64,128,256]:
        for _ in range(100):
            p=rng.sample(range(2*q),2*q)
            l=[min(p[i],p[q+i]) for i in range(q)]
            r=[max(p[i],p[q+i]) for i in range(q)]
            z=check(l,r);count+=1;maxratio=max(maxratio,sum(z)/q)
    return dict(checked=count,max_actual_fee_per_q=maxratio,failed=0)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('q',type=int)
    p.add_argument('--count',type=int,default=1000);p.add_argument('--seed',type=int,default=191019729)
    p.add_argument('--verify',action='store_true')
    a=p.parse_args();print(json.dumps(verify(a.seed) if a.verify else run(a.q,a.count,a.seed)))
