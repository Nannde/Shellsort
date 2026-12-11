"""Exploratory actual network optimization; UNKNOWN is never an upper bound."""
import random, json, sys
from pathlib import Path
import z3

def order(H):
    if H==1: return [0]
    p=order(H//2)
    return [2*d for d in p]+[2*d+1 for d in p]

def run(x,H):
    a=list(x);w=0;by=[]
    for d in order(H):
        z=0
        for i in range(H-d):
            j=H+i+d
            if a[i]>a[j]:a[i],a[j]=a[j],a[i];z+=1
        by.append(z);w+=z
    return w,by

def probe(H,seed=476):
    rng=random.Random(seed);best=-1;bx=None
    for restart in range(40):
        x=list(range(2*H));rng.shuffle(x);w=run(x,H)[0]
        for t in range(2000):
            i,j=rng.sample(range(2*H),2)
            x[i],x[j]=x[j],x[i];v=run(x,H)[0]
            if v>=w or rng.random()<0.008:w=v
            else:x[i],x[j]=x[j],x[i]
            if w>best:best=w;bx=x[:]
    print(json.dumps(dict(H=H,kind='literal lower witness',W=best,x=bx,by=run(bx,H)[1])),flush=True)
    s=z3.Solver();s.set(timeout=15000)
    init=[z3.Int(f'x_{i}') for i in range(2*H)]
    s.add(z3.Distinct(init),*[z3.And(v>=0,v<2*H) for v in init])
    a=init[:];sw=[];t=0
    for d in order(H):
        for i in range(H-d):
            j=H+i+d;c=z3.Bool(f'sw_{t}');lo=z3.Int(f'lo_{t}');hi=z3.Int(f'hi_{t}')
            s.add(c==(a[i]>a[j]),lo==z3.If(c,a[j],a[i]),hi==z3.If(c,a[i],a[j]))
            a[i],a[j]=lo,hi;sw.append(z3.If(c,1,0));t+=1
    threshold=best+1
    s.add(z3.Sum(sw)>=threshold)
    result=s.check()
    out=dict(H=H,threshold=threshold,status=str(result),timeout_ms=15000)
    if result==z3.sat:
        model=s.model();x=[model.eval(v).as_long() for v in init]
        out.update(x=x,W=run(x,H)[0],by=run(x,H)[1])
    print(json.dumps(out),flush=True)
    return out

if __name__=='__main__':
    results=[probe(int(v)) for v in sys.argv[1:]]
    Path('scratch-root-bitreversal-joint-budget-probe.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
