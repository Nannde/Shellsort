"""Full-insertion shared defect reserve via analytical median rounds."""
import json
import heapq
from collections import Counter
from itertools import permutations
from random import Random

from scratch_root_oct27_paid_defect_acquisition import literal,held,price


def mass(a,q):
    return sum(max(a[i]-a[i+q],0) for i in range(len(a)-q))


def variation(a,q):
    return sum(abs(a[i]-a[i+q]) for i in range(len(a)-q))


def median_round(a,g):
    n=len(a)
    assert held(a,2*g)
    y=[sorted((a[i-g] if i>=g else -1,a[i],a[i+g] if i+g<n else n))[1]
       for i in range(n)]
    z=list(a);used=set();w=0
    for i in range(n-g):
        if a[i]>a[i+g]:
            assert i not in used and i+g not in used
            used.update((i,i+g));z[i],z[i+g]=a[i+g],a[i];w+=1
    assert y==z and sorted(y)==list(range(n))
    for h in range(1,n):
        if held(a,h):assert held(y,h)
    return y,w,used


def check_pass(a,g,q):
    assert 0<q<g<len(a) and held(a,g-q) and held(a,g+q)
    x=list(a);w=rounds=0
    while not held(x,g):
        y,fee,used=median_round(x,g)
        assert fee>0
        for i in range(len(a)-q):
            lo,hi=sorted((x[i],x[i+q]))
            changed=(i in used)+(i+q in used)
            assert lo<=y[i]<=hi and lo<=y[i+q]<=hi
            assert hi-lo-abs(y[i]-y[i+q])>=changed
        # No N>=2q restriction: every changed site has a q-neighbor
        # because it is an endpoint of a longer g-edge.
        assert variation(x,q)-variation(y,q)>=2*fee
        assert mass(x,q)-mass(y,q)>=fee
        x=y;w+=fee;rounds+=1
    final,fees=literal(a,g)
    assert x==final and w==fees[0]
    assert mass(a,q)-mass(x,q)>=w
    return dict(rounds=rounds,moves=w,mass_drop=mass(a,q)-mass(x,q))


def certificate_word(n,q,old,targets):
    # Positive closure is a universal, input-independent order certificate.
    reachable=[False]*n;reachable[0]=True
    def add(g):
        if g>=n:return
        for k in range(g,n):
            reachable[k] |= reachable[k-g]
    for h in old:add(h)
    assert 2*q>=n or reachable[2*q]
    out=[]
    for g in targets:
        assert q<g<n
        assert reachable[g-q] and (g+q>=n or reachable[g+q])
        if reachable[g]:continue
        out.append(g);add(g)
    out.append(q)
    return out


def check_module(source,old,q,targets):
    x=list(source)
    prefix=[0,0,0]
    for h in old:
        x,fees=literal(x,h)
        prefix=[a+b for a,b in zip(prefix,fees)]
    word=certificate_word(len(x),q,old,targets)
    initial=mass(x,q)
    w=c=s=0
    nonmatching=0
    for g in word[:-1]:
        d=check_pass(x,g,q)
        nonmatching+=d['rounds']>1
        x,fees=literal(x,g)
        w+=fees[0];c+=fees[1];s+=fees[2]
        assert w+mass(x,q)<=initial
    assert held(x,2*q)
    y,p=price(x,q)
    w+=p['W'];c+=p['C'];s+=p['S']
    assert w<=initial and c<=initial+s and w+c+s<=2*initial+2*s
    assert held(y,q)
    z,last=literal(y,1)
    assert z==list(range(len(z)))
    return dict(passes=len(word),moves=w,initial_mass=initial,scans=s,
                comparisons=c,nonmatching_requests=nonmatching,
                paid_prefix=prefix,paid_final_one=list(last),
                full_word_fees=[prefix[0]+w+last[0],prefix[1]+c+last[1],prefix[2]+s+last[2]])


def closure(gens,limit):
    out=[False]*limit;out[0]=True
    for g in gens:
        for t in range(g,limit):out[t]|=out[t-g]
    return out


def punctured_witness(n,q,gens):
    # Topological linear extension with q before0; all positive-gap orders
    # are retained. This is an ordinary distinct-rank source, not a mask.
    edges=[set() for _ in range(n)];degree=[0]*n
    for g in gens:
        for i in range(n-g):edges[i].add(i+g)
    edges[q].add(0)
    for row in edges:
        for j in row:degree[j]+=1
    ready=[i for i in range(n) if degree[i]==0];heapq.heapify(ready)
    a=[None]*n;rank=0
    while ready:
        i=heapq.heappop(ready);a[i]=rank;rank+=1
        for j in edges[i]:
            degree[j]-=1
            if degree[j]==0:heapq.heappush(ready,j)
    assert rank==n and a[0]>a[q]
    assert all(held(a,g) for g in gens)
    return a


def main():
    stats=Counter()
    for n in range(2,8):
        for a in permutations(range(n)):
            for g in range(2,n):
                for q in range(1,g):
                    if held(a,g-q) and held(a,g+q):
                        d=check_pass(a,g,q)
                        stats['exhaustive_pass_cases']+=1
                        stats['analytical_rounds']+=d['rounds']
                        stats['boundary_cases_N_lt_2q']+=n<2*q
    rng=Random(271040)
    examples=[]
    for n in (12,24,48,96):
        # A real 2-pass supplies g+-q for odd q,g, including g not divisibleq.
        for q in (1,3,5):
            if q>=n:continue
            for reverse in (False,True):
                targets=list(range(q+2,n,2))
                if reverse:targets.reverse()
                for _ in range(5):
                    a=list(range(n));rng.shuffle(a)
                    row=check_module(a,[2],q,targets)
                    examples.append(dict(n=n,q=q,reverse=reverse,**row))
                    stats['ordinary_modules']+=1
                    stats['module_nonmatching_requests']+=row['nonmatching_requests']
    # Explicit long-chain reference shared with IC, without an assumption of3g.
    raw=[i+12 if i%2==0 else i for i in range(24)]
    ranks={v:j for j,v in enumerate(sorted(raw))};a=[ranks[v] for v in raw]
    example=check_pass(a,3,1)
    assert example['rounds']>1
    punctured=[]
    for q in range(1,17):
        old=[2*q,2*q+1];targets=[3*q,3*q+1]
        n=8*q+5
        S=closure(old,8*n);T=closure(old+targets,8*n);full=closure(old+[q],8*n)
        assert T==[v and i!=q for i,v in enumerate(full)]
        assert not T[q]
        x=punctured_witness(n,q,old+targets)
        for g in old+targets:
            y,fees=literal(x,g)
            assert x==y and fees[0]==0
        assert not held(x,q)
        for _ in range(3):
            a=list(range(n));rng.shuffle(a)
            row=check_module(a,old,q,targets)
            punctured.append(dict(q=q,n=n,**row))
        stats['punctured_arithmetic_entries']+=len(T)
        stats['punctured_missing_q_witnesses']+=1
    stats['punctured_full_histories']=len(punctured)
    out=dict(scope='full insertion and one shared same-history reserve; initial reserve not uniformly small',
             counts=dict(stats),long_chain=example,modules=examples,punctured=punctured)
    with open('scratch-root-oct27-shared-defect-reserve-audit.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps({k:v for k,v in out.items() if k not in ('modules','punctured')}))


if __name__=='__main__':main()
