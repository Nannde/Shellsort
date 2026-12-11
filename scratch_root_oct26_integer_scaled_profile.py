"""Exact rational profile search using common-denominator integer arithmetic.

Same event/min-plus action space as Profile; no finite-grid approximation,
resource assumption, or asymptotic claim. Search policies remain heuristic.
"""
from bisect import bisect_right
from fractions import Fraction as F
from math import gcd
import json
import argparse
import time


class IntProfile:
    def __init__(self,D=1,starts=(0,),values=(0,)):
        self.D=D
        self.starts=tuple(starts)
        self.values=tuple(values)

    def value(self,s):
        j,r=divmod(s,self.D)
        return self.values[bisect_right(self.starts,r)-1]+j*self.D

    def scaled(self,k):
        return IntProfile(k*self.D,tuple(k*s for s in self.starts),
                          tuple(k*v for v in self.values))

    def normalize(self):
        g=self.D
        for a,b in zip(self.starts,self.values):
            g=gcd(g,gcd(a,b))
            if g==1:
                return self
        return IntProfile(self.D//g,tuple(a//g for a in self.starts),
                          tuple(b//g for b in self.values))

    def stats(self):
        area=0
        peak=0
        for a,b,v in zip(self.starts,self.starts[1:]+(self.D,),self.values):
            area+=(b-a)*v
            peak=max(peak,b-v)
        return peak,self.D*self.D-2*area

    def candidates_scaled(self):
        big=self.scaled(6)
        positions={b//k+j*big.D//k
                   for b in big.starts[1:]+(big.D,)
                   for k in (2,3) for j in range(k)}
        choices=[]
        old_h=None
        for x in sorted(positions):
            if not 0<x<big.D:
                continue
            assert big.value(2*x)%2==0 and big.value(3*x)%3==0
            h=min(big.value(2*x)//2,big.value(3*x)//3)
            if h==old_h:
                continue
            old_h=h
            if h>big.value(x):
                choices.append((x,h))
        return big,choices

    def acquire(self,x,h):
        assert self.value(x)<h<=min(F(self.value(2*x),2),F(self.value(3*x),3))
        sites=sorted(set(self.starts)|{(a+x)%self.D for a in self.starts})
        starts=[]
        values=[]
        for s in sites:
            v=max(self.value(s),self.value(s-x)+h)
            assert 0<=v<=s
            if not values or values[-1]!=v:
                starts.append(s)
                values.append(v)
        return IntProfile(self.D,starts,values)


def search(steps,initial_rows=(),max_pieces=20000):
    state=IntProfile()
    rows=[]
    for row in initial_rows:
        x,h=F(row['x']),F(row['h'])
        newD=state.D*x.denominator//gcd(state.D,x.denominator)
        newD=newD*h.denominator//gcd(newD,h.denominator)
        state=state.scaled(newD//state.D).acquire(int(x*newD),int(h*newD)).normalize()
        rows.append(dict(row))
    started=time.monotonic()
    for step in range(len(rows),steps):
        if len(state.starts)>max_pieces:
            break
        big,choices=state.candidates_scaled()
        best=None
        for x,h in choices:
            nxt=big.acquire(x,h)
            peak,mass=nxt.stats()
            score=(mass,peak,x-h,x)
            if best is None or score<best[0]:
                best=score,x,h,nxt
        assert best is not None
        _,x,h,nxt=best
        peak,mass=nxt.stats()
        rows.append(dict(step=step+1,x=str(F(x,big.D)),h=str(F(h,big.D)),
                         gap_scale=str(F(x-h,big.D)),conductor_scale=str(F(peak,big.D)),
                         genus_scale=str(F(mass,2*big.D**2)),jumps=len(nxt.starts),
                         candidates=len(choices)))
        state=nxt.normalize()
        print(json.dumps(dict(step=step+1,C=rows[-1]['conductor_scale'],
                              pieces=len(state.starts),seconds=time.monotonic()-started)),flush=True)
    return dict(history=rows,seconds=time.monotonic()-started,
                status='FINITE_WORD_ONLY' if len(rows)==steps else 'UNKNOWN',
                scope='exact rational unconstrained genus policy; no asymptotic or optimality claim')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--steps',type=int,default=40)
    parser.add_argument('--initial')
    parser.add_argument('--output',required=True)
    args=parser.parse_args()
    initial=() if not args.initial else json.load(open(args.initial,encoding='utf-8'))['history']
    result=search(args.steps,initial)
    with open(args.output,'w',encoding='utf-8') as f:
        json.dump(result,f,indent=2)
