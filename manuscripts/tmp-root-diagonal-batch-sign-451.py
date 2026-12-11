"""UNREGISTERED exact diagonal covered-core roottrace diagnostics."""
from itertools import permutations
from collections import defaultdict
from fractions import Fraction as F
from random import Random
import json

def measure(x,P,Q,edges):
    batches=defaultdict(list)
    for e,(i,j,c) in enumerate(edges):batches[c].append((e,i,j))
    sums=defaultdict(int);W=0;number=0
    for word in permutations(sorted(batches)):
        number+=1;a=list(x)
        for c in word:
            for e,i,j in batches[c]:
                if a[i]>a[j]:
                    sums[a[i],e]+=1;sums[a[j],e]-=1
                    a[i],a[j]=a[j],a[i];W+=1
    return sum((F(v,number)**2 for v in sums.values()),F(0)),F(W,number)

def main():
    rng=Random(451)
    for P,Q in ((3,3),(3,4),(4,4)):
        edges=tuple((i,P+j,j-i) for i in range(P) for j in range(Q))
        cases=permutations(range(P+Q)) if P+Q==6 else (rng.sample(range(P+Q),P+Q) for _ in range(40))
        low=None;high=None
        for x in cases:
            if not any(x[i]>x[P+j] for i in range(P) for j in range(Q)):continue
            s,w=measure(x,P,Q,edges)
            if low is None or s<low[0]:low=(s,x,w)
            if high is None or s>high[0]:high=(s,x,w)
        print(json.dumps(dict(P=P,Q=Q,minimum=str(low[0]),lowInput=low[1],lowMoves=str(low[2]),maximum=str(high[0]),highInput=high[1],highMoves=str(high[2]))),flush=True)
if __name__=='__main__':main()
