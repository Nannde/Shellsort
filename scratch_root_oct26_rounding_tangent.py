"""Exact rational tangent bounds TE1--3; no growing-word theorem."""
from bisect import bisect_right
from dataclasses import dataclass
from fractions import Fraction as F
import json
import sys


@dataclass(frozen=True)
class Tangent:
    starts: tuple=(F(0),)
    heights: tuple=(F(0),)
    errors: tuple=(F(0),)

    def lookup(self,s):
        j=s.numerator//s.denominator
        r=s-j
        i=bisect_right(self.starts,r)-1
        return s-(self.heights[i]+j),self.errors[i]

    def acquire(self,x,alpha):
        d2,e2=self.lookup(2*x)
        d3,e3=self.lookup(3*x)
        assert alpha==max(d2/2,d3/3)
        extra=1+max(e2/2,e3/3)
        sites=sorted(set(self.starts)|{(a+x)%1 for a in self.starts})
        starts=[]
        heights=[]
        errors=[]
        for s in sites:
            a,ea=self.lookup(s)
            b,eb=self.lookup(s-x)
            b+=alpha
            eb+=extra
            d=min(a,b)
            e=ea if a<b else eb if b<a else min(ea,eb)
            h=s-d
            if not starts or (h,e)!=(heights[-1],errors[-1]):
                starts.append(s)
                heights.append(h)
                errors.append(e)
        return Tangent(tuple(starts),tuple(heights),tuple(errors))

    def stats(self):
        c=max(b-v for b,v in zip(self.starts[1:]+(F(1),),self.heights))
        return c,max(self.errors)


def certificate(rows):
    s=Tangent()
    history=[]
    for row in rows:
        x=F(row['x'])
        alpha=F(row['gap_scale'])
        s=s.acquire(x,alpha)
        c,e=s.stats()
        assert c==F(row['conductor_scale'])
        history.append(dict(C=str(c),Emax=str(e),pieces=len(s.starts)))
    return history


if __name__=='__main__':
    data=json.load(open(sys.argv[1],encoding='utf-8'))
    history=certificate(data['history'])
    print(json.dumps(dict(history=history,scope='exact finite rounding certificate')))
