"""Independent full binary-map search for block optimizer exactness."""
from heapq import heappop,heappush
from itertools import permutations
from pathlib import Path
import json
import random
from scratch_root_endpoint_block_optimizer import solve_block, compile_block_support


def step(x,g):
    a=list(x);w=c=0;edges=[];n=len(a)
    for i in range(n):
        for j in range(i+g,n,g):
            if a[i]>a[j]:edges.append((i,j))
    matching=all(j-i==g for i,j in edges) and len({i for e in edges for i in e})==2*len(edges)
    for i in range(g,n):
        v,j=a[i],i
        while j>=g:
            c+=1
            if a[j-g]<=v:break
            a[j]=a[j-g];j-=g;w+=1
        a[j]=v
    return tuple(a),w,c,max(n-g,0),matching


def run(x,word):
    w=c=b=0
    for h in word:
        x,u,v,z,_=step(x,h);w+=u;c+=v;b+=z
    return x,w,c,b


def close(n,word):
    s={0}
    for h in word:
        if h>=n:continue
        s.add(h)
        while True:
            t=s|{a+b for a in s for b in s if a+b<n}
            if t==s:break
            s=t
    return frozenset(s)


def oracle(n,prefix,target_word,allowed=None):
    if allowed is None:allowed=range(1,n)
    binary=[tuple(x>>i&1 for i in range(n)) for x in range(1<<n)]
    inputs=tuple(sorted({run(x,prefix)[0] for x in binary}))
    target=tuple(run(x,target_word)[0] for x in inputs)
    dist={inputs:0};queue=[(0,0,inputs)];serial=0;visited=0
    while queue:
        cost,_,images=heappop(queue)
        if cost!=dist[images]:continue
        visited+=1
        if images==target:return cost,visited
        for h in allowed:
            transitions=[step(x,h) for x in images]
            if not all(row[4] for row in transitions):continue
            nxt=tuple(row[0] for row in transitions)
            if nxt==images:continue
            price=cost+n-h
            if price<dist.get(nxt,float('inf')):
                dist[nxt]=price;serial+=1;heappush(queue,(price,serial,nxt))
    return None,visited


def main():
    rng=random.Random(103031);rows=[];histories=0;counter=None
    for n in range(2,8):
        for prefix in ([],[2],[3]):
            targets=[[],[1],[n-1,2],[2,3],[3,2],
                     [rng.randrange(1,n+2) for _ in range(4)]]
            for target in targets:
                s=close(n,prefix);result=solve_block(n,target,s)
                assert result['status']=='OPTIMAL'
                value,visited=oracle(n,prefix,target)
                assert result['scans']==value
                for x in permutations(range(n)):
                    entry=run(x,prefix)[0]
                    old=run(entry,target);new=run(entry,result['word'])
                    assert old[0]==new[0] and new[3]==value
                    assert 2*new[2]<=3*new[3] and sum(new[1:])<=3*new[3]
                    y=entry
                    for h in result['word']:
                        y,_,_,_,ok=step(y,h);assert ok
                    if counter is None and new[1]>old[1]:
                        counter=dict(n=n,prefix=prefix,target=target,compiled=result['word'],
                                     original=x,entry=entry,old_WCB=old[1:],new_WCB=new[1:])
                    histories+=1
                rows.append(dict(n=n,prefix=prefix,target=target,compiled=result['word'],
                                 minimum_scans=value,oracle_states=visited,
                                 closure_states=result['states']))
    # Old N9 reordering witness, now comparing the scan-optimal block compiler.
    original=(2,4,6,0,7,8,1,3,5);target=[5,6,3,4,2,1]
    result=solve_block(9,target)
    assert result['status']=='OPTIMAL' and result['scans']==30
    old=run(original,target);new=run(original,result['word'])
    assert old[0]==new[0] and old[1:]==(7,37,33) and new[1:]==(11,35,30)
    counter=dict(n=9,prefix=[],target=target,compiled=result['word'],original=original,
                 old_WCB=old[1:],new_WCB=new[1:])
    limit_cases=[solve_block(20,[1],max_binary_states=16),
                 solve_block(8,[1],state_limit=1),solve_block(8,[1],seconds=0)]
    assert all(r['status']=='UNKNOWN' and 'word' not in r and 'scans' not in r for r in limit_cases)
    support_counts=dict(cases=0,failed_cuts=0,successful=0,integer_optima=0)
    cut_example=None
    for n in range(2,8):
        binary=[tuple(x>>i&1 for i in range(n)) for x in range(1<<n)]
        for prefix in ([],[3]):
            for target in ([1],[2,3],[3,2]):
                s=close(n,prefix);goal=close(n,list(prefix)+list(target));best=None
                for mask in range(1<<(n-1)):
                    allowed=[h for h in range(1,n) if mask>>(h-1)&1]
                    a=compile_block_support(n,target,allowed,s)
                    b=compile_block_support(n,target,allowed,s,largest_first=True)
                    assert a['status']==b['status'] and a['terminal_closure']==b['terminal_closure']
                    actual,_=oracle(n,prefix,target,allowed)
                    assert (actual is not None)==(a['status']=='FEASIBLE')
                    support_counts['cases']+=1
                    if actual is not None:
                        support_counts['successful']+=1
                        assert set(a['word'])<=set(allowed) and a['scans']>=actual
                        price=sum(n-h for h in allowed)
                        best=price if best is None else min(best,price)
                    else:
                        support_counts['failed_cuts']+=1
                        r=set(a['terminal_closure'])
                        assert s<=r<goal and close(n,r-{0})==r
                        images=[x for x in binary if all(x[i]<=x[i+d] for d in r if d for i in range(n-d))]
                        eligible=[]
                        for h in goal-r:
                            steps=[step(x,h) for x in images]
                            if all(t[4] and run(t[0],target)[0]==run(x,target)[0]
                                   for x,t in zip(images,steps)):eligible.append(h)
                        assert set(eligible)==set(a['missing_cut']) and eligible
                        assert not set(allowed)&set(eligible)
                        if n==6 and prefix==[] and target==[3,2] and allowed==[2,3,5]:
                            cut_example=dict(n=n,prefix=prefix,target=target,allowed=allowed,**a)
                opt=solve_block(n,target,s)
                assert opt['status']=='OPTIMAL' and opt['scans']==best
                support_counts['integer_optima']+=1
    limited_support=compile_block_support(20,[1],[1],max_binary_states=16)
    assert limited_support['status']=='UNKNOWN' and 'missing_cut' not in limited_support
    assert compile_block_support(6,[2,3],[])['missing_cut']==[4]
    assert compile_block_support(6,[3,2],[])['missing_cut']==[3]
    assert close(6,[2,3])==close(6,[3,2])
    output=dict(status='PASS',rows=rows,ordinary_histories=histories,
                support_audit=support_counts,failed_cut_example=cut_example,
                move_nondominance=counter,resource_limits=limit_cases,
                scope='Exact block-endpoint matching scan optimization; no pointwise move dominance assumed.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in output.items() if k!='rows'}))


if __name__=='__main__':main()
