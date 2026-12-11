"""Fresh same-history dynamic roles; no frozen driver/audit invocation."""
import json
from collections import Counter
from pathlib import Path
from random import Random
from scratch_root_oct27_mixed_span_successors import requests

def held(a,k):
    return all(a[i]<a[i+k] for i in range(max(0,len(a)-k)))

def analyze(source,bits):
    n=len(source);a=list(source);req=list(requests(n,bits));stats=Counter();bank=None;roles={};future=[]
    for index,(H,C,orig,g) in enumerate(req):
        q,r=divmod(g,H)
        eligible=g==orig and r and r.bit_count()%2==0
        identity=(H,r) if eligible else None
        if identity!=bank:
            bank=identity;roles={}
            if eligible:
                future=[]
                for H1,C1,o1,h in req[index:]:
                    if H1!=H or h!=o1 or h%H!=r:break
                    future.append(h)
                stats['banks']+=1
        if eligible:
            assert future[0]==g
            future=future[1:]
            for h in future:
                assert held(a,g+h) and held(a,2*g+h)
                stats['future_pair_double_orders']+=1
            # Certificates made by every earlier successful site.
            for site,role in roles.items():
                for h in [g]+future:
                    if role=='S' and site>=h:assert a[site-h]<a[site]
                    if role=='T' and site+h<n:assert a[site]<a[site+h]
                    stats['live_role_certificates']+=1
        used=set();events=[]
        for root in range(g,n):
            j=root
            while j>=g:
                stats['comparisons']+=1
                if a[j-g]<a[j]:break
                i=j-g
                assert i not in used and j not in used
                used.update((i,j));events.append((i,j))
                if eligible:
                    assert roles.get(i,'S')=='S' and roles.get(j,'T')=='T'
                    roles[i]='S';roles[j]='T'
                a[i],a[j]=a[j],a[i];stats['moves']+=1;j-=g
        stats['scans']+=n-g
        if eligible:
            stats['record_events']+=len(events)
            for site,role in roles.items():
                for h in future:
                    if role=='S' and site>=h:assert a[site-h]<a[site]
                    if role=='T' and site+h<n:assert a[site]<a[site+h]
                    stats['post_role_certificates']+=1
            if not future:
                sources=[i for i,role in roles.items() if role=='S']
                targets=[i for i,role in roles.items() if role=='T']
                assert not(set(sources)&set(targets))
                stats['source_site_bank_incidence']+=len(sources)
                stats['sink_site_bank_incidence']+=len(targets)
    assert a==list(range(n))
    return dict(n=n,bits=bits,**stats)

def main():
    rng=Random(2710727);rows=[]
    old=[json.loads(s) for s in Path('scratch-root-oct27-gray-wholeword-witnesses.jsonl').read_text(encoding='utf-8-sig').splitlines()]
    for x in old:rows.append(analyze(x['input'],x['B'].bit_length()-1))
    for n in (17,33,64,65,128,129,256,512):
        for bits in (2,3,4,5):
            for _ in range(4):
                x=list(range(n));rng.shuffle(x);rows.append(analyze(x,bits))
    counts=Counter()
    for row in rows:
        counts.update({k:v for k,v in row.items() if k not in ('n','bits')})
    out=dict(histories=len(rows),counts=dict(counts),rows=rows,scope='All-size proof in companion note; finite original-input replay confirms persistent dynamic role certificates. No entry triple-order claim; all moves/comparisons/scans retained.')
    Path('scratch-agent-oct27-joint-geometry-dynamic-role-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(histories=len(rows),**counts)))
if __name__=='__main__':main()
