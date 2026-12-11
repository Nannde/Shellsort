"""UNREGISTERED current component Phi plus active forest rank diagnostics.

No all-size drift theorem. Exact fractions and current graph, all gates
retained. Numeric histories use one fixed input, no per-rank supremum.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations
from random import Random
from pathlib import Path
import json


def component_budget(x,H):
    adjacent=[[] for _ in x]
    for i in range(H):
        for j in range(i,H):
            if x[i]>x[H+j]:
                adjacent[i].append(H+j);adjacent[H+j].append(i)
    seen=set();phi=F(0);components=[]
    for root in range(2*H):
        if root in seen or not adjacent[root]:continue
        seen.add(root);todo=[root];part={root}
        while todo:
            u=todo.pop()
            for v in adjacent[u]:
                if v not in seen:seen.add(v);part.add(v);todo.append(v)
        left=sorted((x[i] for i in part if i<H),reverse=True)
        right=sorted(x[i] for i in part if i>=H)
        local=sum((F(1,max(p,j)) for p,a in enumerate(left,1)
                   for j,b in enumerate(right,1) if a>b),F(0))
        assert 0<local<len(part)
        phi+=local;components.append(sorted(part))
    return phi,len(seen)-len(components),components


def color(x,H,d):
    a=list(x);fee=0;gap=H+d
    for i in range(gap,2*H):
        key=a[i];j=i
        while j>=gap and a[j-gap]>key:
            a[j]=a[j-gap];j-=gap;fee+=1
        a[j]=key
    return tuple(a),fee


def drift(x,H):
    old,rank,parts=component_budget(x,H)
    deficit=F(0);forest_drop=0;active=0;maxrise=F(0)
    for d in range(H):
        y,fee=color(x,H,d)
        new,nr,_=component_budget(y,H)
        assert nr<=rank
        deficit+=fee-old+new;forest_drop+=rank-nr
        active+=fee>0;maxrise=max(maxrise,new-old)
    return dict(componentPhi=str(old),forestRank=rank,
                totalPhiDeficit=str(deficit),totalForestDrop=forest_drop,
                activeColors=active,maxSingleColorPhiRise=str(maxrise),
                candidateUnitCoefficientDeficit=str(deficit-forest_drop))


def expected(x,H,max_states=30000):
    class Limit(Exception):pass
    states=0
    @lru_cache(None)
    def recur(x):
        nonlocal states
        states+=1
        if states>max_states:raise Limit()
        total=F(0);active=0
        for d in range(H):
            y,cost=color(x,H,d)
            if cost:
                total+=cost+recur(y);active+=1
        return total/active if active else F(0)
    try:return dict(status='exact',value=str(recur(tuple(x))),states=states)
    except Limit:return dict(status='unknown',states=states)


if __name__=='__main__':
    rng=Random(404);rows=[]
    for H in range(1,5):
        worst=None;count=0
        for x in permutations(range(2*H)):
            r=drift(x,H);count+=1
            if worst is None or F(r['candidateUnitCoefficientDeficit'])>F(worst['candidateUnitCoefficientDeficit']):
                worst=dict(input=list(x),**r)
        row=dict(H=H,completeInputs=count,worst=worst,
                 scope='Finite exhaustive conditional drift only, not all-size theorem')
        rows.append(row);print(json.dumps(row),flush=True)
    for H in [5,8,12,16]:
        worst=None
        for _ in range(150):
            x=list(range(2*H));rng.shuffle(x);r=drift(x,H)
            if worst is None or F(r['candidateUnitCoefficientDeficit'])>F(worst['candidateUnitCoefficientDeficit']):
                worst=dict(input=x,**r)
        row=dict(H=H,selectedInputs=150,worst=worst,scope='Selected exact diagnostic, no global upper')
        rows.append(row);print(json.dumps(row),flush=True)
    Path('scratch-root-component-forest-joint-potential-lab.json').write_text(
        json.dumps(dict(scope='UNREGISTERED candidate component Phi plus forest rank; all-size conjecture OPEN',rows=rows),indent=2),encoding='utf-8')
