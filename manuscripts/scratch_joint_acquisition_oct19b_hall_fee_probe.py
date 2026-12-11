"""Fresh exact Hall-capacity fee evaluator and literal color diagnostic."""
import random,math,json,argparse
from scratch_root_oct19_variational_threshold_probe import color
from scratch_route_transport_oct19b_signed_clique_phi import potential as pi

def capacities(l,r):
    q=len(l);out=[]
    for v in range(2*q+1):
        high=[a>=v for a in l];low=[a<v for a in r]
        z=sum(low);best=z
        for i in range(q):z+=high[i]-low[i];best=min(best,z)
        out.append(best)
    return out

def source_fee(l,r):
    q=len(l);nu=capacities(l,r);out=0.
    for i in range(q):
        d=sum(a<l[i] for a in r[i:])
        if d:assert nu[l[i]]>0;out+=math.log1p(d/nu[l[i]])
    return out

def fee(l,r):
    q=len(l);n=2*q
    return source_fee(l,r)+source_fee([n-1-a for a in reversed(r)],[n-1-a for a in reversed(l)])

def run(q,count,seed):
    rng=random.Random(seed);worst=(math.inf,None);maxratio=0.
    for z in range(count):
        p=rng.sample(range(2*q),2*q);l=[min(p[i],p[q+i]) for i in range(q)];r=[max(p[i],p[q+i]) for i in range(q)]
        before=fee(l,r);assert before<=(2*math.log(2)+4)*q+1e-8
        assert source_fee(l,r)<=q*math.log(2)+pi(l,r)+1e-8
        maxratio=max(maxratio,before/q);drop=0.;w=0
        for d in range(1,q):
            a,b,k=color(l,r,d);drop+=before-fee(a,b);w+=k
        if w and drop/w<worst[0]:worst=(drop/w,dict(left=l,right=r,value=before,drop=drop,w=w))
        if w and drop<0:break
    return dict(q=q,checked=z+1,maxfee_per_q=maxratio,worst=worst)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('q',type=int);p.add_argument('--count',type=int,default=100)
    p.add_argument('--seed',type=int,default=191019734)
    a=p.parse_args();print(json.dumps(run(a.q,a.count,a.seed)))
