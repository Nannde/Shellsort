"""Unregistered finite exploration; conjecture is never returned as a theorem."""
import random,math,json
from pathlib import Path

def profile(m,word):
    cur=list(range(m+1));A=[0]*(m+1)
    for q in word:
        r=(q-1)//2
        for e,s in enumerate(cur):
            d=(s+r)//q
            cur[e]=(-1 if d%2 else 1)*(s-q*d);A[e]+=abs(d)
    assert not any(cur)
    return A

def score(m,word,t):
    A=profile(m,word)
    return sum(t**c for c in A)

def main():
    rng=random.Random(480)
    results=[]
    for h in range(4,9):
        m=2**h-1;pool=list(range(3,2*m,2))
        baseline=set(2**k-1 for k in range(2,h+1))
        for t in (0.25,0.5,0.75,0.95):
            bound=(1+t)**h;best=-1;bw=None
            for restart in range(10):
                current=set(baseline) if restart==0 else set(rng.sample(pool,rng.randrange(1,min(16,len(pool))+1)))
                word=tuple(sorted(current,reverse=True))+(1,)
                value=score(m,word,t)
                for step in range(1100):
                    new=set(current)
                    g=rng.choice(pool)
                    if g in new:new.remove(g)
                    else:new.add(g)
                    ww=tuple(sorted(new,reverse=True))+(1,)
                    v=score(m,ww,t)
                    temp=bound*0.01*(1-step/1100)+0.00001
                    if v>=value or rng.random()<math.exp(min(0,(v-value)/temp)):
                        current=new;word=ww;value=v
                    if value>best:best=value;bw=word
                    if best>bound+1e-8:
                        out=dict(h=h,m=m,t=t,best=best,bound=bound,word=bw,status="COUNTEREXAMPLE")
                        print(json.dumps(out),flush=True);results.append(out)
                        Path("scratch-root-binary-partition-extremal-probe.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
                        return
            out=dict(h=h,m=m,t=t,best=best,bound=bound,word=bw,status="finite search only")
            print(json.dumps(out),flush=True);results.append(out)
    Path("scratch-root-binary-partition-extremal-probe.json").write_text(json.dumps(results,indent=2),encoding="utf-8")

if __name__=="__main__":main()
