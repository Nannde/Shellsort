"""Explicit chronological positive subsets and terminal circular-arc cover.

The checker uses only exact rational subset sums and interval union, not
Apéry or the profile implementation used to produce the witnesses.
"""
from fractions import Fraction as F
import json
import sys
from scratch_root_oct26_rational_staircase import Profile


def build(rows):
    profiles=[Profile()]
    xs=[]
    costs=[]
    parents=[]

    def representation(t,s):
        subset=[]
        for j in range(t-1,-1,-1):
            a=s-profiles[j].value(s)
            b=costs[j]+s-xs[j]-profiles[j].value(s-xs[j])
            if b<a:
                subset.append(j)
                s-=xs[j]
        return sorted(subset)

    for i,row in enumerate(rows):
        x=F(row['x'])
        alpha=F(row['gap_scale'])
        parents.append([representation(i,2*x),representation(i,3*x)])
        xs.append(x)
        costs.append(alpha)
        profiles.append(profiles[-1].acquire(x,x-alpha))
    terminal=profiles[-1]
    C,_=terminal.stats()
    cover=[]
    for s in terminal.starts:
        subset=representation(len(rows),s)
        if subset not in cover:
            cover.append(subset)
    cert=dict(points=list(map(str,xs)),costs=list(map(str,costs)),
              parents=parents,C=str(C),cover=cover)
    check(cert)
    return cert


def check(cert):
    xs=list(map(F,cert['points']))
    costs=list(map(F,cert['costs']))
    C=F(cert['C'])
    assert len(xs)==len(costs)==len(cert['parents'])
    assert 0<C<1
    assert all(0<x<1 for x in xs)
    assert all(a>0 for a in costs)

    def subset_values(subset,limit):
        assert len(subset)==len(set(subset))
        assert all(isinstance(j,int) and 0<=j<limit for j in subset)
        return sum((xs[j] for j in subset),F(0))%1,sum((costs[j] for j in subset),F(0))

    for i,(x,alpha) in enumerate(zip(xs,costs)):
        assert len(cert['parents'][i])==2
        for k,subset in zip((2,3),cert['parents'][i]):
            u,a=subset_values(subset,i)
            assert a+(k*x-u)%1<=k*alpha
    intervals=[]
    for subset in cert['cover']:
        x,a=subset_values(subset,len(xs))
        assert a<=C
        end=x+C-a
        if end<=1:
            intervals.append((x,end))
        else:
            intervals.extend(((x,F(1)),(F(0),end-1)))
    right=F(0)
    for left,end in sorted(intervals):
        assert left<=right,('uncovered interval',right,left)
        right=max(right,end)
    assert right==1
    return dict(actions=len(xs),parent_subsets=2*len(xs),
                cover_subsets=len(cert['cover']),C=str(C))


if __name__=='__main__':
    data=json.load(open(sys.argv[1],encoding='utf-8'))
    cert=build(data['history'])
    if len(sys.argv)>2:
        with open(sys.argv[2],'w',encoding='utf-8') as f:
            json.dump(cert,f,indent=2)
    print(json.dumps(check(cert)))
