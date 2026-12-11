"""Pay overlap edges by actual sequential triple cancellations, not snapshots."""
import json
from collections import Counter
from itertools import permutations
from pathlib import Path
from random import Random
from scratch_root_oct27_mixed_span_successors import requests


def run_pass(a,g,start_id):
    events=[];used=set();comp=0
    for i in range(g,len(a)):
        j=i
        while j>=g:
            comp+=1
            if a[j-g]<a[j]:break
            left,right=j-g,j;A,B=a[left],a[right]
            assert A not in used and B not in used
            used.update((A,B))
            middle=[(k,a[k]) for k in range(left+1,right) if B<a[k]<A]
            events.append(dict(id=start_id+len(events),i=left,j=right,A=A,b=B,
                               delta=A-B,middle=middle,occupancy=len(middle)))
            a[left],a[right]=B,A;j-=g
    return events,comp


def check(pre,src,nxt,g,h,D):
    m=(g-h)//D;s=m*D
    assert g>h>0 and g-h==s
    bystart={e['i']:e for e in src}
    successor={(e['i'],e['j']):e for e in nxt}
    stats=Counter();witness_ids=set();receivers=set();links=[]
    for e in src:
        left=bystart.get(e['i']-s)
        blocked=left is not None and left['A']>e['b']
        if blocked:
            stats['blocked_edges']+=1
            for k in range(m):
                pred=bystart[left['i']+k*D]
                assert pred['id']<e['id']
                assert e['b']<pred['A']<e['A']
                assert (pred['j'],pred['A']) in e['middle']
                token=(e['id'],pred['A'])
                assert token not in witness_ids
                witness_ids.add(token)
            assert e['occupancy']>=m
            stats['funded_triples']+=m
        if e['occupancy']<m:
            assert not blocked
            child=successor[e['i'],e['i']+h]
            assert child['A']==e['b'] and child['b']<e['b']
            assert child['id'] not in receivers
            receivers.add(child['id'])
            links.append((e,child))
            stats['sparse_sources']+=1
            stats['sparse_nonunit_sources']+=e['delta']>1
    assert stats['funded_triples']<=sum(e['occupancy'] for e in src)
    assert m*stats['blocked_edges']==stats['funded_triples']
    return stats,links,witness_ids


def analyze(source,bits):
    a=list(source);serial=0;last=None;total=Counter();tokens=set();edge_map={};incoming=set()
    inv0=sum(source[i]>source[j] for i in range(len(source)) for j in range(i+1,len(source)))
    for H,C,original,g in requests(len(a),bits):
        pre=a[:];events,cc=run_pass(a,g,serial);serial+=len(events)
        total['moves']+=len(events);total['comparisons']+=cc;total['scans']+=len(a)-g
        total['all_actual_triples']+=sum(e['occupancy'] for e in events)
        if last:
            oldH,oldr,oldq,oldg,oldpre,oldsrc=last
            assert H==oldH and g==oldq//2*H+oldr
            stats,links,newtokens=check(oldpre,oldsrc,events,oldg,g,H)
            assert not(tokens & newtokens);tokens |=newtokens
            total.update(stats)
            for parent,child in links:
                assert parent['id'] not in edge_map and child['id'] not in incoming
                edge_map[parent['id']]=(child['id'],parent['A'],parent['b'],child['b'])
                incoming.add(child['id'])
        q,r=divmod(g,H)
        last=(H,r,q,g,pre,events) if g==original and r and not r.bit_count()%2 and q>=2 else None
    assert a==list(range(len(a))) and last is None
    assert total['moves']+2*total['all_actual_triples']==inv0
    assert total['funded_triples']==len(tokens)<=total['all_actual_triples']
    visited=set();max_chain=0; chains=0
    for root in edge_map:
        if root in incoming:continue
        node=root;length=0;rankloss=0;first_high=edge_map[root][1];last_high=first_high
        while node in edge_map:
            assert node not in visited;visited.add(node)
            child,A,B,c=edge_map[node]
            assert A==last_high
            rankloss+=A-B;last_high=B;node=child;length+=1
        assert rankloss==first_high-last_high
        chains+=1;max_chain=max(max_chain,length)
    assert len(visited)==len(edge_map)
    return dict(n=len(a),bits=bits,initial_inversions=inv0,
                sparse_chains=chains,max_sparse_chain_edges=max_chain,**dict(total))


def main():
    stats=Counter();rows=[]
    for n in range(3,8):
        for x in permutations(range(n)):
            for D in range(1,n):
                if not all(x[i]<x[i+D] for i in range(n-D)):continue
                for g in range(D+1,n):
                    for h in range(g-D,0,-D):
                        a=list(x)
                        try:src,_=run_pass(a,g,0);nxt,_=run_pass(a,h,len(src))
                        except AssertionError:continue
                        res,_,_=check(x,src,nxt,g,h,D)
                        stats['arbitrary_small_transitions']+=1
                        stats['small_blocked_edges']+=res['blocked_edges']
    rng=Random(271064)
    oldrows=[json.loads(s) for s in Path('scratch-root-oct27-gray-wholeword-witnesses.jsonl').read_text(encoding='utf-8-sig').splitlines()]
    for old in oldrows:rows.append(analyze(old['input'],old['B'].bit_length()-1))
    for n in (33,64,65,128,129,256,512):
        for bits in (2,3,4,5):
            for _ in range(4):
                x=list(range(n));rng.shuffle(x);rows.append(analyze(x,bits))
    for r in rows:
        for k,v in r.items():
            if k not in ('n','bits','max_sparse_chain_edges'):stats[k]+=v
    stats['complete_histories']=len(rows)
    stats['max_sparse_chain_edges']=max(r['max_sparse_chain_edges'] for r in rows)
    result=dict(counts=dict(stats),rows=rows,scope='All-size local proof separately documented; finite actual sequential validation. Weighted blocking edges funded without duplicate triple tokens; global stock can still be quadratic.')
    Path(__file__).with_name('scratch-root-oct27-blocker-triple-payment-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(stats),flush=True)


if __name__=='__main__':main()
