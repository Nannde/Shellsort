"""Exact MP8 sharpness on one ordinary (2,g,1) history; no optimal-word claim."""
from pathlib import Path
from itertools import combinations
from random import Random
import json


def inversions(values):
    tree=[0]*(len(values)+1);total=0
    for value in reversed(values):
        k=value;s=0
        while k:s+=tree[k];k-=k&-k
        total+=s;k=value+1
        while k<len(tree):tree[k]+=1;k+=k&-k
    return total


def run_pass(values,g,inspect=False):
    W=C=I=occupancy=last_occupancy=0;events=[]
    for i in range(g,len(values)):
        key=values[i];j=i;moved=False
        while j>=g:
            C+=1
            if values[j-g]<key:break
            high=values[j-g]
            if inspect:
                h=sum(key<x<high for x in values[j-g+1:j])
                last=not(j>=2*g and values[j-2*g]>key)
                events.append((high,key,h,last))
                occupancy+=h;last_occupancy+=h*last
            values[j]=high;j-=g;W+=1;moved=True
        values[j]=key;I+=moved
    return dict(moves=W,comparisons=C,scans=max(0,len(values)-g),
                nonempty_insertions=I,occupancy=occupancy,
                last_occupancy=last_occupancy),events


def check(m,g):
    a=(g-1)//2;N=2*m;assert g%2 and m>=a+1
    x=[v for r in range(m) for v in (m+r,r)]
    entry_inv=inversions(x)
    assert entry_inv==m*(m+1)//2
    prefix,_=run_pass(x,2)
    assert prefix['moves']==0 and prefix['comparisons']==prefix['scans']
    target,events=run_pass(x,g,True)
    L=m-a;q,r=divmod(L,g)
    expected=g*q*(q+1)//2+r*(q+1)
    assert target['moves']==expected and target['nonempty_insertions']==L
    for high,low,h,last in events:
        u=high-m
        assert h==min(u,a)
        assert last==(u<g)
        if not last:assert h==a
    last_sum=sum(min(k%g,a) for k in range(L))
    assert target['last_occupancy']==last_sum
    drop=entry_inv-inversions(x)
    assert drop==target['moves']+2*target['occupancy']
    assert drop==g*expected-2*a*L+2*last_sum
    slack=drop+2*a*L-g*expected
    assert slack==2*last_sum
    if m==a+1:
        assert expected==L==drop==1 and slack==0
    suffix,_=run_pass(x,1)
    assert x==list(range(N))
    totals={k:sum(row[k] for row in [prefix,target,suffix])
            for k in ['moves','comparisons','scans']}
    return dict(N=N,g=g,D_g=a,m=m,entry_inversions=entry_inv,
                target=target,exact_inversion_drop=drop,MP8_slack=slack,
                whole_word=[2,g,1],whole_word_totals=totals)


def semigroup_donors():
    checks=0
    def closure(generators,limit):
        result=[False]*(limit+1);result[0]=True
        for v in range(1,limit+1):
            result[v]=any(v>=d and result[v-d] for d in generators)
        return result
    for size in [1,2,3]:
        for generators in combinations(range(2,12),size):
            S=closure(generators,64)
            for g in range(2,33):
                if S[g]:continue
                residues=[r for r in range(1,g) if S[g-r] and S[g+r]]
                after=closure((*generators,g),64)
                assert len(residues)<=(g-1)//2
                assert all(not after[r] for r in residues)
                assert all(g-r not in residues for r in residues)
                checks+=1
    for L in range(2,65):
        S=closure([2,2*L+1],4*L+2);g=2*L-1
        after=closure([2,2*L+1,g],4*L+2)
        D=sum(S[g-r] and S[g+r] for r in range(1,g))
        assert D==L-1
        assert sum(not x for x in S)==L
        assert sum(not x for x in after)==L-1
    return dict(productive_gap_cases=checks,one_filled_hole_cases=63)


