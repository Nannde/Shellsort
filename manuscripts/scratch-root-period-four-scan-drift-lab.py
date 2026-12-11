"""Mutable macro-group search for a growing signed-drift counterfamily."""
from itertools import permutations
from pathlib import Path
import json
import random


def step(x,q):
    y=list(x);w=c=0
    for i in range(q,len(y)):
        key=y[i];j=i
        while j>=q:
            c+=1
            if y[j-q]<key:break
            y[j]=y[j-q];j-=q;w+=1
        y[j]=key
    return y,w,c


def tail(x):
    y,r,_=step(x,2);_,s,_=step(y,1)
    return r+s


def source(t,p):
    return [p[j]*t+a for layer in [0,4] for a in range(t) for j in range(layer,layer+4)]


def admissible(p):
    return all(p[r]<p[4+r] and p[r]<p[4+(r+1)%4] for r in range(4))


def main():
    rows=[];count=0
    for p in permutations(range(8)):
        if not admissible(p):continue
        count+=1;values=[]
        for t in [2,3,4]:
            x=source(t,p);y,w,c=step(x,4*t-1)
            assert all(x[i]<x[i+g] for g in [4*t,4*t+1] for i in range(8*t-g))
            values.append((tail(y)-tail(x),w,c))
        twiceA=values[2][0]-2*values[1][0]+values[0][0]
        if twiceA>0:
            rows.append(dict(p=p,values=values,twiceQuadraticCoefficient=twiceA))
    rows.sort(key=lambda r:(r['twiceQuadraticCoefficient'],r['values'][-1][0]),reverse=True)
    output=dict(patternsChecked=count,positivePatterns=len(rows),best=rows[:20])
    Path('scratch-root-period-four-scan-drift-lab.json').write_text(json.dumps(output,indent=2),encoding='utf-8')
    print(json.dumps(output))


def large_period():
    rng=random.Random(366061);rows=[]
    for d in [6,8,12]:
        pred=[set() for _ in range(2*d)]
        for r in range(d):
            pred[d+r].add(r);pred[d+(r+1)%d].add(r)
        best=None;positive=0
        for attempt in range(3000):
            selected=set();remain=set(range(2*d));p=[None]*(2*d)
            for rank in range(2*d):
                v=rng.choice([j for j in sorted(remain) if pred[j]<=selected])
                p[v]=rank;selected.add(v);remain.remove(v)
            gains=[];fees=[]
            for t in [3,4,5]:
                x=[p[j]*t+a for layer in [0,d] for a in range(t) for j in range(layer,layer+d)]
                y,w,c=step(x,d*t-1);gains.append(tail(y)-tail(x));fees.append((w,c))
            dd=gains[2]-2*gains[1]+gains[0]
            if dd>0:positive+=1
            key=(dd,gains[-1])
            if best is None or key>(best['twiceQuadraticCoefficient'],best['gains'][-1]):
                best=dict(d=d,p=p,gains=gains,fees=fees,twiceQuadraticCoefficient=dd)
        row=dict(patterns=3000,positivePatterns=positive,best=best);rows.append(row)
        print(json.dumps(row),flush=True)
    Path('scratch-root-larger-period-scan-drift-lab.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')


if __name__=='__main__':
    main()
    large_period()
