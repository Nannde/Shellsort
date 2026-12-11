"""Unregistered optimization diagnostic at one fixed exponential parameter."""
import random,math,json
from pathlib import Path
from scratch_root_binary_partition_extremal_probe import profile

def main():
    rng=random.Random(4801);results=[]
    for h in range(5,10):
        m=2**h-1;pool=list(range(3,2*m,2));bound=3**h
        best=-1;bw=None
        # Scale all rational half-partition terms by 2**maxA for exact
        # witness comparisons at the end; float guides only candidate search.
        for restart in range(18):
            current=(set(2**k-1 for k in range(2,h+1)) if restart==0
                     else set(rng.sample(pool,rng.randrange(2,min(18,len(pool))+1))))
            word=tuple(sorted(current,reverse=True))+(1,)
            value=sum(2.0**-a for a in profile(m,word))
            for step in range(1800):
                new=set(current)
                if rng.random()<.25 and new:
                    g=rng.choice(tuple(new));new.remove(g)
                    gg=g+rng.choice((-4,-2,2,4))
                    if gg in pool:new.add(gg)
                else:
                    g=rng.choice(pool)
                    if g in new:new.remove(g)
                    else:new.add(g)
                ww=tuple(sorted(new,reverse=True))+(1,)
                val=sum(2.0**-a for a in profile(m,ww))
                temp=(1.5**h)*.006*(1-step/1800)+1e-6
                if val>=value or rng.random()<math.exp(min(0,(val-value)/temp)):
                    current=new;word=ww;value=val
                if value>best:best=value;bw=word
                if best>(1.5**h)+1e-9:
                    A=profile(m,bw);den=max(max(A),h)
                    num=sum(2**(den-a) for a in A)
                    assert num>3**h*2**(den-h)
                    result=dict(h=h,status="EXACT COUNTEREXAMPLE",num=num,den_exp=den,word=bw)
                    print(json.dumps(result),flush=True);results.append(result)
                    Path("scratch-root-binary-half-partition-probe.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
                    return
        result=dict(h=h,best=best,bound=1.5**h,word=bw,status="finite only")
        print(json.dumps(result),flush=True);results.append(result)
    Path("scratch-root-binary-half-partition-probe.json").write_text(json.dumps(results,indent=2),encoding="utf-8")

if __name__=="__main__":main()
