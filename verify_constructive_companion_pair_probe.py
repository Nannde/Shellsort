"""Independent arithmetic paid-prefix replay for one two-companion gadget."""
from functools import lru_cache
from heapq import heappop,heappush
from pathlib import Path
import json


def main():
    row=json.loads(Path('scratch_constructive_companion_pair_probe.json').read_text())
    k=row['k'];j=row['j'];n=row['n'];g=3**k
    hs={l:4**l*3**(k-l)-g for l in range(2,k+1)}
    assert k==j+2 and row['u']==hs[j] and row['v']==hs[j+1]
    primitive=[hs[l] for l in range(2,k+1) if l not in(j,j+1)]
    low=[h//27 for h in primitive if h%27==0];anchor=hs[k]
    m=min(low);dist=[None]*m;dist[0]=0;queue=[(0,0)]
    while queue:
        value,res=heappop(queue)
        if value!=dist[res]:continue
        for h in low:
            v=value+h;r=v%m
            if dist[r] is None or v<dist[r]:dist[r]=v;heappush(queue,(v,r))
    assert all(v is not None for v in dist)
    assert anchor>=dist[anchor%m]
    inv=pow(anchor,-1,27)
    def entry(x):
        if x<0:return False
        if x>=n:return True
        c=x*inv%27;z=(x-c*anchor)//27
        return z>=0 and z>=dist[z%m]
    # Paid prefix: compiler with explicit-parent acquisition and no target
    # outside the specified primitive entry. No free ordering is inserted.
    prefix=[];seen=set()
    def acquire(h):
        if h>=n or h in seen:return
        acquire(2*h);acquire(3*h)
        assert all(p>=n or p in seen for p in(2*h,3*h))
        assert entry(h)
        seen.add(h);prefix.append(h)
    for h in primitive:acquire(h)
    assert all(h in seen for h in primitive)
    assert not entry(hs[j]) and not entry(hs[j+1])
    outcomes=[];checked=0
    for name,word in(('mixed',row['word']),('sequential',row['baseline_word'])):
        states=[set([0])];arrivals=[]
        for h in word:
            sums=states[-1]
            held=lambda x:any(entry(x-s) for s in sums if s<=x)
            assert not held(h) and held(2*h) and held(3*h)
            after=sums|{s+h for s in sums};states.append(after);checked+=1
            arrivals.append([any(entry(x-s) for s in after if s<=x) for x in(hs[j],hs[j+1])])
        assert arrivals[-1]==[True,True]
        bill=sum(n-h for h in word)
        outcomes.append(dict(name=name,word=word,scans=bill,primitive_arrivals=arrivals,
                             paid_prefix_plus_gadget_scans=sum(n-h for h in prefix)+bill))
    assert outcomes[0]['scans']==row['scans']
    assert outcomes[1]['scans']==row['baseline_scans']
    assert outcomes[0]['scans']>outcomes[1]['scans']
    # Both endpoints are exactly C_k. Append the same real deferred seed
    # and complete sorting compiler; both total words keep the prefix fee.
    from scratch_root_companion_membership import contains
    additions=[];sums={0}
    def fullheld(x):return x>=n or any(contains(k,x-s) for s in sums if s<=x)
    for h in(12*g,6*g,4*g,3*g,2*g,g):
        if fullheld(h):continue
        assert fullheld(2*h) and fullheld(3*h)
        additions.append(h);sums|={s+h for s in sums}
    pratt=set();a=1
    while a<n:
        b=a
        while b<n:pratt.add(b);b*=3
        a*=2
    acquired=set()
    for h in sorted(pratt,reverse=True):
        assert all(p>=n or p in acquired for p in(2*h,3*h))
        additions.append(h);acquired.add(h)
    assert 1 in acquired
    completion_bill=sum(n-h for h in additions)
    for o in outcomes:o['whole_sorting_scans']=o['paid_prefix_plus_gadget_scans']+completion_bill
    result=dict(status='PASS',n=n,prefix=prefix,prefix_scans=sum(n-h for h in prefix),
                checked_gadget_passes=checked,outcomes=outcomes,completion=additions,
                scope='Exact arithmetic schedules and paid whole scans; no giant ordinary-array execution or optimality claim.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in('prefix','completion','outcomes')}))
    print(json.dumps([{k:v for k,v in o.items() if k not in('word','primitive_arrivals')} for o in outcomes]))


if __name__=='__main__':main()