def imperfect_old_drop_counter():
    x=[2,3,0,4,5,6,1];N=len(x)
    def chain_inv(values,d):
        return sum(values[i]>values[j] for i in range(N)
                   for j in range(i+d,N,d))
    prefix,_=run_pass(x,4)
    assert prefix['moves']==0
    before=[chain_inv(x,d) for d in [2,4]]
    entry=inversions(x)
    target,events=run_pass(x,3,True)
    after=[chain_inv(x,d) for d in [2,4]]
    drop=entry-inversions(x)
    assert before==after==[3,0]
    assert target['moves']==2 and target['nonempty_insertions']==1
    assert target['occupancy']==0 and drop==2
    deficit=3*target['moves']-drop-2*target['nonempty_insertions']
    assert deficit==2
    endpoint=x[:];suffix,_=run_pass(x,1)
    assert x==list(range(N))
    return dict(original=[2,3,0,4,5,6,1],word=[4,3,1],
                old_gaps=[2,4],old_entry_inversions=before,old_exit_inversions=after,
                target_endpoint=endpoint,target_fee=target,inversion_drop=drop,
                uncorrected_payer_deficit=deficit,
                whole_word_totals={k:prefix[k]+target[k]+suffix[k]
                                   for k in ['moves','comparisons','scans']},
                scope='Gap4 genuinely held; gap2 NOT held. Refutes correcting missing old orders solely by net drop of their ordinary runner inversion counts, not the proved exact-held MP8 theorem.')


def diagonal_tail_counter():
    original=[13,0,1,10,2,3,16,6,4,12,5,8,17,7,14,15,18,11,19,9]
    x=original[:];N=len(x)
    prefix,_=run_pass(x,6)
    assert prefix['moves']==0
    entry=inversions(x)
    target,events=run_pass(x,3,True)
    endpoint=x[:];drop=entry-inversions(x)
    assert target['moves']==8 and target['nonempty_insertions']==6
    assert target['occupancy']==1 and drop==10
    assert 3*target['moves']-drop-2*target['nonempty_insertions']==2
    rows=[]
    def tail(a,d,u,v):
        return sum(a[i]>=v and a[i+d]<u for i in range(N-d))
    for d,expected_linear in [(2,45),(4,37)]:
        diagonal_before=[tail(original,d,t,t) for t in range(N+1)]
        diagonal_after=[tail(endpoint,d,t,t) for t in range(N+1)]
        assert diagonal_before==diagonal_after
        assert sum(diagonal_before)==expected_linear
        strict=[];total_drop=0
        for u in range(N+1):
            for v in range(u,N+1):
                old=tail(original,d,u,v);new=tail(endpoint,d,u,v)
                assert new<=old;total_drop+=old-new
                if new<old:strict.append(dict(u=u,v=v,before=old,after=new))
        assert strict
        rows.append(dict(lag=d,all_diagonal_counts=diagonal_before,
                         linear_positive_span_before=expected_linear,
                         linear_positive_span_after=expected_linear,
                         strict_offdiagonal_coordinates=len(strict),
                         total_two_threshold_drop=total_drop,
                         first_strict_coordinate=strict[0]))
    suffix,_=run_pass(x,1)
    assert x==list(range(N))
    return dict(original=original,word=[6,3,1],actual_held_entry_gap=6,
                target_endpoint=endpoint,target_fee=target,inversion_drop=drop,
                uncorrected_payer_deficit=2,lag_certificates=rows,
                whole_word_totals={k:prefix[k]+target[k]+suffix[k]
                                   for k in ['moves','comparisons','scans']},
                scope='Even with true2g order, all diagonal binary old-lag tails can remain unchanged while the approximate D=1 donor payer has positive deficit. Offdiagonal tail dissipation is explicitly retained, so this does not refute a two-threshold correction.')


