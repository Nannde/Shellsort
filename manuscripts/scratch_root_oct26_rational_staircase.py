"""Rational normalized staircase experiment, NOT a finite Shellsort compiler.

All arithmetic is exact. A real-profile action does not automatically lift
to legal finite integer gaps; no asymptotic Shellsort bound is inferred.
"""
from bisect import bisect_right
from dataclasses import dataclass
from fractions import Fraction as F
from math import lcm
import argparse
import json
import time


@dataclass(frozen=True)
class Profile:
    starts: tuple = (F(0),)
    values: tuple = (F(0),)

    def value(self, x):
        j = x.numerator // x.denominator
        x -= j
        return self.values[bisect_right(self.starts,x)-1]+j

    def stats(self):
        area = F(0)
        peak = F(0)
        for a,b,v in zip(self.starts,self.starts[1:]+(F(1),),self.values):
            area += (b-a)*v
            peak = max(peak,b-v)
        return peak,F(1,2)-area

    def candidates(self):
        positions = set()
        for b in self.starts[1:]+(F(1),):
            for k in (2,3):
                for j in range(k):
                    x = (b+j)/k
                    if 0 < x < 1:
                        positions.add(x)
        old = None
        result = []
        for x in sorted(positions):
            h = min(self.value(2*x)/2,self.value(3*x)/3)
            if h == old:
                continue
            old = h
            if h > self.value(x):
                result.append((x,h))
        return result

    def acquire(self,x,h):
        assert self.value(x) < h <= min(self.value(2*x)/2,self.value(3*x)/3)
        positions = sorted(set(self.starts) | {(s+x)%1 for s in self.starts})
        starts,values = [],[]
        for s in positions:
            v = max(self.value(s),self.value(s-x)+h)
            assert 0 <= v <= s
            if not values or v != values[-1]:
                starts.append(s)
                values.append(v)
        return Profile(tuple(starts),tuple(values))


def search(steps,max_jumps=1000):
    state=Profile()
    rows=[]
    start=time.monotonic()
    for step in range(steps):
        if len(state.starts)>max_jumps:
            break
        best=None
        choices=state.candidates()
        for x,h in choices:
            z=state.acquire(x,h)
            c,m=z.stats()
            score=(m,c,x-h,x)
            if best is None or score<best[0]:
                best=(score,x,h,z)
        _,x,h,state=best
        c,m=state.stats()
        rows.append(dict(step=step+1,x=str(x),h=str(h),gap_scale=str(x-h),
                         conductor_scale=str(c),genus_scale=str(m),
                         jumps=len(state.starts),candidates=len(choices)))
    D=1
    A=F(0)
    for row in rows:
        D=lcm(D,F(row['x']).denominator)
        A+=1/F(row['gap_scale'])
    return dict(history=rows,denominator=D,rounding_resource=str(A),
                seconds=time.monotonic()-start,
                scope='exact rational profile; RL4 lifts compatible moduli; growing resource bounds unproved')


def lift(rows,q):
    """RL4--6: exact paid lift on moduli divisible by all position denominators."""
    from scratch_root_oct26_staircase_compiler import Staircase
    state=Staircase(q)
    word=[]
    real=Profile()
    A=F(0)
    for row in rows:
        x,h=F(row['x']),F(row['h'])
        assert (q*x).denominator==1
        r=int(q*x)
        hh=min(state.value(2*r)//2,state.value(3*r)//3)
        g=r+q*(r-hh)
        if g<state.apery(r):
            state=state.acquire(g)
            word.append(g)
        real=real.acquire(x,h)
        A+=1/(x-h)
    C,_=real.stats()
    upper=q*(q+1+A)*C-q+1
    assert state.stats()[0]<=upper
    return dict(q=q,word=word,passes=len(word),conductor=state.stats()[0],
                upper_conductor=str(upper),rounding_resource=str(A),
                relative_factor=str(1+A/(q+1)))


def search_budgeted(steps,resource_cap=16,max_jumps=2000,initial_rows=None,enforce_denominator=True):
    """Exact resource-admissible search; stalling and asymptotic rate are UNKNOWN."""
    state=Profile()
    D=1
    A=F(0)
    rows=[]
    if initial_rows:
        for row in initial_rows:
            x,h=F(row['x']),F(row['h'])
            state=state.acquire(x,h)
            D=lcm(D,x.denominator)
            A+=1/(x-h)
            c,m=state.stats()
            assert (max(F(D*D),A*A) if enforce_denominator else A*A)*c**3<=resource_cap**2
            rows.append(dict(row))
    start=time.monotonic()
    for step in range(len(rows),steps):
        if len(state.starts)>max_jumps:
            break
        events=[x for x,h in state.candidates()]
        positions=set(events)
        for grid in (D,2*D,3*D):
            for x in events:
                u=x*grid
                y=F(-(-u.numerator//u.denominator),grid)
                if 0<y<1:
                    positions.add(y)
        best=None
        for x in sorted(positions):
            h=min(state.value(2*x)/2,state.value(3*x)/3)
            if h<=state.value(x):
                continue
            alpha=x-h
            DD=lcm(D,x.denominator)
            AA=A+1/alpha
            z=state.acquire(x,h)
            c,m=z.stats()
            if (max(F(DD*DD),AA*AA) if enforce_denominator else AA*AA)*c**3>resource_cap**2:
                continue
            score=(m,c,alpha,x)
            if best is None or score<best[0]:
                best=score,x,h,z,DD,AA
        if best is None:
            break
        _,x,h,state,D,A=best
        c,m=state.stats()
        rows.append(dict(step=step+1,x=str(x),h=str(h),gap_scale=str(x-h),
                         conductor_scale=str(c),genus_scale=str(m),
                         jumps=len(state.starts),denominator=D,
                         rounding_resource=str(A)))
    return dict(history=rows,resource_cap=resource_cap,enforce_denominator=enforce_denominator,
                seconds=time.monotonic()-start,
                status='FINITE_WORD_ONLY' if len(rows)==steps else 'UNKNOWN',
                scope='resource inequalities exact; uniform decay rate not proved')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--steps',type=int,default=12)
    p.add_argument('--max-jumps',type=int,default=1000)
    args=p.parse_args()
    print(json.dumps(search(args.steps,args.max_jumps)),flush=True)
