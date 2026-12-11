"""Exact blocked-successor paths between two real matching passes.

Uses complete ordinary inputs and paid prefixes; old audits never run.
"""
import json
from collections import Counter
from itertools import permutations
from pathlib import Path
from random import Random
from scratch_root_oct27_mixed_span_successors import requests, literal


def check_pair(before, after, final, sources, successors, g, h, D):
    n=len(before); m=(g-h)//D; step=m*D
    assert g>h>0 and (g-h)%D==0
    assert all(before[i]<before[i+D] and after[i]<after[i+D] for i in range(n-D))
    bystart={e['i']:e for e in sources}
    target={(e['i'],e['j']):e for e in successors}
    blocked=[]; productive=[]; degree=Counter(); load=Counter()
    for e in sources:
        i,j,A,B=e['i'],e['j'],e['A'],e['b']
        assert (before[i],before[j],after[i],after[j])==(A,B,B,A)
        # Port at the old lower-key location i, directed right by h.
        low_block=after[i+h]>B
        prev=bystart.get(i-step)
        assert low_block == (prev is not None and prev['A']>B)
        if low_block:
            assert prev['b']<B<prev['A']<A
            blocked.append((prev['i'],i))
            degree[prev['i']]+=1;degree[i]+=1
        else:
            assert (i,i+h) in target
            productive.append((i,'low',target[i,i+h]['id']))
            load[target[i,i+h]['id']]+=1
        high_block=after[j-h]<A
        nxt=bystart.get(i+step)
        assert high_block == (nxt is not None and nxt['b']<A)
        if high_block:
            assert B<nxt['b']<A<nxt['A']
        else:
            assert (j-h,j) in target
            productive.append((i,'high',target[j-h,j]['id']))
            load[target[j-h,j]['id']]+=1
        assert (low_block and high_block) == (prev is not None and prev['A']>B and nxt is not None and nxt['b']<A)
    adjacency={i:[] for i in bystart}
    for i,j in blocked:
        adjacency[i].append(j);adjacency[j].append(i)
    visited=set(); components=[]
    for i in sorted(bystart):
        if i in visited:continue
        stack=[i];comp=[]
        while stack:
            z=stack.pop()
            if z in visited:continue
            visited.add(z);comp.append(z);stack.extend(adjacency[z])
        comp.sort();components.append(comp)
        assert all(v-u==step for u,v in zip(comp,comp[1:]))
        assert sum(p[0] in comp for p in productive)==2
        # The component's numerical intervals form one connected union.
        assert bystart[comp[-1]]['A']-bystart[comp[0]]['b'] >= (len(comp)-1)*m+1
    assert len(productive)==2*len(components)
    assert len(blocked)==len(sources)-len(components)
    assert all(v<=2 for v in load.values())
    assert len(components)<=len(load)<=len(successors)
    spatial_runs=sum(i-step not in bystart for i in bystart)
    double_targets=sum(v==2 for v in load.values())
    assert double_targets==len(components)-spatial_runs
    assert len(load)==len(components)+spatial_runs
    # An incident source spans at least m+1 distinct numeric rank steps.
    assert all(bystart[i]['delta'] >= m+1 for i in degree if degree[i])
    assert (m+1)*len(blocked) <= sum(e['delta'] for e in sources)
    assert (m+1)*(len(sources)+spatial_runs-len(load)) <= sum(e['delta'] for e in sources)
    pos={v:i for i,v in enumerate(final)}
    isolated=nonunit_isolated=old_mx=0
    for i,e in bystart.items():
        if degree[i]==0:
            isolated+=1; nonunit_isolated+=e['delta']>=m
            assert (pos[e['A']],pos[e['b']])==(e['j']-h,e['i']+h)
        if e['delta']<m:
            old_mx+=1
            assert degree[i]==0
    sparse=sum(not any(e['b']<v<e['A'] for v in before[e['i']+1:e['j']]) for e in sources)
    sparse_blocked=sum(degree[e['i']]>0 and not any(e['b']<v<e['A'] for v in before[e['i']+1:e['j']]) for e in sources)
    return dict(sources=len(sources),components=len(components),blocked_edges=len(blocked),
                productive_ports=len(productive),distinct_paying_successors=len(load),
                spatial_runs=spatial_runs,double_load_successors=double_targets,
                fresh_successors=len(successors)-len(load),
                isolated=isolated,isolated_outside_old_span_condition=nonunit_isolated,
                old_mx_sources=old_mx,sparse_sources=sparse,sparse_blocked_sources=sparse_blocked,
                max_component=max(map(len,components),default=0))