def diagonal_blind_family(m,g=3):
    L=2*m+1;N=g*L;offset=(g-1)*L
    P=[v for r in range(m) for v in (m+r,r)]+[2*m]
    original=[v for j in range(L) for v in [offset+P[j]]+list(range((g-1)*j,(g-1)*(j+1)))]
    assert sorted(original)==list(range(N))
    x=original[:];prefix,_=run_pass(x,2*g)
    assert prefix['moves']==0
    initial_inv=inversions(x)
    target,events=run_pass(x,g,True)
    assert target['moves']==m*(m+1)//2
    assert target['nonempty_insertions']==m and target['occupancy']==0
    assert initial_inv-inversions(x)==target['moves']
    assert all(high>=offset and low>=offset and h==0 for high,low,h,last in events)
    deficit=3*target['moves']-target['moves']-2*m
    assert deficit==m*(m-1)
    diagonals=0
    for d in [g-1,g+1]:
        before=[sum(original[i]>=t>original[i+d] for i in range(N-d)) for t in range(N+1)]
        after=[sum(x[i]>=t>x[i+d] for i in range(N-d)) for t in range(N+1)]
        assert before==after;diagonals+=len(before)
        assert sum(before)==((g*L*L-(g-2)*L)//2 if d==g-1 else (L-1)*(g*L-2)//2)
    staircase=0
    for j in range(L):
        u=(g-1)*(j+1);v=offset+j+1
        old=sum(original[i]>=v and original[i+g-1]<u for i in range(N-g+1))
        new=sum(x[i]>=v and x[i+g-1]<u for i in range(N-g+1))
        assert new==0
        staircase+=old-new
    assert staircase==sum(max(0,P[j]-j) for j in range(L))==target['moves']
    suffix,_=run_pass(x,1)
    assert suffix['moves']==(g-1)*L*(L+1)//2 and x==list(range(N))
    totals={k:prefix[k]+target[k]+suffix[k] for k in ['moves','comparisons','scans']}
    assert totals['moves']==m*(m+1)//2+(g-1)*L*(L+1)//2
    assert totals['comparisons']==totals['moves']+3*N-3*g-3
    assert totals['scans']==3*N-3*g-1
    return dict(m=m,g=g,N=N,word=[2*g,g,1],actual_inert_prefix_gap=2*g,
                target_moves=target['moves'],target_nonempty_insertions=m,
                actual_target_rectangle_sum=0,approximate_D1_deficit=deficit,
                exact_diagonal_tail_equalities=diagonals,
                exact_staircase_tail_drop=staircase,whole_word_totals=totals)


def arbitrary_staircases():
    rng=Random(281126);cases=strict=0
    for g in [3,5,8]:
        for L in [4,7,12]:
            for trial in range(8):
                P=list(range(L-1,-1,-1))
                if trial:rng.shuffle(P)
                offset=(g-1)*L;N=g*L
                original=[v for j in range(L) for v in [offset+P[j]]+
                          list(range((g-1)*j,(g-1)*(j+1)))]
                x=original[:];target,_=run_pass(x,g,True)
                bank=0
                for j in range(L):
                    u=(g-1)*(j+1);v=offset+j+1
                    before=sum(original[i]>=v and original[i+g-1]<u for i in range(N-g+1))
                    after=sum(x[i]>=v and x[i+g-1]<u for i in range(N-g+1))
                    assert before==sum(P[t]>j for t in range(j+1)) and after==0
                    bank+=before-after
                assert bank==sum(max(0,P[t]-t) for t in range(L))
                assert bank<=target['moves']<=2*bank
                assert target['moves']==inversions(P)
                strict+=target['moves']>bank;cases+=1
                run_pass(x,1)
                assert x==list(range(N))
    assert strict>0
    return dict(arbitrary_active_permutations=cases,strict_footrule_upper_cases=strict)


def main():
    rows=[check(m,g) for g in [3,5,9,17]
          for m in [(g+1)//2,4*g,16*g,64*g]]
    # The actual acquisition cost on another original is retained explicitly.
    acquisition=[]
    for N in [8,32,128,512]:
        x=list(range(N-1,-1,-1));fee,_=run_pass(x,2)
        assert fee['moves']==(N//2)*(N//2-1)
        acquisition.append(dict(N=N,actual_gap2_fee=fee))
    result=dict(scope='Sharp coefficients of the actual MP8 revisit inequality, same original complete words, and paid gap2 acquisition on reverse originals; not a new worst-case upper',
                cases=rows,reverse_acquisition=acquisition,
                donor_structure=semigroup_donors(),
                imperfect_old_drop_counter=imperfect_old_drop_counter(),
                diagonal_tail_counter=diagonal_tail_counter(),
                diagonal_blind_family=[diagonal_blind_family(m) for m in [1,2,4,8,16,32,64]]+
                                      [diagonal_blind_family(m,g) for g in [5,8] for m in [2,8]],
                arbitrary_staircases=arbitrary_staircases(),failures=0)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(dict(cases=len(rows),actual_target_moves=sum(r['target']['moves'] for r in rows),
                          exact_last_event_compensations=len(rows),reverse_acquisitions=len(acquisition),
                          donor_structure=result['donor_structure'],
                          arbitrary_staircases=result['arbitrary_staircases'],failures=0)))
    print(json.dumps(result['diagonal_tail_counter']))
    print(json.dumps(dict(diagonal_blind_family=result['diagonal_blind_family'])))


if __name__=='__main__':main()
