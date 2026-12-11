"""Exact endpoint travel and minimum signed-subset prices; finite only."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import numpy as np
from scratch_root_oct28_rough_cutoff_transducer import words,transition


def prices(gaps):
    S=sum(gaps);inf=10000
    dp=np.full(2*S+1,inf,dtype=np.int16);dp[S]=0
    for g in gaps:
        new=dp.copy()
        new[g:]=np.minimum(new[g:],dp[:-g]+1)
        new[:-g]=np.minimum(new[:-g],dp[g:]+1)
        dp=new
    return S,dp


def lift(v):
    R=len(v);iv=pow(3,-1,R);out=[]
    for i in range(R):
        z=i+3*v[(iv*i)%R]
        out.append(z+R-1-2*((iv*z)%R)-i)
    return out


def travel(entry,exit):
    R=len(entry)
    inverses={ (j+exit[j])%R:j for j in range(R)}
    assert len(inverses)==R
    result=[]
    for i in range(R):
        x=i+entry[i];j=inverses[x%R]
        p=j+x-(j+exit[j])
        assert (p+exit[p%R])==x
        result.append(p-i)
    assert sum(result)==0
    return result


def token_replay(entry,gaps):
    R=len(entry);v=entry.copy();ids=list(range(R));steps=[0]*R;distance=[0]*R
    for g in gaps:
        starts=[i for i in range(R) if v[i]>g+v[(i+g)%R]]
        old=v.copy();newids=ids.copy()
        for i in starts:
            j=(i+g)%R;a,b=ids[i],ids[j]
            v[i]=old[j]+g;v[j]=old[i]-g
            newids[i],newids[j]=b,a
            steps[a]+=1;steps[b]+=1;distance[a]+=g;distance[b]-=g
        ids=newids
    return v,steps,distance


def main():
    counts=dict(exhaustive_small_price_tables=0,endpoint_histories=0,
                token_identity_checks=0,price_checks=0)
    for gaps in [[1,2],[2,3,5],[3,7,9],[1,4,4],[4,6,11,13]]:
        S,dp=prices(gaps);truth={}
        for digits in product([-1,0,1],repeat=len(gaps)):
            d=sum(x*g for x,g in zip(digits,gaps));cost=sum(x!=0 for x in digits)
            truth[d]=min(truth.get(d,10000),cost)
        assert all(int(dp[S+d])==truth.get(d,10000) for d in range(-S,S+1))
        counts['exhaustive_small_price_tables']+=1
    rows=[]
    for m in range(2,13):
        R=1<<m;band,_=words(m);S,dp=prices(band);v=[0]*R
        for k in range(1,m+1):
            entry=lift(v);v,fee=transition(v,band)
            delta=travel(entry,v)
            replay,lengths,travelled=token_replay(entry,band)
            assert replay==v and delta==travelled and sum(lengths)==2*fee
            costs=[int(dp[S+d]) for d in delta]
            assert all(p<=actual for p,actual in zip(costs,lengths))
            count=Counter(delta);C=sum(n*n for n in count.values())
            weak=(C*C*R<=R**4) if k>=(m+1)//2 else None
            rows.append(dict(m=m,k=k,R=R,moves=fee,twice_endpoint_lower=sum(costs),
                             endpoint_collision_pairs=C,max_travel_fiber=max(count.values()),
                             second_moment_condition=weak,
                             minimum_price_histogram=dict(sorted(Counter(costs).items()))))
            counts['endpoint_histories']+=1
            counts['token_identity_checks']+=R;counts['price_checks']+=R
    result=dict(status='PASS',counts=counts,cases=rows,
                scope='exact endpoint lower certificates on finite cases; uniform endpoint anti-concentration unproved')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',counts=counts,
        diagonal=[x for x in rows if x['m']==x['k']],
        failed_second_moment=[x for x in rows if x['second_moment_condition'] is False])))


if __name__=='__main__':main()
