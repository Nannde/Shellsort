"""UNREGISTERED actual D_H under uniformly CYCLIC ascending word."""
from collections import defaultdict
from fractions import Fraction as F
import json

def check(H):
    initial=tuple(range(2*H-1,0,-2))+tuple(range(2*H-2,-1,-2))
    sums=defaultdict(int);W=0;central=defaultdict(int);fees=[]
    for d in range(H):
        a=list(initial);fee=0
        for c in tuple(range(d,H))+tuple(range(d)):
            for i in range(H-c):
                j=H+i+c
                if a[i]>a[j]:
                    hi,lo=a[i],a[j];sums[hi,i,j]+=1;sums[lo,i,j]-=1
                    if hi==H:central[i,j]+=1
                    if lo==H:central[i,j]-=1
                    a[i],a[j]=lo,hi;fee+=1
        K=max(H-2*d-1,2*d-H,0)
        assert fee==H-d+K*(K+1)//2
        W+=fee;fees.append(fee)
    S=sum((F(v,H)**2 for v in sums.values()),F(0))
    centralS=sum((F(v,H)**2 for v in central.values()),F(0))
    assert F(W,H)==F((H+1)*(H+2),6)
    return dict(H=H,static=str(S),centralStatic=str(centralS),moves=str(F(W,H)),ratio=float(S/H),centralRatio=float(centralS/H))

for H in (3,5,7,11,21,41,81,121):print(json.dumps(check(H)),flush=True)
