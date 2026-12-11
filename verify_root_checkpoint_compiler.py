"""Unrestricted-helper semantic search vs the prescribed-boundary compiler.

The oracle stores actual maps on ALL binary arrays, not semigroup states.
It admits any gap whose actual inversions are a disjoint adjacent matching.
"""
from functools import lru_cache
from heapq import heappush, heappop
from itertools import permutations
from pathlib import Path
import json
import random
from scratch_root_oct28_optimal_matching_macro import solve, solve_word


def closed_sets(n):
    for mask in range(1,1<<n,2):
        s={i for i in range(n) if mask>>i&1}
        if all(a+b>=n or a+b in s for a in s for b in s):yield frozenset(s)


def add_gap(s,g,n):
    t=set(s)|{g}
    while True:
        extended=t|{a+b for a in t for b in t if a+b<n}
        if extended==t:return frozenset(t)
        t=extended


def binary_pass(mask, g, n):
    out = mask
    edges = [(i,j) for i in range(n) for j in range(i+g,n,g)
             if mask>>i&1 and not mask>>j&1]
    endpoints = [i for e in edges for i in e]
    matching = (all(j-i == g for i,j in edges) and
                len(endpoints) == len(set(endpoints)))
    for r in range(min(g,n)):
        sites = list(range(r,n,g))
        ones = sum(mask>>i&1 for i in sites)
        for i in sites: out &= ~(1<<i)
        for i in sites[len(sites)-ones:]:out |= 1<<i
    return out, matching


def semantic_oracle(n):
    tables = {g:[binary_pass(x,g,n) for x in range(1<<n)]
              for g in range(1,n)}
    @lru_cache(None)
    def edges(images):
        result=[]
        for g,table in tables.items():
            if not all(table[x][1] for x in images):continue
            after=tuple(table[x][0] for x in images)
            if after!=images:result.append((g,after))
        return tuple(result)
    def search(word):
        identity=tuple(range(1<<n));target=identity;targets=[]
        for g in word:
            if g<n:target=tuple(tables[g][x][0] for x in target)
            targets.append(target)
        start=(0,identity);dist={start:0};queue=[(0,0,start)];serial=0;visited=0
        while queue:
            paid,_,state=heappop(queue)
            if paid!=dist[state]:continue
            index,images=state;visited+=1
            if index==len(word):return paid,visited
            options=[(n-g,(index,after)) for g,after in edges(images)]
            if images==targets[index]:options.append((0,(index+1,images)))
            for fee,nxt in options:
                price=paid+fee
                if price<dist.get(nxt,float('inf')):
                    dist[nxt]=price;serial+=1;heappush(queue,(price,serial,nxt))
        raise AssertionError('no matching refinement')
    return search


def pass_count(a,g):
    a=list(a);W=C=0
    for i in range(g,len(a)):
        key,j=a[i],i
        while j>=g:
            C+=1
            if a[j-g]<=key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return a,W,C,max(0,len(a)-g)


def main():
    rng=random.Random(103029)
    rows=[];histories=boundaries=0
    for n in range(2,8):
        oracle=semantic_oracle(n)
        words=[[],[1],[n+2,n+1],[n-1,2,n-1,1],[2,3,1],
               [3,2,1],[1,n-1,1]]
        words += [[rng.randrange(2,n+2) for _ in range(3)]+[1] for _ in range(3)]
        for word in words:
            row=solve_word(n,word)
            assert row['status']=='OPTIMAL'
            exact,visited=oracle(word)
            assert row['scans']==exact
            for source in permutations(range(n)):
                direct=list(source);compiled=list(source);wd=wc=cc=bc=0
                for g,macro in zip(word,row['macros']):
                    direct,w,_,_=pass_count(direct,g);wd+=w
                    for h in macro:
                        compiled,w,c,b=pass_count(compiled,h)
                        wc+=w;cc+=c;bc+=b
                    assert direct==compiled and wc<=wd
                    boundaries+=1
                assert bc==exact and 2*cc<=3*bc and wc+cc+bc<=3*bc
                histories+=1
            rows.append(dict(n=n,original=word,compiled=row['word'],
                             minimum_scans=exact,oracle_states=visited))
    failure=solve_word(12,[12,1],state_limit=1)
    assert failure['status']=='UNKNOWN' and failure['failed_request']==1
    assert 'word' not in failure and 'scans' not in failure
    assert solve_word(1,[1,8,2],state_limit=0,seconds=0)['word']==[]
    for n,word in ((0,[1]),(4,[0]),(4,[-2])):
        try:solve_word(n,word)
        except ValueError:pass
        else:raise AssertionError('invalid input accepted')
    dilation_cases=dilation_histories=0
    for n in range(2,13):
        for s in closed_sets(n):
            completion=solve(n,1,s)
            assert completion['status']=='OPTIMAL'
            for g in range(1,n):
                t=s;scaled=[]
                for h in completion['word']:
                    d=g*h
                    if d>=n or d in t:continue
                    assert all(a*d>=n or a*d in t for a in (2,3))
                    scaled.append(d);t=add_gap(t,d,n)
                assert t==add_gap(s,g,n)
                price=sum(n-h for h in scaled)
                local=solve(n,g,s)
                assert local['status']=='OPTIMAL'
                assert local['scans']<=price<=completion['scans']
                dilation_cases+=1
                if n<=6:
                    for source in permutations(range(n)):
                        if not all(source[i]<source[i+d] for d in s if d for i in range(n-d)):continue
                        direct,wd,_,_=pass_count(source,g)
                        refined=list(source);wc=0
                        for h in scaled:
                            refined,w,_,_=pass_count(refined,h);wc+=w
                        assert refined==direct and wc<=wd
                        dilation_histories+=1
    extremal=[]
    for n in range(2,19):
        complete=solve(n,1,frozenset({0}))
        descending=solve_word(n,range(n-1,0,-1))
        assert complete['status']==descending['status']=='OPTIMAL'
        assert descending['scans']==n*(n-1)//2
        assert len(set(descending['word']))==len(descending['word'])
        extremal.append(dict(n=n,all_boundaries=descending['scans'],
                             final_only=complete['scans']))
    output=dict(status='PASS',rows=rows,histories=histories,
                original_boundaries=boundaries,resource_limit=failure,
                dilation_cases=dilation_cases,dilation_histories=dilation_histories,
                extreme_boundary_prices=extremal,
                scope='Exact prescribed-boundary matching scan optimum; not unrestricted optimal sorting cost.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in output.items() if k!='rows'}))


if __name__=='__main__':main()
