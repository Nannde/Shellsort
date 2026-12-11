"""Independent literal test of NI's arbitrary-word numeric interval autonomy."""
from itertools import permutations
from random import Random
from collections import Counter,defaultdict
from pathlib import Path
import json


def execute(initial,word,lo,mid,hi):
    x=list(initial); n=len(x); bills=Counter(); endpoints=[]; move_by_pass=[]
    for g in word:
        entry=x[:]; counts=Counter()
        for i in range(n):
            for j in range(i+g,n,g):
                a,b=entry[i],entry[j]
                if a<=b: continue
                if not (lo<=a<hi and lo<=b<hi): counts['external']+=1
                elif a<mid and b<mid: counts['left']+=1
                elif a>=mid and b>=mid: counts['right']+=1
                else: counts['parent']+=1
        W=C=0
        for root in range(g,n):
            value=x[root]; at=root
            while at>=g:
                C+=1
                if x[at-g]<value: break
                x[at]=x[at-g]; at-=g; W+=1
            x[at]=value
        assert W==sum(counts.values())
        bills.update(counts); bills.update(moves=W,comparisons=C,scans=max(0,n-g))
        endpoints.append(tuple((i,a) for i,a in enumerate(x) if not lo<=a<hi))
        move_by_pass.append(counts['external'])
    return bills,tuple(endpoints),tuple(move_by_pass)


def main():
    rng=Random(27102026); total=Counter(); rows=[]
    for case in range(96):
        n=rng.randrange(3,10); width=rng.randrange(2,min(n,6)+1)
        lo=rng.randrange(n-width+1); hi=lo+width; mid=lo+width//2
        base=list(range(n)); rng.shuffle(base); sites=[i for i,a in enumerate(base) if lo<=a<hi]
        word=[rng.randrange(1,n+2) for _ in range(5)]+[1]
        common=None; grouped=defaultdict(list); actualmax=0
        for pi in permutations(range(lo,hi)):
            x=base[:]
            for site,a in zip(sites,pi): x[site]=a
            bills,endpoints,external=execute(x,word,lo,mid,hi)
            commondata=(endpoints,external)
            if common is None: common=commondata
            assert commondata==common
            A=tuple(i for i,a in enumerate(pi) if a<mid)
            left=tuple(a for a in pi if a<mid); right=tuple(a for a in pi if a>=mid)
            grouped[A].append((left,right,bills['parent'],bills['left'],bills['right']))
            actualmax=max(actualmax,bills['parent']+bills['left']+bills['right'])
            total.update(original_permutations=1,actual_passes=len(word),
                         moves=bills['moves'],comparisons=bills['comparisons'],scans=bills['scans'])
        formula=0
        for A,data in grouped.items():
            assert len({z[2] for z in data})==1
            byleft=defaultdict(set); byright=defaultdict(set)
            for left,right,b,ll,rr in data: byleft[left].add(ll); byright[right].add(rr)
            assert all(len(v)==1 for v in byleft.values())
            assert all(len(v)==1 for v in byright.values())
            b=data[0][2]; ml=max(z[3] for z in data); mr=max(z[4] for z in data)
            assert any(z[3]==ml and z[4]==mr for z in data)
            formula=max(formula,b+ml+mr)
            total['parent_allocations']+=1
        assert formula==actualmax
        rows.append(dict(n=n,interval=[lo,hi],mid=mid,word=word,templates=len(grouped),max_internal_moves=actualmax))
    out=dict(scope='Fresh all-internal-permutation checks on chosen arbitrary finite words/templates; NI is proved by monotone coarsening and entry inversions.',totals=dict(total),cases=rows)
    Path('scratch-agent-oct27b-lower-numeric-interval-autonomy-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(cases=len(rows),totals=dict(total))))


if __name__=='__main__': main()
