"""Uniform total-cost condensation of (2d,d) at a true 4d,6d entry."""
import json
from itertools import combinations
from random import Random
from scratch_root_oct27_gray_prefix_module import execute


def matching_patterns(n):
    if n<=1:
        yield list(range(n));return
    def visit(i,p):
        if i>=n:
            yield p[:];return
        p.append(i);yield from visit(i+1,p);p.pop()
        if i+1<n:
            p.extend((i+1,i));yield from visit(i+2,p);del p[-2:]
    yield from visit(0,[])


def records(x,g):
    return sum(x[i]<min(x[i%g:i:g]) for i in range(g,len(x)))


def sharp_bounds(n):
    if n<=2:return 0,0,0
    m=n//3
    moves=2*m
    comparisons=2*m-n+3-(2 if n%3==0 else 0)
    total=1-2*((n-2)//3)
    return moves,comparisons,total


def attainer(n):
    if n<=2:return list(range(n))
    out=[]
    if n%3:out=[0]
    while len(out)+3<=n:
        a=len(out);out.extend((a+2,a+1,a))
    out.extend(range(len(out),n))
    return out


def check(entry):
    n=len(entry)
    assert all(entry[i]<entry[i+h] for h in (4,6) for i in range(max(0,n-h)))
    y=entry[:];bonuses=[];used=set();w=0
    for i in range(2,n):
        j=i
        while j>=2 and y[j-2]>y[j]:
            left=j-2;A,b=y[left],y[j]
            assert left not in used and j not in used
            used.update((left,j))
            if b<y[left+1]<A:bonuses.append(left)
            y[left],y[j]=b,A;w+=1;j-=2
    assert all(v-u>=3 for u,v in zip(bonuses,bonuses[1:]))
    T=len(bonuses);assert T<=n//3
    direct=entry[:];direct_fee=execute(direct,[1])
    base=entry[:];repair=execute(base,[2]);suffix=execute(base,[1])
    assert direct==base==sorted(entry)
    baseline={m:repair[m]+suffix[m] for m in repair}
    delta={m:direct_fee[m]-baseline[m] for m in repair}
    R2=records(entry,2);R1x=records(entry,1);R1y=records(y,1)
    s=max(0,n-2)
    assert R2<=2 and R1y<=1
    S=R2+R1y-R1x
    assert S<=1
    if n%3==0 and T==n//3 and n>=3:assert S<=-1
    assert delta['moves']==2*T
    assert delta['comparisons']==2*T-s+R2+R1y-R1x
    assert delta['scans']==-s
    assert delta['moves']<=2*(n//3)
    wm,cm,tm=sharp_bounds(n)
    assert delta['moves']<=wm and delta['comparisons']<=cm and sum(delta.values())<=tm
    if n>=2:
        assert delta['comparisons']<=5-n/3
        assert sum(delta.values())<=7-2*n/3
    return dict(n=n,T=T,delta=delta,records=(R2,R1x,R1y))


if __name__=='__main__':
    sizes=[];histories=0
    for n in range(2,12):
        ne=(n+1)//2;no=n//2
        evpatterns=list(matching_patterns(ne));odpatterns=list(matching_patterns(no))
        count=0;max_total=-10**9;max_comp=-10**9
        for ev in combinations(range(n),ne):
            odd=sorted(set(range(n))-set(ev))
            for ep in evpatterns:
                for op in odpatterns:
                    x=[None]*n
                    x[::2]=[ev[j] for j in ep];x[1::2]=[odd[j] for j in op]
                    r=check(x);count+=1
                    max_total=max(max_total,sum(r['delta'].values()))
                    max_comp=max(max_comp,r['delta']['comparisons'])
        histories+=count
        sizes.append(dict(n=n,inputs=count,max_total_delta=max_total,max_comparison_delta=max_comp))
    rng=Random(271040);large=[]
    for n in range(2,1001):
        r=check(attainer(n))
        assert (r['delta']['moves'],r['delta']['comparisons'],sum(r['delta'].values()))==sharp_bounds(n)
    for n in (16,31,64,127,256):
        for trial in range(20):
            x=list(range(n));rng.shuffle(x);execute(x,[4,6])
            large.append(check(x))
    with open('scratch-root-oct27-direct-join-condensation-audit.json','w',encoding='utf-8') as f:
        json.dump(dict(exhaustive_histories=histories,sizes=sizes,large=large,
            scope='uniform local condensation with real held parents; no new global order'),f,indent=2)
    print(json.dumps(dict(exhaustive_histories=histories,sizes=sizes,large_histories=len(large))))
