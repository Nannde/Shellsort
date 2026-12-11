"""Exact ready-set discovery for companion-only acquisition, finite upper only."""
import argparse
import json
from pathlib import Path
import time
from functools import lru_cache


def close(S,g,n):
    mask=(1<<n)-1
    while g<n:S=(S|S<<g)&mask;g*=2
    return S


def discover(k,policy,seconds):
    n=3*4**k+1;g=3**k;hs=[4**j*3**(k-j)-g for j in range(2,k+1)]
    goal=1
    for h in hs:goal=close(goal,h,n)
    allowed=[a for a in range(1,n) if goal>>a&1];mask=(1<<n)-1
    S=1;word=[];first=None;history=[];deadline=time.monotonic()+seconds
    smooths=set();x=1
    while x<n:
        y=x
        while y<n:smooths.add(y);y*=3
        x*=2
    focus=hs[0]
    def residual(state):
        price=0
        for a in sorted({focus*s for s in smooths if focus*s<n},reverse=True):
            if not state>>a&1:
                assert all(p>=n or state>>p&1 for p in(2*a,3*a))
                price+=n-a;state=(state|state<<a)&mask
        return price
    while S!=goal:
        if time.monotonic()>deadline:return dict(k=k,policy=policy,status='TIME_LIMIT',word=word)
        ready=[a for a in allowed if not S>>a&1 and all(p>=n or S>>p&1 for p in(2*a,3*a))]
        assert ready
        if policy=='paid_joint':focus=next(h for h in hs if not S>>h&1)
        old_residual=residual(S) if policy in('paid_ray','paid_joint') else 0
        def score(a):
            T=(S|S<<a)&mask
            missing=[i for i in range(hs[0],n,hs[0]) if not T>>i&1]
            holes=len(missing);conductor=missing[-1] if missing else 0
            if policy=='holes':return(-holes,-conductor,T.bit_count()-S.bit_count(),a)
            if policy=='conductor':return(-conductor,-holes,T.bit_count()-S.bit_count(),a)
            # Integer tuple uses exact ratio comparison via Fraction.
            from fractions import Fraction
            if policy in('paid_ray','paid_joint'):return(Fraction(old_residual-residual(T),n-a),-holes,a)
            return(Fraction(T.bit_count()-S.bit_count(),n-a),-holes,a)
        a=max(ready,key=score);T=(S|S<<a)&mask
        mixed=all(a%h for h in hs)
        history.append(dict(gap=a,ready_count=len(ready),new_orders=T.bit_count()-S.bit_count(),mixed=mixed))
        S=T;word.append(a)
        if first is None and S>>hs[0]&1:first=dict(passes=len(word),scans=sum(n-a for a in word))
    return dict(k=k,n=n,policy=policy,status='VERIFIED_FEASIBLE_PREFIX',word=word,
                scans=sum(n-a for a in word),first_h2=first,history=history,
                scope='Full C_k ready set and exact parents; heuristic objective, no optimality claim.')


