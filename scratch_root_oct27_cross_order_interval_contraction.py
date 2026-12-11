"""Cross-held orders and actual fixed-site interval contraction.

Independent literal insertion and new scratch outputs only. No registration.
"""
import json
from collections import Counter
from itertools import permutations
from random import Random

from scratch_root_oct27_mixed_span_successors import requests


def held(a,h):
    return all(a[i]<a[i+h] for i in range(len(a)-h))


def run(a,g):
    out=list(a)
    events=[]
    touched=Counter()
    for i in range(g,len(out)):
        j=i
        while j>=g and out[j-g]>out[j]:
            A,b=out[j-g],out[j]
            events.append((j-g,j,A,b))
            touched[j-g]+=1;touched[j]+=1
            out[j-g],out[j]=b,A
            j-=g
    return out,events,touched


def paircheck(a,y,r,touched=None):
    loss=changes=0
    for i in range(len(a)-r):
        lo,hi=sorted((a[i],a[i+r]))
        assert lo<=y[i]<=hi and lo<=y[i+r]<=hi
        c=(a[i]!=y[i])+(a[i+r]!=y[i+r])
        d=hi-lo-abs(y[i]-y[i+r])
        assert d>=c
        if c:
            # A changed endpoint cannot receive the other endpoint's key:
            # the two sites lie in different g-chains (r<g).
            for site in (i,i+r):
                if a[site]!=y[site]:assert lo<y[site]<hi
        loss+=d;changes+=c
    if touched is not None:
        assert max(touched.values(),default=0)<=1
        incidence=sum(touched[i]+touched[i+r] for i in range(len(a)-r))
        assert incidence==changes
        assert loss>=incidence
        if len(a)>=2*r:
            assert incidence>=sum(touched.values())
    return loss,changes


def one_cross_bill(a,y,g,r,events,touched):
    assert 0<r<g and held(a,g+r)
    assert max(touched.values(),default=0)<=1
    escape=changes=loss=0
    for p in range(len(a)-r):
        lo,hi=sorted((a[p],a[p+r]))
        local_escape=sum(max(lo-y[s],y[s]-hi,0) for s in (p,p+r))
        c=(a[p]!=y[p])+(a[p+r]!=y[p+r])
        drop=hi-lo-abs(y[p]-y[p+r])
        assert c<=drop+2*local_escape
        escape+=local_escape;changes+=c;loss+=drop
    q=g-r
    deficit=sum(max(a[p]-a[p+q],0) for p in range(len(a)-q))
    assert escape<=2*deficit
    assert changes<=loss+2*escape<=loss+4*deficit
    if len(a)>=2*r:
        assert 2*len(events)<=loss+2*escape
    return escape,deficit


def full_history(source,bits):
    a=list(source)
    stats=Counter()
    block=None
    initial=current=blockmoves=0
    for H,C,original,g in requests(len(a),bits):
        r=g&-g
        newblock=(H,r)
        if block!=newblock:
            if block is not None and block[1]<block[0]:
                assert 2*blockmoves<=initial-current
                stats['block_contraction']+=initial-current
            block=newblock
            initial=sum(abs(a[i]-a[i+r]) for i in range(max(0,len(a)-r)))
            current=initial;blockmoves=0
        y,events,touched=run(a,g)
        assert max(touched.values(),default=0)<=1
        if r<H:
            assert g-r>=H and held(a,g-r) and held(a,g+r)
            loss,changes=paircheck(a,y,r,touched)
            assert len(a)>=2*r
            assert loss>=2*len(events)
            current-=loss;blockmoves+=len(events)
            stats['covered_passes']+=1
            stats['covered_moves']+=len(events)
            stats['changed_pair_endpoints']+=changes
            stats['pair_checks']+=len(a)-r
        a=y
    if block is not None and block[1]<block[0]:
        assert 2*blockmoves<=initial-current
        stats['block_contraction']+=initial-current
    assert a==list(range(len(a)))
    return dict(stats)


