"""Fresh cross-residue actual fixed-role and future-edge inventory audit."""
import json
from collections import Counter
from pathlib import Path
from random import Random
from scratch_root_oct27_mixed_span_successors import requests

def held(a,k):return all(a[i]<a[i+k] for i in range(max(0,len(a)-k)))
def eligible(H,o,g):return g==o and g%H and g!=3*(g&-g)
def analyze(source,bits):
 a=list(source);n=len(a);req=list(requests(n,bits));stats=Counter();active=None
 for t,(H,C,o,g) in enumerate(req):
  v=g&-g;identity=(H,v) if eligible(H,o,g) else None
  if identity!=active:
   active=identity
   if active:
    future=[]
    for H2,C2,o2,h in req[t:]:
     if not eligible(H2,o2,h) or (H2,h&-h)!=active:break
     future.append(h)
    entry=a[:];roles={};entry_edges={}
    for h in future:
     for i in range(n-h):
      if a[i]>a[i+h]:
       assert roles.get(i,'S')=='S' and roles.get(i+h,'T')=='T'
       roles[i]='S';roles[i+h]='T';entry_edges[i,i+h]=(a[i],a[i+h])
    stats['valuation_banks']+=1;stats['entry_inverted_edges']+=len(entry_edges)
    stats['entry_role_site_incidence']+=len(roles)
    if len({h%H for h in future})>1:stats['multiple_residue_banks']+=1
    # Per-cut binary initial stock, no independent population resets.
    initial_cut=[sum(role=='S' and a[i]>k for i,role in roles.items()) for k in range(n-1)]
    sink_cut=[sum(role=='T' and a[i]<=k for i,role in roles.items()) for k in range(n-1)]
    cut_consumed=[0]*(n-1);consumed=set()
  if active:
   assert future[0]==g;future=future[1:]
   for h in future:
    assert held(a,g+h) and held(a,2*g+h)
    stats['all_future_orders']+=1
   before=a[:]
  used=set()
  for root in range(g,n):
   j=root
   while j>=g:
    stats['comparisons']+=1
    if a[j-g]<a[j]:break
    i=j-g;A,B=a[i],a[j]
    assert i not in used and j not in used;used.update((i,j))
    if active:
     assert roles[i]=='S' and roles[j]=='T'
     assert (i,j) in entry_edges and (i,j) not in consumed
     consumed.add((i,j));EA,EB=entry_edges[i,j]
     assert EB<=B<A<=EA
     for k in range(B,A):cut_consumed[k]+=1
     stats['bank_moves']+=1;stats['bank_rank_span']+=A-B
    a[i],a[j]=B,A;stats['moves']+=1;j-=g
  stats['scans']+=n-g
  if active:
   for h in future:
    for i in range(n-h):
     if a[i]>a[i+h]:
      assert before[i+h]<=a[i+h]<a[i]<=before[i]
      assert (i,i+h) in entry_edges
      stats['future_inventory_inclusions']+=1
   for k,w in enumerate(cut_consumed):assert w<=min(initial_cut[k],sink_cut[k])
   if not future:
    assert len(consumed)<=len(entry_edges)
    stats['cut_stock_bound']+=sum(min(x,y) for x,y in zip(initial_cut,sink_cut))
    stats['bank_consumed_edges']+=len(consumed)
 assert a==list(range(n))
 return dict(n=n,bits=bits,**stats)
def main():
 rng=Random(2710728);rows=[]
 for line in Path('scratch-root-oct27-gray-wholeword-witnesses.jsonl').read_text(encoding='utf-8-sig').splitlines():
  x=json.loads(line);rows.append(analyze(x['input'],x['B'].bit_length()-1))
 for n in (17,33,64,65,128,129,256,512):
  for bits in (2,3,4,5):
   for _ in range(4):
    x=list(range(n));rng.shuffle(x);rows.append(analyze(x,bits))
 counts=Counter()
 for row in rows:counts.update({k:v for k,v in row.items() if k not in ('n','bits')})
 out=dict(histories=len(rows),counts=dict(counts),rows=rows,scope='One ordinary original input, entire compiled fixed word. Nonexceptional nonzero valuation blocks retain roles across all residues. Entry edge pools, actual microevents, cut stocks and all W/C/scans explicit. No asymptotic ordinary upper inferred.')
 Path('scratch-agent-oct27-joint-geometry-valuation-inventory-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
 print(json.dumps(dict(histories=len(rows),**counts)))
if __name__=='__main__':main()
