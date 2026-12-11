"""Fresh actual full-support word probes, allowing arbitrarily many scans.

All gaps 2,...,N-1 appear once in the chosen fixed priority, then1.
Move-only exploratory data; no average-to-worst inference is made.
"""
import argparse
import json
from random import Random
import math


def moves(x,word):
    a=x.copy()
    w=0
    for g in word:
        for i in range(g,len(a)):
            v=a[i]
            j=i
            while j>=g and a[j-g]>v:
                a[j]=a[j-g]
                j-=g
                w+=1
            a[j]=v
    assert a==sorted(x)
    return w


def trial(n,reps):
    rng=Random(2026101927+n)
    inputs={'reverse':list(reversed(range(n))),
            'random':rng.sample(range(n),n),
            'rotated':list(range(n//2,n))+list(range(n//2))}
    result={}
    for name,x in inputs.items():
        vals=[]
        for _ in range(reps):
            word=list(range(2,n))
            rng.shuffle(word)
            word.append(1)
            vals.append(moves(x,word))
        result[name]=dict(mean=sum(vals)/reps,
                          mean_over_nlog=sum(vals)/(reps*n*math.log2(n)),
                          worst_sample=max(vals))
    return dict(n=n,repetitions=reps,fees=result)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--ns',type=int,nargs='+',default=[32,64,128,256,512])
    ap.add_argument('--reps',type=int,default=30)
    args=ap.parse_args()
    for n in args.ns:
        print(json.dumps(trial(n,args.reps)),flush=True)
