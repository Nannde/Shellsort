"""Actual record-boundary rank-span budget with independent event accounting."""
import json
from collections import Counter
from fractions import Fraction
from itertools import permutations
from pathlib import Path
from random import Random
from scratch_root_oct27_blocker_triple_payment import run_pass
from scratch_root_oct27_mixed_span_successors import requests


def transition(pre,src,nxt,g,h,D):
    m=(g-h)//D;s=m*D
    by={e['i']:e for e in src};tar={(e['i'],e['j']):e for e in nxt}
    boundary={};shared={};blocked=0
    runheads=[]
    for i,e in by.items():
        if i-s not in by:
            runheads.append(i)
            child=tar[i,i+h]
            assert child['A']==e['b'] and child['delta']>=m
            assert child['id'] not in boundary
            boundary[child['id']]=child
        if i+s not in by:
            child=tar[e['j']-h,e['j']]
            assert child['b']==e['A'] and child['delta']>=m
            assert child['id'] not in boundary
            boundary[child['id']]=child
        prev=by.get(i-s)
        if prev:
            if prev['A']>e['b']:
                blocked+=1
                assert e['occupancy']>=m
            else:
                child=tar[i,i+h]
                assert (child['A'],child['b'])==(e['b'],prev['A'])
                assert child['id'] not in shared
                shared[child['id']]=child
    assert not(boundary.keys() & shared.keys())
    assert len(boundary)==2*len(runheads)
    assigned=boundary.keys() | shared.keys()
    assert len(assigned)==len(src)-blocked+len(runheads)
    fresh=[e for e in nxt if e['id'] not in assigned]
    assert len(nxt)==len(boundary)+len(shared)+len(fresh)
    assert all(e['id'] in shared or e in fresh for e in nxt if e['delta']<m)
    assert 2*m*len(runheads)<=sum(e['delta'] for e in boundary.values())
    # Transport energy of one next pass is measured on its actual entry/output.
    paid_energy=sum(2*h*e['delta'] for e in boundary.values())
    assert paid_energy>=4*h*m*len(runheads)
    untouched=imported=0
    if all(pre[i]<pre[i+g+h] for i in range(max(0,len(pre)-g-h))):
        touched={p for e in src for p in (e['i'],e['j'])}
        for e in fresh:
            u,v=e['i'],e['j']
            if u not in touched and v not in touched:
                assert (pre[u],pre[v])==(e['A'],e['b'])
                untouched+=1
            else:
                left=by[u-g];right=by[v]
                assert right['i']-left['i']==g+h
                assert left['b']<right['b']<left['A']<right['A']
                assert (e['A'],e['b'])==(left['A'],right['b'])
                assert pre[u-g]>pre[v+g]
                assert (u-g)+(v+g)==u+v
                imported+=1
        assert untouched+imported==len(fresh)
    return dict(m=m,h=h,runs=len(runheads),sources=len(src),blocked=blocked,
                boundary_events=len(boundary),boundary_rank_span=sum(e['delta'] for e in boundary.values()),
                boundary_energy=paid_energy,shared_events=len(shared),fresh_events=len(fresh),
                fresh_untouched=untouched,fresh_inward_imports=imported,
                boundary_ids=set(boundary),shared_ids=set(shared))


def analyze(source,bits):
    a=list(source);pending=None;serial=0;cnt=Counter();boundary_ids=set();weighted=Fraction(0)
    for H,C,original,g in requests(len(a),bits):
        pre=a[:];ev,cc=run_pass(a,g,serial);serial+=len(ev)
        cnt['moves']+=len(ev);cnt['comparisons']+=cc;cnt['scans']+=len(a)-g
        drop=sum((i-pre[i])**2-(i-a[i])**2 for i in range(len(a)))
        assert drop==sum(2*g*e['delta'] for e in ev)
        if pending:
            oldH,r,q,oldg,oldpre,src=pending
            assert H==oldH and g==q//2*H+r
            assert all(oldpre[i]<oldpre[i+oldg+g] for i in range(max(0,len(a)-oldg-g)))
            assert all(oldpre[i]<oldpre[i+2*oldg+g] for i in range(max(0,len(a)-2*oldg-g)))
            t=transition(oldpre,src,ev,oldg,g,H)
            assert t['fresh_inward_imports']==0 and t['fresh_untouched']==t['fresh_events']
            assert not boundary_ids & t['boundary_ids'];boundary_ids |=t['boundary_ids']
            assert all(pre[i]<pre[i+oldg+g] for i in range(max(0,len(a)-oldg-g)))
            for k in ('runs','sources','blocked','boundary_events','boundary_rank_span','boundary_energy','shared_events','fresh_events','fresh_untouched','fresh_inward_imports'):
                cnt[k]+=t[k]
            weighted+=Fraction(drop,4*g*t['m'])
            assert t['runs']<=Fraction(drop,4*g*t['m'])
        q,r=divmod(g,H)
        pending=(H,r,q,g,pre,ev) if original==g and r and r.bit_count()%2==0 and q>=2 else None
    assert pending is None and a==list(range(len(a)))
    q0=sum((i-source[i])**2 for i in range(len(a)))
    assert cnt['boundary_energy']<=q0
    assert cnt['boundary_events']==len(boundary_ids)==2*cnt['runs']
    return dict(n=len(a),bits=bits,initial_energy=q0,weighted_actual_run_budget=str(weighted),**dict(cnt))


def main():
    small=0
    for n in range(3,8):
        for x in permutations(range(n)):
            for D in range(1,n):
                if not all(x[i]<x[i+D] for i in range(n-D)):continue
                for g in range(D+1,n):
                    for h in range(g-D,0,-D):
                        a=list(x)
                        try:src,_=run_pass(a,g,0);nxt,_=run_pass(a,h,len(src))
                        except AssertionError:continue
                        transition(x,src,nxt,g,h,D);small+=1
    rows=[];rng=Random(271066)
    for old in [json.loads(s) for s in Path('scratch-root-oct27-gray-wholeword-witnesses.jsonl').read_text(encoding='utf-8-sig').splitlines()]:
        rows.append(analyze(old['input'],old['B'].bit_length()-1))
    for n in (33,64,65,128,129,256,512):
        for bits in (2,3,4,5):
            for _ in range(4):
                x=list(range(n));rng.shuffle(x);rows.append(analyze(x,bits))
    sums=Counter()
    for row in rows:
        for k,v in row.items():
            if k not in ('n','bits','weighted_actual_run_budget'):sums[k]+=v
    out=dict(arbitrary_small_transitions=small,complete_histories=len(rows),counts=dict(sums),rows=rows,
             scope='Actual disjoint boundary event charges; intermediate shared events and fresh events retained. Not a final all-input asymptotic estimate.')
    Path(__file__).with_name('scratch-root-oct27-boundary-span-budget-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(arbitrary_small_transitions=small,complete_histories=len(rows),counts=sums)),flush=True)


if __name__=='__main__':main()
