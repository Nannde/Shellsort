"""Fresh discovery tool, not a registered verifier or asymptotic proof."""
import itertools, math, argparse, random, json

HARMONIC=False
def deficit(a,b):
    return sum(1/k for k in range(b+1,b+a+1)) if HARMONIC else math.log1p(a/(1+b))

def field_value(left, right, cost=10, witness=False):
    q=len(left); n=2*q
    # t is the number of keys strictly below the threshold.
    previous=[0.0]*(n+1)
    parents=[]
    for i,(lv,rv) in enumerate(zip(left,right)):
        local=[]
        for t in range(n+1):
            if lv>=t:
                a=sum(t<=right[j]<lv for j in range(i,q))
                b=sum(right[j]<t for j in range(i,q))
                z=cost+deficit(a,b)
            elif rv<t:
                a=sum(rv<left[j]<t for j in range(i+1))
                b=sum(left[j]>=t for j in range(i+1))
                z=cost+deficit(a,b)
            else:
                z=0.0
            local.append(z)
        best=math.inf; at=0; current=[]; par=[]
        for t,z in enumerate(local):
            if previous[t]<best:
                best=previous[t]; at=t
            current.append(best+z); par.append(at)
        previous=current; parents.append(par)
    at=min(range(n+1),key=previous.__getitem__)
    value=previous[at]
    if not witness: return value
    thresholds=[]
    for i in range(q-1,-1,-1):
        thresholds.append(at); at=parents[i][at]
    return value,list(reversed(thresholds))

def color(left,right,d):
    left=list(left); right=list(right); w=0
    for i in range(len(left)-d):
        j=i+d
        if left[i]>right[j]:
            left[i],right[j]=right[j],left[i]; w+=1
    return left,right,w

def at_field(left,right,thresholds,cost=10):
    q=len(left); value=0.
    for i,t in enumerate(thresholds):
        if left[i]>=t:
            a=sum(t<=right[j]<left[i] for j in range(i,q))
            b=sum(right[j]<t for j in range(i,q))
            value+=cost+deficit(a,b)
        elif right[i]<t:
            a=sum(right[i]<left[j]<t for j in range(i+1))
            b=sum(left[j]>=t for j in range(i+1))
            value+=cost+deficit(a,b)
    return value

def fixed_optimal_drift(q,samples,seed):
    rng=random.Random(seed); low=math.inf; example=None
    for z in range(samples):
        p=rng.sample(range(2*q),2*q)
        left=[min(p[i],p[q+i]) for i in range(q)]
        right=[max(p[i],p[q+i]) for i in range(q)]
        value,t=field_value(left,right,witness=True)
        drop=0.;w=0
        for d in range(1,q):
            ll,rr,ww=color(left,right,d)
            drop+=value-at_field(ll,rr,t);w+=ww
        if w and drop/w<low:
            low=drop/w;example=dict(left=left,right=right,thresholds=t,value=value,drop=drop,w=w)
        if w and drop<0:break
    return dict(q=q,count=z+1,low=low,example=example)

def run(q, samples, seed):
    rng=random.Random(seed); n=2*q
    if samples==0:
        states=((p[:q],p[q:]) for p in itertools.permutations(range(n))
                if all(p[i]<p[q+i] for i in range(q)))
    else:
        def generate():
            for _ in range(samples):
                p=rng.sample(range(n),n)
                yield tuple(min(p[i],p[q+i]) for i in range(q)),tuple(max(p[i],p[q+i]) for i in range(q))
        states=generate()
    worst=math.inf; example=None; maxv=0; count=0; gates=0
    for left,right in states:
        count+=1; v=field_value(left,right); drop=0.; w=0
        maxv=max(maxv,v/q)
        for d in range(1,q):
            ll,rr,ww=color(left,right,d)
            drop+=v-field_value(ll,rr); w+=ww
        gates+=w
        if w and drop/w<worst:
            worst=drop/w
            example=dict(left=left,right=right,value=v,thresholds=field_value(left,right,witness=True)[1],drop=drop,w=w)
        if drop+1e-8<w:
            return dict(q=q,count=count,gates=gates,worst=worst,maxv=maxv,counterexample=example)
    return dict(q=q,count=count,gates=gates,worst=worst,maxv=maxv,example=example)

def search(q, steps, seed):
    rng=random.Random(seed); n=2*q; cache={}; measured=0
    def evaluate(p):
        nonlocal measured
        p=tuple(p)
        if p in cache:return cache[p]
        left,right=p[:q],p[q:]; v=field_value(left,right)
        drop=0.; w=0
        for d in range(1,q):
            ll,rr,ww=color(left,right,d)
            drop+=v-field_value(ll,rr); w+=ww
        measured+=1
        out=(drop/max(1,w),drop-w,drop,w,v)
        cache[p]=out
        return out
    def new_state():
        p=rng.sample(range(n),n)
        for i in range(q):
            if p[i]>p[q+i]:p[i],p[q+i]=p[q+i],p[i]
        return p
    p=new_state(); current=evaluate(p); best=current; witness=p[:]
    for step in range(steps):
        if step%1000==0:p=new_state();current=evaluate(p)
        candidate=p[:]; v=rng.randrange(n-1)
        i,j=candidate.index(v),candidate.index(v+1)
        if abs(i-j)==q:continue
        candidate[i],candidate[j]=candidate[j],candidate[i]
        z=evaluate(candidate)
        temperature=0.1*(1-(step%1000)/1000)
        if z[0]<current[0] or rng.random()<math.exp(min(0,(current[0]-z[0])/max(.001,temperature))):
            p=candidate;current=z
        if z[3] and z[0]<best[0]:best=z;witness=candidate[:]
        if z[1]<-1e-8:break
    return dict(q=q,measured=measured,best=best,left=witness[:q],right=witness[q:],thresholds=field_value(witness[:q],witness[q:],witness=True)[1])

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('q',type=int)
    parser.add_argument('--samples',type=int,default=0); parser.add_argument('--seed',type=int,default=19019)
    parser.add_argument('--search',type=int,default=0)
    parser.add_argument('--fixed',action='store_true')
    parser.add_argument('--harmonic',action='store_true')
    args=parser.parse_args()
    HARMONIC=args.harmonic
    out=fixed_optimal_drift(args.q,args.samples,args.seed) if args.fixed else (search(args.q,args.search,args.seed) if args.search else run(args.q,args.samples,args.seed))
    print(json.dumps(out,ensure_ascii=False))
