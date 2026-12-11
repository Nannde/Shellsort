"""Independent contracted-pair DAG audit on actual finite Pratt birth bands."""
from collections import deque
from pathlib import Path
import json
from verify_pratt_selected_capacity_root import word,birth,chains,costsort

cases=swaps=passes=0
for B in (20,32,48,64,96,128,192,256,384):
    bands,H=birth(B);Q=word(B)
    for h,K in bands.items():
        for q in Q:
            if q<=h:continue
            matching=[(c[i],c[i+1]) for c in chains(K,q) for i in range(0,len(c)-1,2)]
            if not matching:continue
            assert all(v-u==q for u,v in matching)
            owner={};blocks=[]
            for u,v in matching:
                k=len(blocks);blocks.append((u,v));owner[u]=owner[v]=k
            for u in K:
                if u not in owner:owner[u]=len(blocks);blocks.append((u,))
            arcs=[set() for _ in blocks]
            for r in Q:
                if r<=q:continue
                for c in chains(K,r):
                    for u,v in zip(c,c[1:]):
                        assert v-u>q and owner[u]!=owner[v]
                        arcs[owner[u]].add(owner[v])
            deg=[0]*len(blocks)
            for a in arcs:
                for v in a:deg[v]+=1
            ready=deque(i for i,d in enumerate(deg) if not d);order=[]
            while ready:
                u=ready.popleft();order.append(u)
                for v in arcs[u]:
                    deg[v]-=1
                    if not deg[v]:ready.append(v)
            assert len(order)==len(blocks)
            x={};offset=0
            for k in order:
                block=blocks[k]
                if len(block)==2:
                    u,v=block;x[u]=offset+1;x[v]=offset
                else:x[block[0]]=offset
                offset+=len(block)
            assert sorted(x.values())==list(range(len(K)))
            original=dict(x)
            for r in Q:
                if r<q:break
                inv=[(x[u],x[v]) for c in chains(K,r) for ii,u in enumerate(c) for v in c[ii+1:] if x[u]>x[v]]
                paid,x=costsort(K,x,r);passes+=1
                if r>q:assert paid==0
                else:
                    assert paid==len(matching)==len(inv)
                    assert all(a-b==1 for a,b in inv)
            cases+=1;swaps+=len(matching)
result=dict(actual_birth_band_contracted_DAGs=cases,consecutive_rank_target_pairs=swaps,
            actual_sorted_chain_prefix_and_target_passes=passes,passed=True)
Path('scratch-forced-survival-root-audit.json').write_text(json.dumps(result,indent=2),encoding='utf8')
print(json.dumps(result))
