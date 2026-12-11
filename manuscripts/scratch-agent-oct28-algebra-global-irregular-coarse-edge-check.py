"""Actual full-prefix coarse strong-Bruhat-cover edge under irregular far lift."""
from pathlib import Path
from heapq import heappush,heappop
from math import gcd
import json


def insertion(a,g,events=False):
    W=C=0;record=[]
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<key:break
            if events:
                high=a[j-g];low=key
                inside=sum(low<x<high for x in a[j-g+1:j])
                record.append(dict(left=j-g,right=j,high=high,low=low,
                                   original_rank_span=high-low,
                                   open_rectangle_points=inside))
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return W,C,max(0,len(a)-g),record


def run(B,m,R,rho,S,copies):
    H=B**m;size=2*H;N=copies*size;g=H+1
    far={H+B**j for j in range(1,m)}
    middle=[i for i in range(H+2,2*H) if i not in far]
    delta=H-m
    x=[None]*size
    for i in range(1,H):x[i]=i-1
    x[g]=H-1;x[0]=H-1+delta
    for i,v in zip(middle,range(H,H+delta-1)):x[i]=v
    for i,v in zip(sorted({H}|far),range(2*H-m,2*H)):x[i]=v
    assert sorted(x)==list(range(size))
    a=[b*size+x[i] for b in range(copies) for i in range(size)]
    lam=rho-sum(B**j for j in S)
    assert rho>=2*R+2*len(S) and rho<B and lam%2
    top=H;depth=0
    while top<N:top*=R;depth+=1
    c=pow(lam,depth,top);anchor=top;records=[];totals=dict(moves=0,comparisons=0,scans=0)
    oldpasses=higherpasses=0
    while anchor>=H:
        ds=[];d=1
        while d<anchor:ds.append(d);d*=B
        for kind,gap in [('anchor',anchor)]+[('offset',anchor+c*d%anchor) for d in ds[::-1]]:
            fees=insertion(a,gap,anchor==H and gap==H+1)
            W,C,scan,edges=fees
            if not(anchor==H and gap==H+1):assert W==0
            else:
                assert W==copies and len(edges)==copies
                assert all(e['original_rank_span']==delta and e['open_rectangle_points']==0 for e in edges)
            if anchor>H:oldpasses+=1
            elif gap!=H+1:higherpasses+=1
            records.append(dict(anchor=anchor,unit=c,kind=kind,gap=gap,moves=W,
                                comparisons=C,scans=scan,actual_target_edges=edges))
            for key,value in zip(totals,(W,C,scan)):totals[key]+=value
        if anchor==H:break
        anchor//=R;c=c*pow(lam,-1,anchor)%anchor
    assert c==1
    W,C,scan,_=insertion(a,1)
    records.append(dict(anchor=1,unit=0,kind='final1',gap=1,moves=W,comparisons=C,scans=scan))
    for key,value in zip(totals,(W,C,scan)):totals[key]+=value
    assert a==list(range(N))
    return dict(B=B,m=m,R=R,rho=rho,far_set=S,K=len(S),Lambda=lam,H=H,N=N,
                block_copies=copies,original_rank_span=delta,inert_old_passes=oldpasses,
                inert_current_higher_passes=higherpasses,actual_passes=len(records),
                totals=totals,records=records)


