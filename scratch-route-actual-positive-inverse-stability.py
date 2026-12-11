"""Fresh finite exploration of quantitative finite Euclidean inverse lock.
No imports of old verifiers, no assertion of asymptotic upper bound.
"""
from itertools import permutations
from fractions import Fraction
import random

def held(x,g):
    return all(x[i]<x[i+g] for i in range(len(x)-g))

def sortgap(x,g):
    y=list(x);w=0
    for i in range(g,len(y)):
        a=y[i];j=i
        while j>=g and y[j-g]>a:
            y[j]=y[j-g];j-=g;w+=1
        y[j]=a
    return tuple(y),w

def inv(x,g):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+g,len(x),g))

def run(n,exhaustive=True,matching=False):
    worst={};bad=[]
    rng=random.Random(6541+n)
    sources=(permutations(range(n)) if exhaustive else
             (rng.sample(range(n),n) for _ in range(10000)))
    for x0 in sources:
        for R in range(1,n-1):
            x=x0 if exhaustive else sortgap(x0,R)[0]
            if not held(x,R):continue
            for g in range(R+1,n):
                if matching and not(held(x,2*g) and held(x,3*g)):continue
                y,w=sortgap(x,g)
                if not w:continue
                v=inv(y,g-R)
                assert v
                ratio=Fraction(w,v)
                old=worst.get((R,g))
                if old is None or ratio>old[0]:worst[R,g]=(ratio,x,y,w,v)
                if w*R>v*g:bad.append((R,g,x,y,w,v))
    rows=sorted((r,R,g,x,y,w,v) for (R,g),(r,x,y,w,v) in worst.items())
    print(dict(n=n,exhaustive=exhaustive,matching=matching,maxima=rows[-8:],
               bad_g_over_R=bad[:1]),flush=True)

if __name__=='__main__':
    import sys
    for n in map(int,sys.argv[1:] or ['6','7','8','9','15','25']):run(n,n<=9,True)
