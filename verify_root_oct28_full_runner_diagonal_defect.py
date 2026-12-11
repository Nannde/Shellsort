"""Exact full-runner diagonal blindness on one original and its direct sums."""
from pathlib import Path
from collections import Counter
import json

BASE=[9,1,5,0,10,2,11,3,12,8,15,4,13,7,16,14,17,6]


def run(a,g,inspect=False):
    W=C=I=h=0;events=[]
    for i in range(g,len(a)):
        key=a[i];j=i;moved=False
        while j>=g:
            C+=1
            if a[j-g]<key:break
            high=a[j-g]
            if inspect:
                occupancy=sum(key<v<high for v in a[j-g+1:j])
                h+=occupancy
                events.append(dict(root=i,left=j-g,right=j,high=high,low=key,h=occupancy))
            a[j]=high;j-=g;W+=1;moved=True
        a[j]=key;I+=moved
    return dict(moves=W,comparisons=C,scans=max(0,len(a)-g),
                nonempty_insertions=I,occupancy=h),events


def tail(a,d,u,v):
    return sum(a[i]>=v and a[i+d]<u for i in range(len(a)-d))


def inv(a):
    return sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))


def check(copies):
    x=[18*b+v for b in range(copies) for v in BASE];original=x[:];N=len(x)
    fees=[]
    for g in [6,10]:
        fee,_=run(x,g)
        assert fee['moves']==0;fees.append(fee)
    assert x==original
    target,events=run(x,4,True);fees.append(target)
    endpoint=x[:];drop=inv(original)-inv(endpoint)
    assert target['moves']==3*copies and target['nonempty_insertions']==2*copies
    assert target['occupancy']==0 and drop==3*copies
    assert 3*target['moves']-drop-2*target['nonempty_insertions']==2*copies
    lags=[d for d in range(1,N) if d%3==0 or d%5==0]
    equalities=0;positive_lags=[];all_pair_sets_equal=True
    rows=[]
    for d in lags:
        before=[tail(original,d,t,t) for t in range(N+1)]
        after=[tail(endpoint,d,t,t) for t in range(N+1)]
        assert before==after;equalities+=len(before)
        if sum(before):positive_lags.append(d)
        if copies==1:
            old_edges=Counter((original[i],original[i+d]) for i in range(N-d)
                              if original[i]>original[i+d])
            new_edges=Counter((endpoint[i],endpoint[i+d]) for i in range(N-d)
                              if endpoint[i]>endpoint[i+d])
            assert Counter(a for a,b in old_edges.elements())==Counter(a for a,b in new_edges.elements())
            assert Counter(b for a,b in old_edges.elements())==Counter(b for a,b in new_edges.elements())
            removed=list((old_edges-new_edges).elements())
            added=list((new_edges-old_edges).elements())
            if d in [3,5,9]:
                p,q={3:(11,16),5:(10,13),9:(9,12)}[d]
                assert sorted(removed)==[(p,8),(q,6)]
                assert sorted(added)==[(p,6),(q,8)]
            else:assert not removed and not added
            strict=[]
            for u in range(N+1):
                for v in range(u,N+1):
                    b=tail(original,d,u,v);a=tail(endpoint,d,u,v)
                    assert a<=b
                    if a<b:strict.append((u,v,b,a))
            if strict:all_pair_sets_equal=False
            rows.append(dict(lag=d,linear_span=sum(before),
                             removed_inversion_pairs=removed,added_inversion_pairs=added,
                             both_endpoint_marginals_unchanged=True,
                             strict_offdiagonal_coordinates=len(strict),
                             first_strict_coordinate=strict[0] if strict else None))
    if copies==1:assert not all_pair_sets_equal
    suffix,_=run(x,1);fees.append(suffix)
    assert x==list(range(N))
    return dict(copies=copies,N=N,word=[6,10,4,1],
                original=original if copies==1 else None,
                target_endpoint=endpoint if copies==1 else None,
                target_events=events if copies==1 else None,
                target_fee=target,actual_inversion_drop=drop,
                hypothetical_D1_deficit=2*copies,
                all_tested_lags=lags,positive_lags=positive_lags,
                exact_diagonal_equalities=equalities,offdiagonal=rows,
                complete_word_totals={k:sum(f[k] for f in fees)
                                     for k in ['moves','comparisons','scans']})


def main():
    cases=[check(k) for k in [1,2,4,8]]
    result=dict(scope='All positive multiples of both missing cross-orders3,5 have identical full diagonal binary tails across actual4pass; true6/10prefix inert; rank-separated ordinary direct sums; all actual costs through final1 retained. Not a counter to full two-threshold or other-lag accounts.',cases=cases,failures=0)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(result))


if __name__=='__main__':main()