def joint_lookahead(k,aggregation,seconds):
    n=3*4**k+1;g=3**k;hs=[4**j*3**(k-j)-g for j in range(2,k+1)]
    goal=1
    for h in hs:goal=close(goal,h,n)
    allowed=[a for a in range(1,n) if goal>>a&1];mask=(1<<n)-1
    cones=[]
    for h in hs:
        values=set();x=h
        while x<n:
            y=x
            while y<n:values.add(y);y*=3
            x*=2
        cones.append(sorted(values,reverse=True))
    @lru_cache(maxsize=100000)
    def profile(state):
        fees=[]
        for h,cone in zip(hs,cones):
            T=state;price=0
            for a in cone:
                if T>>a&1:continue
                assert all(p>=n or T>>p&1 for p in(2*a,3*a))
                price+=n-a;T=(T|T<<a)&mask
            assert T>>h&1;fees.append(price)
        return tuple(fees)
    agg=sum if aggregation=='sum' else max
    S=1;word=[];history=[];first=None;started=time.monotonic();evaluations=0
    while S!=goal:
        before=profile(S);start_value=agg(before);best=None;ready_count=0
        for a in allowed:
            if S>>a&1 or any(p<n and not S>>p&1 for p in(2*a,3*a)):continue
            ready_count+=1;T=(S|S<<a)&mask
            options=[(T,(a,))]
            for b in allowed:
                if T>>b&1 or any(p<n and not T>>p&1 for p in(2*b,3*b)):continue
                options.append(((T|T<<b)&mask,(a,b)))
            for U,moves in options:
                if time.monotonic()-started>seconds:
                    return dict(k=k,n=n,policy='joint2_'+aggregation,status='TIME_LIMIT',word=word,
                                history=history,seconds=time.monotonic()-started,evaluations=evaluations)
                after=profile(U);cost=sum(n-x for x in moves);gain=start_value-agg(after)
                key=(gain-cost,-agg(after),-cost,moves)
                evaluations+=1
                if best is None or key>best[0]:best=(key,U,moves,after,cost,gain)
        assert best is not None
        _,U,moves,after,cost,gain=best;steps=[]
        for a in moves:
            assert not S>>a&1 and all(p>=n or S>>p&1 for p in(2*a,3*a))
            entry=profile(S);T=(S|S<<a)&mask;exit_profile=profile(T)
            steps.append(dict(gap=a,actual_scans=n-a,entry_residuals=list(entry),exit_residuals=list(exit_profile),
                              improved_targets=[h for h,x,y in zip(hs,entry,exit_profile) if y<x],
                              mixed=all(a%h for h in hs),closure_before=hex(S),closure_after=hex(T)))
            S=T;word.append(a)
            if first is None and S>>hs[0]&1:first=dict(passes=len(word),scans=sum(n-x for x in word))
        assert S==U
        history.append(dict(selected=list(moves),ready_first_count=ready_count,actual_scans=cost,
                            residual_before=list(before),residual_after=list(after),aggregate_gain=gain,
                            heuristic_net=gain-cost,steps=steps))
    return dict(k=k,n=n,policy='joint2_'+aggregation,status='VERIFIED_FEASIBLE_PREFIX',word=word,
                scans=sum(n-a for a in word),first_h2=first,history=history,evaluations=evaluations,
                seconds=time.monotonic()-started,
                scope='Complete one/two-step ready search; aggregate residual credit is heuristic, no optimality claim.')


def band_union(k,order):
    n=3*4**k+1;g=3**k;hs=[4**j*3**(k-j)-g for j in range(2,k+1)]
    support=set()
    for h in hs:
        a=h
        while a<n:
            b=a
            while b<n:support.add(b);b*=3
            a*=2
    candidates=sorted(support,key=(lambda a:(-a.bit_length(),a)) if order=='ascending_band' else lambda a:-a)
    S=1;word=[];skipped=[];mask=(1<<n)-1
    for h in candidates:
        if S>>h&1:skipped.append(h);continue
        assert all(p>=n or S>>p&1 for p in(2*h,3*h))
        word.append(h);S=(S|S<<h)&mask
    goal=1
    for h in hs:goal=close(goal,h,n)
    assert S==goal
    return dict(k=k,n=n,policy=order,status='VERIFIED_FEASIBLE_PREFIX',word=word,
                scans=sum(n-h for h in word),skipped=skipped,candidate_support=len(support),
                scope='Explicit whole-support order with true matching parents; no optimality claim.')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('k',type=int,nargs='+');p.add_argument('--seconds',type=float,default=30)
    p.add_argument('--joint2',action='store_true')
    p.add_argument('--bands',action='store_true')
    p.add_argument('--output',default='scratch_constructive_companion_ray_greedy.json');a=p.parse_args()
    rows=[]
    for k in a.k:
        if a.bands:
            for order in('descending','ascending_band'):
                r=band_union(k,order);rows.append(r)
                print(json.dumps({key:value for key,value in r.items() if key not in('word','skipped','scope')}),flush=True)
            continue
        if a.joint2:
            for aggregation in('sum','max'):
                r=joint_lookahead(k,aggregation,a.seconds);rows.append(r)
                print(json.dumps({key:value for key,value in r.items() if key not in('word','history','scope')}),flush=True)
            continue
        for policy in('holes','conductor','density','paid_ray','paid_joint'):
            r=discover(k,policy,a.seconds);rows.append(r)
            print(json.dumps({key:value for key,value in r.items() if key not in('word','history','scope')}),flush=True)
    Path(a.output).write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
