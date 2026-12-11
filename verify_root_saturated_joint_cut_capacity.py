"""Independent actual capacities, count drops, energy and clipping witness.

No constructor/kernel/previous verifier import. The proof is analytic
count monotonicity and common-prefix threshold summation.
"""
from itertools import permutations,combinations
from pathlib import Path
import random
import json


def counts(x,u,v,s,t):
    return sum(a>=v for a in x[:s+1]),sum(a<=u for a in x[t:])


def capacity(x,u,v,s,t):return min(counts(x,u,v,s,t))


def main():
    rng=random.Random(36120261014)
    stats=dict(actualCountMonotonicityChecks=0,exactCrossingCapacityPayments=0,
               wholeWordCapacityChecks=0,allRankPhysicalCutIdentities=0,
               jointQuadraticEnergyIdentities=0,allGridPhaseRankSpanPayments=0,
               reversalOverchargeFamilies=0,properNodeClippingCounterexamples=0,
               actualSingleCutTemporalVariationFamilies=0,
               actualPointwiseCapacityLossChecks=0)
    for n in range(2,7):
        rects=list(combinations(range(n),2))
        for x in permutations(range(n)):
            energy=0
            for h in range(1,n):
                total=sum(capacity(x,r-1,r,h-1,h) for r in range(1,n))
                psi=sum(x[:h])-h*(h-1)//2
                assert total==psi>=0;energy+=psi
                stats['allRankPhysicalCutIdentities']+=1
            assert 2*energy==sum((a-i)**2 for i,a in enumerate(x))
            stats['jointQuadraticEnergyIdentities']+=1
            for i,j in rects:
                H=x[i];L=x[j]
                if H<L:continue
                y=list(x);y[i],y[j]=y[j],y[i]
                # All rectangle coordinates for small N; a spread of true
                # coordinates for larger exhaustive permutation domains.
                choices=[(*r,*p) for r in rects for p in rects] if n<=4 else [(*rng.choice(rects),*rng.choice(rects)) for _ in range(5)]
                for u,v,s,t in choices:
                    A,B=counts(x,u,v,s,t);C,D=counts(y,u,v,s,t)
                    assert C<=A and D<=B
                    crossed=int(L<=u<v<=H and i<=s<t<=j)
                    assert min(A,B)-min(C,D)>=crossed
                    if crossed:
                        assert (C,D)==(A-1,B-1)
                        assert min(A,B)-min(C,D)==1
                        stats['exactCrossingCapacityPayments']+=1
                    stats['actualCountMonotonicityChecks']+=1
                q=j-i
                for phase in range(q):
                    cuts=[h for h in range(1,n) if h%q==phase]
                    loss=sum(capacity(x,r-1,r,h-1,h)-capacity(y,r-1,r,h-1,h)
                             for h in cuts for r in range(1,n))
                    assert loss==H-L
                    stats['allGridPhaseRankSpanPayments']+=1
    for trial in range(100):
        n=rng.randrange(4,23);x=rng.sample(range(n),n)
        u,v=rng.choice(list(combinations(range(n),2)));s,t=rng.choice(list(combinations(range(n),2)))
        entry=capacity(x,u,v,s,t);paid=0
        for q in [rng.randrange(1,n+4) for _ in range(12)]+[1,3,1]:
            for e in range(q,n):
                j=e
                while j>=q and x[j-q]>x[j]:
                    H=x[j-q];L=x[j];i=j-q
                    paid+=int(L<=u<v<=H and i<=s<t<=j)
                    before=capacity(x,u,v,s,t)
                    x[i],x[j]=x[j],x[i]
                    assert capacity(x,u,v,s,t)<=before
                    assert paid+capacity(x,u,v,s,t)<=entry
                    j-=q
            stats['wholeWordCapacityChecks']+=1
        assert x==list(range(n)) and capacity(x,u,v,s,t)==0
    for n in range(3,101):
        x=list(reversed(range(n)));y=x[:];y[0],y[-1]=y[-1],y[0];q=n-1
        for phase in range(q):
            cuts=[h for h in range(1,n) if h%q==phase]
            loss=sum(capacity(x,r-1,r,h-1,h)-capacity(y,r-1,r,h-1,h)
                     for h in cuts for r in range(1,n))
            assert loss==n-1
        stats['reversalOverchargeFamilies']+=1
    x=[3,0,2,1];y=[2,0,3,1]
    clipped=lambda z:min(int(z[0]==2),int(z[3]==1))
    assert (clipped(x),clipped(y))==(0,1)
    assert capacity(x,1,2,0,3)==capacity(y,1,2,0,3)==1
    stats['properNodeClippingCounterexamples']+=1
    def tv(f):return sum(abs(f[i+1]-f[i]) for i in range(len(f)-1))
    # Literal same-input full descending histories. No analytic-state
    # implementation imported; each complete loss comes from true arrays.
    for k in range(1,65):
        n=2*k;h=k;x=list(range(k,n))+list(range(k))
        initial=[capacity(x,r-1,r,h-1,h) if 0<r<n else 0 for r in range(n+1)]
        assert initial==[min(r,n-r) for r in range(n+1)]
        summed=[0]*(n+1);action=0
        for q in range(n-1,0,-1):
            previous=x[:]
            before=[capacity(x,r-1,r,h-1,h) if 0<r<n else 0 for r in range(n+1)]
            W=0
            for e in range(q,n):
                j=e
                while j>=q and x[j-q]>x[j]:
                    assert j-q<h<=j and x[j-q]-x[j]==1
                    x[j-q],x[j]=x[j],x[j-q];j-=q;W+=1
            after=[capacity(x,r-1,r,h-1,h) if 0<r<n else 0 for r in range(n+1)]
            f=[a-b for a,b in zip(before,after)]
            assert all(v in [0,1] for v in f) and sum(f)==W==min(q,n-q)
            assert tv(f)==2*W
            for r in range(1,n):
                # Direct complete-pass threshold import, separate from cap.
                assert f[r]==sum(z<r for z in x[:h])-sum(z<r for z in previous[:h])
                stats['actualPointwiseCapacityLossChecks']+=1
            action+=tv(f);summed=[a+b for a,b in zip(summed,f)]
        assert x==list(range(n)) and summed==initial
        assert action==2*k*k and tv(initial)==2*k and max(initial)==k
        stats['actualSingleCutTemporalVariationFamilies']+=1
    audit=dict(scope='Linear per-rectangle saturated joint count payment, full sum rank-span overcharge and proper-node clipping limit; NOT a small whole-word complexity upper.',
               **stats)
    Path('scratch-root-saturated-joint-cut-capacity-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit),flush=True)


if __name__=='__main__':main()
