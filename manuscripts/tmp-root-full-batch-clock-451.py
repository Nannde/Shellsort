"""UNREGISTERED true FULLmacro static trace versus current components."""
from itertools import permutations
from random import Random
from collections import defaultdict
from fractions import Fraction as F
import importlib.util,json
spec=importlib.util.spec_from_file_location('diagnostic','tmp-root-diagonal-batch-sign-451.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)

def components(x,P,E):
    adj=defaultdict(set)
    for i,j,c in E:
        if x[i]>x[j]:adj[i].add(j);adj[j].add(i)
    count=0;seen=set()
    for v in adj:
        if v in seen:continue
        count+=1;todo=[v];seen.add(v)
        while todo:
            for u in adj[todo.pop()]:
                if u not in seen:seen.add(u);todo.append(u)
    return count

def main():
    rng=Random(451)
    for H in (3,4,5,6):
        E=tuple((i,j,j-i) for i in range(H) for j in range(H,2*H) if j-i>=H)
        xs=permutations(range(2*H)) if H<=4 else (rng.sample(range(2*H),2*H) for _ in range(1000 if H==5 else 100))
        low=None;high=None
        for x in xs:
            c=components(x,H,E)
            if not c:continue
            s,w=module.measure(x,H,H,E);d=s-2*c
            if low is None or d<low[0]:low=(d,x,s,w,c)
            if high is None or d>high[0]:high=(d,x,s,w,c)
        print(json.dumps(dict(H=H,minimum=str(low[0]),lowInput=low[1],lowTrace=str(low[2]),lowMoves=str(low[3]),lowComponents=low[4],maximum=str(high[0]),highInput=high[1],highTrace=str(high[2]),highMoves=str(high[3]),highComponents=high[4])),flush=True)
if __name__=='__main__':main()