def analyze(source,bits):
    a=list(source);totals=Counter();last=None;serial=0; block=None
    for H,C,original,g in requests(len(a),bits):
        before=a[:]
        events,cc=literal(a,g,serial);serial+=len(events)
        totals['moves']+=len(events);totals['comparisons']+=cc;totals['scans']+=len(a)-g
        if last:
            oldH,r,q,oldg,pre,out,src=last
            assert H==oldH and g==q//2*H+r
            result=check_pair(pre,out,a,src,events,oldg,g,H)
            if block is None:
                block=dict(first=len(src),runs=0,blocked=0,fresh=0)
            block['runs']+=result['spatial_runs']
            block['blocked']+=result['blocked_edges']
            block['fresh']+=result['fresh_successors']
            if g==H+r:
                assert block['runs']-block['blocked']+block['fresh']==len(events)-block['first']
                assert block['runs']<=len(events)+block['blocked']
                totals['completed_record_blocks']+=1
                totals['terminal_record_moves']+=len(events)
                totals['initial_record_moves']+=block['first']
                block=None
            for key,value in result.items():
                if key=='max_component':totals[key]=max(totals[key],value)
                else:totals[key]+=value
            totals['record_transitions']+=1
        q,r=divmod(g,H)
        last=(H,r,q,g,before,a[:],events) if (g==original and r and r.bit_count()%2==0 and q>=2) else None
    assert last is None and block is None and a==list(range(len(a)))
    return dict(n=len(a),bits=bits,**dict(totals))


def main():
    totals=Counter();rows=[]
    # Independent small arbitrary D-sorted sources, actual parents not assumed.
    for n in range(3,8):
        for x in permutations(range(n)):
            for D in range(1,n):
                if not all(x[i]<x[i+D] for i in range(n-D)):continue
                for g in range(D+1,n):
                    for h in range(g-D,0,-D):
                        a=list(x)
                        try:src,_=literal(a,g,0)
                        except AssertionError:continue  # outside matching premise
                        after=a[:]
                        try:succ,_=literal(a,h,len(src))
                        except AssertionError:continue
                        result=check_pair(x,after,a,src,succ,g,h,D)
                        totals['arbitrary_small_transition_checks']+=1
                        totals['arbitrary_small_sources']+=len(src)
    rng=Random(271063)
    sources=[json.loads(s) for s in Path('scratch-root-oct27-gray-wholeword-witnesses.jsonl').read_text(encoding='utf-8-sig').splitlines()]
    for old in sources:rows.append(analyze(old['input'],old['B'].bit_length()-1))
    for n in (33,64,65,128,129,256,512):
        for bits in (2,3,4,5):
            for _ in range(4):
                x=list(range(n));rng.shuffle(x);rows.append(analyze(x,bits))
    for row in rows:
        for key,value in row.items():
            if key not in ('n','bits','max_component'):totals[key]+=value
    totals['complete_gray_histories']=len(rows)
    totals['max_component']=max(r.get('max_component',0) for r in rows)
    result=dict(counts=dict(totals),rows=rows,scope='Exact successor/blocker forest on actual adjacent matching passes; component count paid, component sizes not bounded by this result. No final asymptotic theorem.')
    Path(__file__).with_name('scratch-root-oct27-successor-overlap-paths-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(totals),flush=True)


if __name__=='__main__':main()
