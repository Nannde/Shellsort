"""Finite search only: binary fine-retained far q-inversions versus d-loss."""
import json,math,random,time
from pathlib import Path
from verify_agent_fixed_lag_weighted_contraction_61 import sort_gap

def I(x,d):
    zeros=[0]*d;value=0
    for i in range(len(x)-1,-1,-1):
        if x[i]:value+=zeros[i%d]
        else:zeros[i%d]+=1
    return value

def far(x,q):
    z=0
    for a in range(min(q,len(x))):
        c=x[a::q];ones=0
        for j,v in enumerate(c):
            if j>=3:ones+=c[j-3]
            if not v:z+=ones
    return z

def metrics(x,d,q):
    y=sort_gap(x,q);drop=I(x,d)-I(y,d);f=far(x,q)
    assert drop>=0
    return drop,f

def ideals(n,p,h):
    x=[0]*n
    def rec(i):
        if i==n:yield x[:];return
        forced=any(i>=g and x[i-g] for g in (p,h))
        if not forced:
            x[i]=0;yield from rec(i+1)
        x[i]=1;yield from rec(i+1)
    yield from rec(0)

def main():
    start=time.monotonic();rng=random.Random(2026101168);best=None;rows=[];witnesses=[]
    n=24;d=4;p=9;h=7;q=5;count=0;nonzero=0;ratio=None
    for x in ideals(n,p,h):
        drop,f=metrics(x,d,q);count+=1
        if f:
            nonzero+=1;r=drop/f
            if ratio is None or r<ratio:ratio=r
            if best is None or r<best['ratio']:
                best=dict(ratio=r,d=d,n=n,p=p,h=h,q=q,drop=drop,far=f,x=x)
            if drop==0:witnesses.append(best)
    rows.append(dict(mode='exhaustive',d=d,n=n,p=p,h=h,q=q,arrays=count,far_positive=nonzero,min_drop_per_far=ratio))
    for d,q,n in ((4,5,40),(4,9,60),(8,9,64),(8,17,112),(16,17,128),(4,129,520),(8,257,1032),(16,513,2056)):
        p=q+d;h=q+2;assert 3*q-h>=2*(p-q)
        local=None;trials=0
        for restart in range(12):
            # Each random forward closed bit choice is a retained binary ideal.
            x=[0]*n
            for i in range(n):x[i]=int(any(i>=g and x[i-g] for g in (p,h)) or rng.random()<rng.uniform(.05,.7))
            drop,f=metrics(x,d,q)
            coefficient=(2.0 if restart%3==0 else 1.0 if restart%3==1 else .25)
            score=f-coefficient*drop
            for step in range(3500):
                i=rng.randrange(n);old=x[i]
                if old:
                    if any(i>=g and x[i-g] for g in (p,h)):continue
                else:
                    if any(i+g<n and not x[i+g] for g in (p,h)):continue
                x[i]=1-old;nd,nf=metrics(x,d,q);ns=nf-coefficient*nd;trials+=1
                temperature=max(.05,1.5*(1-step/3500))
                accept=ns>=score or rng.random()<math.exp(max(-700,(ns-score)/temperature))
                if accept:drop,f,score=nd,nf,ns
                else:x[i]=old
                if f:
                    r=drop/f
                    if local is None or r<local:local=r
                    if best is None or r<best['ratio']:
                        best=dict(ratio=r,d=d,n=n,p=p,h=h,q=q,drop=drop,far=f,x=x[:])
                    if drop==0:
                        witnesses.append(dict(d=d,n=n,p=p,h=h,q=q,drop=drop,far=f,x=x[:]));break
        row=dict(mode='local-search',d=d,n=n,p=p,h=h,q=q,evaluated_flips=trials,min_drop_per_far=local)
        rows.append(row);print(row,flush=True)
    audit=dict(seed=2026101168,scope='finite evidence only',rows=rows,best=best,zero_drop_far_witnesses=witnesses,
               seconds=time.monotonic()-start)
    Path('scratch-agent-long-inversion-drop-search-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(dict(best={k:v for k,v in best.items() if k!='x'},zero_drop_far_witnesses=len(witnesses),seconds=audit['seconds']))

if __name__=='__main__':main()