def fullprefix_escapes(H,B,R,rho,S,copies=2):
    L=R*H;m=L//2;N=L*copies;g=H+1;half=H//2
    x=[v for r in range(m) for v in (m+r,r)]
    a=[block*L+v for block in range(copies) for v in x]
    lam=rho-sum(B**j for j in S)
    assert rho>=2*R+2*len(S) and rho<B and 2<=R<=H
    top=H;depth=0
    while top<N:top*=R;depth+=1
    c=pow(lam,depth,top);anchor=top;records=[]
    totals=dict(moves=0,comparisons=0,scans=0);nonnullodd=0
    while anchor>=H:
        ds=[];d=1
        while d<anchor:ds.append(d);d*=B
        for gap in [anchor]+[anchor+c*d%anchor for d in ds[::-1]]:
            if anchor==H and gap==g:break
            W,C,scan,_=insertion(a,gap)
            assert W==0
            nonnullodd+=anchor>H and gap<N and bool(gap%2)
            records.append(dict(gap=gap,kind='actual_inert_prefix',moves=W,comparisons=C,scans=scan))
            for key,value in zip(totals,(W,C,scan)):totals[key]+=value
        if anchor==H:break
        anchor//=R;c=c*pow(lam,-1,anchor)%anchor
    assert c==1 and nonnullodd>0
    W=C=0;selected=[];byu=[0]*m;literal_rectangles=0
    threshold=min(3,half-1)
    for i in range(g,N):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<key:break
            high=a[j-g];block=key//L;base=block*L
            assert high//L==block
            u=high-base-m;b=key-base
            assert u>=0 and 0<=b<m and (b-u-half)%g==0
            t=(b-u-half)//g
            assert t>=0 and i-base==2*u+(2*t+1)*g and j-g-base==2*u+t*g
            predicted=min(u,half);byu[u]+=1
            if u<=threshold:
                actual=sum(key<value<high for value in a[j-g+1:j])
                assert actual==predicted
                literal_rectangles+=1
            if u==0:
                assert predicted==0
                selected.append(dict(block=block,original_high=high,original_low=key,
                                     outer=i,left=j-g,right=j,span=high-key,actual_rectangle_points=0))
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    q=R//2
    assert len(selected)==copies*q
    expected_span=q*(m-half)-g*q*(q-1)//2
    assert sum(e['span'] for e in selected)==copies*expected_span
    small=[]
    for s in range(threshold+1):
        predicted=sum(max(0,1+(m-1-half-u)//g) for u in range(s+1))
        assert sum(byu[:s+1])==copies*predicted
        assert copies*predicted<=N*(s+1)//(2*H)
        small.append(dict(s=s,actual_count=copies*predicted,bound=N*(s+1)//(2*H)))
    records.append(dict(gap=g,kind='actual_target',moves=W,comparisons=C,scans=N-g))
    for key,value in zip(totals,(W,C,N-g)):totals[key]+=value
    smooth=set();v=1
    while v<L:
        w=v
        while w<L:smooth.add(w);w*=3
        v*=2
    for gap in sorted(smooth,reverse=True):
        W,C,scan,_=insertion(a,gap)
        records.append(dict(gap=gap,kind='actual_pratt_suffix',moves=W,comparisons=C,scans=scan))
        for key,value in zip(totals,(W,C,scan)):totals[key]+=value
    assert a==list(range(N))
    return dict(H=H,B=B,R=R,rho=rho,far_set=S,L=L,N=N,
                active_irregular_places=[j for j in S if B**j<H],
                actual_nonvacuous_old_odd_passes=nonnullodd,
                same_high_covers_per_block=q,same_high_span_sum_per_block=expected_span,
                literal_small_rectangle_checks=literal_rectangles,
                selected_same_high_events=selected,small_occupancy_classes=small,
                actual_passes=len(records),totals=totals,records=records)


def classify_small():
    checks=events=0
    for H,R in ((2,2),(4,4),(8,4),(16,8),(32,16),(64,32)):
        m=R*H//2;g=H+1;half=H//2
        a=[v for r in range(m) for v in (m+r,r)];hist=[0]*(half+1)
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g and a[j-g]>key:
                u=a[j-g]-m;b=key;t=(b-u-half)//g
                assert b-u-half==t*g and t>=0
                assert i==2*u+(2*t+1)*g and j-g==2*u+t*g
                h=sum(key<v<a[j-g] for v in a[j-g+1:j])
                assert h==min(u,half)
                hist[h]+=1;events+=1
                a[j]=a[j-g];j-=g
            a[j]=key
        for s in range(half):
            expected=sum(max(0,1+(m-1-half-u)//g) for u in range(s+1))
            assert sum(hist[:s+1])==expected;checks+=1
    return dict(exact_all_event_occupancy_checks=events,exact_all_small_class_counts=checks)


def apery(H,gaps):
    coins={}
    for gap in gaps:
        res=gap%H
        if res and (res not in coins or gap<coins[res]):coins[res]=gap
    dist=[10**60]*H;dist[0]=0;heap=[(0,0)]
    while heap:
        cost,res=heappop(heap)
        if cost!=dist[res]:continue
        for shift,gap in coins.items():
            nr=(res+shift)%H;nc=cost+gap
            if nc<dist[nr]:dist[nr]=nc;heappush(heap,(nc,nr))
    assert max(dist)<10**60
    return dist


def minimum_high_history(H,N,gaps,prior_word,target,label):
    dist=apery(H,gaps)
    low=[i for i in range(N) if i<dist[i%H]]
    high=[i for i in range(N) if i>=dist[i%H]]
    assert high[0]==0
    a=[None]*N
    for rank,i in enumerate(low+high):a[i]=rank
    A=len(low);records=[];totals=dict(moves=0,comparisons=0,scans=0);oldodd=0
    for gap in prior_word:
        W,C,scan,_=insertion(a,gap);assert W==0
        oldodd+=gap<N and gap%2
        records.append(dict(gap=gap,kind='actual_inert_prior',moves=W,comparisons=C,scans=scan))
        for key,value in zip(totals,(W,C,scan)):totals[key]+=value
    assert oldodd>0
    expected=[ell for ell in range(1,(N-1)//target+1) if ell*target<dist[ell*target%H]]
    W=C=0;events=[]
    for i in range(target,N):
        key=a[i];j=i
        while j>=target:
            C+=1
            if a[j-target]<key:break
            if a[j-target]==A:
                h=sum(key<x<A for x in a[j-target+1:j])
                assert h==0 and key<A and i%target==0
                events.append(dict(outer=i,coefficient=i//target,left=j-target,right=j,
                                   high=A,low=key,span=A-key,actual_rectangle=h))
            a[j]=a[j-target];j-=target;W+=1
        a[j]=key
    assert [e['coefficient'] for e in events]==expected
    records.append(dict(gap=target,kind='actual_target',moves=W,comparisons=C,scans=N-target))
    for key,value in zip(totals,(W,C,N-target)):totals[key]+=value
    smooth=set();v=1
    while v<N:
        w=v
        while w<N:smooth.add(w);w*=3
        v*=2
    for gap in sorted(smooth,reverse=True):
        W,C,scan,_=insertion(a,gap)
        records.append(dict(gap=gap,kind='actual_pratt_suffix',moves=W,comparisons=C,scans=scan))
        for key,value in zip(totals,(W,C,scan)):totals[key]+=value
    assert a==list(range(N))
    return dict(label=label,H=H,N=N,target=target,minimum_high_original_rank=A,
                actual_nonvacuous_old_odd_passes=oldodd,actual_same_high_covers=len(events),
                exact_normalized_holes=expected,minimum_high_events=events,
                actual_passes=len(records),totals=totals,records=records)


def minimum_high_audits():
    formula_checks=0
    for H in (4,8,16,32):
        for R in (2,4,8,16,32):
            if R>H:continue
            G=R*H+1;dist=apery(H,[H,G]);g=H+1
            actual=sum(ell*g<dist[ell*g%H] for ell in range(1,max(dist)//g+1))
            expected=((R-1)*(H-2)+H+1-gcd(R-1,H+1))//2
            assert actual==expected;formula_checks+=1
    H=16;R=4;G=R*H+1;N=1024
    toy=minimum_high_history(H,N,[H,G],[H,G],H+1,'two-genuine-held-orders')
    assert toy['actual_same_high_covers']==29
    full=[]
    for c in (1,3):
        H=256;B=16;R=2;rho=15;S=[1,3];lam=rho-sum(B**a for a in S)
        gaps=[H];d=B
        while d<H:gaps.append(H+c*d%H);d*=B
        for depth in range(1,20):
            anchor=H*R**depth;oldc=c*pow(lam,depth,anchor)%anchor;d=1
            while d<anchor:gaps.append(anchor+oldc*d%anchor);d*=B
            dist=apery(H,gaps)
            if H*R**(depth+1)>max(dist):break
        else:raise AssertionError('uncertified old cutoff')
        N=H;topdepth=0
        while N<=max(dist)+2*H:N*=R;topdepth+=1
        prior=[]
        for k in range(topdepth,-1,-1):
            anchor=H*R**k;unit=c*pow(lam,k,anchor)%anchor
            prior.append(anchor);ds=[];d=1
            while d<anchor:ds.append(d);d*=B
            if not k:ds=ds[1:]
            prior.extend(anchor+unit*d%anchor for d in ds[::-1])
        case=minimum_high_history(H,N,gaps,prior,H+c%H,'actual-full-irregular-prefix')
        case.update(B=B,R=R,rho=rho,irregular_far_set=S,current_unit=c,
                    certified_old_depth=depth,maximum_apery=max(dist),
                    omitted_old_anchor_lower=H*R**(depth+1))
        full.append(case)
    return dict(exact_two_order_hole_formulas=formula_checks,toy=toy,full_irregular_words=full)


def main():
    records=[run(8,4,2,7,[1],2),run(16,4,2,15,[1,3],2)]
    escape_audit=classify_small()
    escapes=[fullprefix_escapes(64,64,16,63,[1,3]),
             fullprefix_escapes(65536,16,4,15,[1,3])]
    minimum_high=minimum_high_audits()
    result=dict(scope='Actual irregular full-prefix coarse edges, repeated same-high escapes, alternating-family packing and minimum-high normalized-hole saturation; complete ordinary words and real sorting suffixes; no general fee upper',records=records,escape_formula_audit=escape_audit,fullprefix_escape_histories=escapes,minimum_high_audit=minimum_high)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(scope=result['scope'],edge_summary=[{k:x[k] for k in ('B','m','R','rho','far_set','H','N','original_rank_span','inert_old_passes','inert_current_higher_passes','actual_passes','totals')} for x in records],escape_formula_audit=escape_audit,
                          escape_summary=[{k:x[k] for k in ('H','B','R','rho','far_set','L','N','active_irregular_places','actual_nonvacuous_old_odd_passes','same_high_covers_per_block','same_high_span_sum_per_block','literal_small_rectangle_checks','small_occupancy_classes','actual_passes','totals')} for x in escapes],
                          minimum_high_summary=[{k:x[k] for k in ('label','H','N','target','minimum_high_original_rank','actual_nonvacuous_old_odd_passes','actual_same_high_covers','actual_passes','totals')} for x in [minimum_high['toy']]+minimum_high['full_irregular_words']])))


if __name__=='__main__':main()