def whole_ledger(source,gaps,r):
    assert len(source)>=2*r
    a=list(source)
    variation=lambda x:sum(abs(x[i]-x[i+r]) for i in range(len(x)-r))
    initial=variation(a)
    goodmoves=badflux=badspan=0
    goodpasses=badpasses=0
    for g in gaps:
        before=variation(a)
        cross=(g>r and held(a,g-r) and held(a,g+r))
        y,events,touched=run(a,g)
        after=variation(y)
        if cross and max(touched.values(),default=0)<=1:
            goodmoves+=len(events);goodpasses+=1
            assert 2*len(events)<=before-after
        else:
            badflux+=after-before;badpasses+=1
            span=sum(A-b for i,j,A,b in events)
            badspan+=span
            assert abs(after-before)<=4*span
        assert 2*goodmoves<=initial-after+badflux
        assert badflux<=4*badspan
        a=y
    return dict(ledger_good_passes=goodpasses,ledger_bad_passes=badpasses,
                ledger_good_moves=goodmoves,ledger_bad_rank_span=badspan,
                ledger_signed_recharge=badflux)


def main():
    stats=Counter()
    # All permutations, all admissible (g,r) pairs, including boundary chains.
    for n in range(2,8):
        for a in permutations(range(n)):
            for g in range(2,n):
                for r in range(1,g):
                    if not held(a,g+r):continue
                    y,events,touched=run(a,g)
                    matching=max(touched.values(),default=0)<=1
                    if matching:
                        e,d=one_cross_bill(a,y,g,r,events,touched)
                        stats['one_cross_cases']+=1
                        stats['nonzero_escape_cases']+=e>0
                    if not held(a,g-r):continue
                    paircheck(a,y,r,touched if matching else None)
                    stats['general_pass_cases']+=1
                    stats['general_pair_checks']+=n-r
                    stats['nonmatching_cases']+=not matching
    rng=Random(271038)
    for n in (12,24,48,96,192):
        for _ in range(12):
            a=list(range(n));rng.shuffle(a)
            # 2-sort is genuinely executed to get the g=3,r=1 premises.
            a,_,_=run(a,2)
            assert held(a,2) and held(a,4)
            y,events,touched=run(a,3)
            paircheck(a,y,1,touched if max(touched.values(),default=0)<=1 else None)
            stats['larger_two_sorted_cases']+=1
            stats['larger_nonmatching_cases']+=max(touched.values(),default=0)>1
    for n in (17,32,65,128,256,512):
        for bits in (2,3,4,6):
            for _ in range(4):
                a=list(range(n));rng.shuffle(a)
                stats.update(full_history(a,bits))
                stats['complete_histories']+=1
    for n in (12,24,48,96):
        for _ in range(10):
            a=list(range(n));rng.shuffle(a)
            gaps=[rng.randrange(1,n) for _ in range(18)]+[1]
            for r in (1,2,4):
                stats.update(whole_ledger(a,gaps,r))
                stats['arbitrary_word_ledgers']+=1
    # Full insertion may revisit a site: endpoint changes are not move counts.
    a=[i+12 if i%2==0 else i for i in range(24)]
    ranks={v:j for j,v in enumerate(sorted(a))};a=[ranks[v] for v in a]
    y,events,touched=run(a,3)
    assert held(a,2) and held(a,4)
    assert max(touched.values())>1
    loss,changes=paircheck(a,y,1)
    witness=dict(input=a,gap=3,r=1,moves=len(events),maximum_site_touches=max(touched.values()),
                 variation_loss=loss,endpoint_changes=changes)
    out=dict(scope='all-size analytic interval theorem with separate finite checks; no optimal-order upper',
             counts=dict(stats),nonmatching_witness=witness)
    with open('scratch-root-oct27-cross-order-interval-contraction-audit.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(out))


if __name__=='__main__':main()
