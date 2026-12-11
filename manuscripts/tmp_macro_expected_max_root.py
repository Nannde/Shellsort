from itertools import permutations
from functools import lru_cache
from fractions import Fraction
import json
for H in range(1,5):
    @lru_cache(None)
    def mean(x,mask):
        if mask==0:return Fraction(0)
        total=Fraction(0);m=mask.bit_count()
        for d in range(H):
            if not mask>>d&1:continue
            y=list(x);w=0
            for i in range(H-d):
                if y[i]>y[H+i+d]:y[i],y[H+i+d]=y[H+i+d],y[i];w+=1
            total+=w+mean(tuple(y),mask^(1<<d))
        return total/m
    best=Fraction(-1);witness=None
    for x in permutations(range(2*H)):
        e=mean(x,(1<<H)-1)
        if e>best:best=e;witness=x
    y=tuple(list(range(2*H-1,0,-2))+list(range(2*H-2,-1,-2)))
    print(json.dumps(dict(H=H,max_expected=str(best),witness=witness,Y_expected=str(mean(y,(1<<H)-1)),states=mean.cache_info().currsize)),flush=True)
