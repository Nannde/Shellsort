"""Actual triple payment for fully shared two-level record ancestry."""
import json
from collections import Counter
from pathlib import Path
from random import Random
from fractions import Fraction
from scratch_root_oct27_mixed_span_successors import requests
from scratch_root_oct27_blocker_triple_payment import run_pass

def check(src,nxt,g,h,D):
 s=g-h;by={e['i']:e for e in src};shared={};blocked={}
 for e in src:
  p=by.get(e['i']-s)
  if p:
   if p['A']<e['b']:
    shared[e['i']]=(p,e)
   else:blocked[e['id']]=(p,e)
 return shared,blocked

def analyze(source,bits):
 a=list(source);hist=[];serial=0;stats=Counter();bt=set();new=set();receivers=set();last=None;depth={};weighted=[];leafcharge=Counter();block=None;physical_donors=set();expanded=set();expanded_donors=set();dense_weight=Fraction()
 for H,C,o,g in requests(len(a),bits):
  events,cc=run_pass(a,g,serial);serial+=len(events)
  stats['moves']+=len(events);stats['comparisons']+=cc;stats['scans']+=len(a)-g
  stats['actual_triples']+=sum(e['occupancy'] for e in events)
  q,r=divmod(g,H);elig=g==o and r and not r.bit_count()%2
  connected=bool(last and elig and last['H']==H and last['r']==r and last['q']==2*q)
  if not connected and block is not None:
   assert block['W']<=6*block['terminal']+6*block['b']+block['Z']
   assert block['W']<=6*block['terminal']-3*block['initial']+6*block['b']-3*block['F']+block['Z']
   stats['whole_record_block_checks']+=1;block=None
  if elig and block is None:block=dict(W=0,terminal=0,initial=len(events),b=0,Z=0,F=0,tokens=0)
  if last and elig and last['H']==H and last['r']==r and last['q']==2*q:
   prev=last;shared,blocked=check(prev['events'],events,prev['g'],g,H)
   bychild={e['i']:e for e in events}
   for i,(left,right) in shared.items():
    e=bychild[i];assert (e['A'],e['b'])==(right['b'],left['A'])
    depth[e['id']]=1+min(depth.get(left['id'],0),depth.get(right['id'],0))
    weighted.append((q,depth[e['id']]))
    if depth[e['id']]<2:
     parent=left if depth.get(left['id'],0)==0 else right
     assert depth.get(parent['id'],0)==0
     leafcharge[parent['id']]+=1
     assert leafcharge[parent['id']]<=2
     stats['unbalanced_shared_charges']+=1
   for left,right in blocked.values():
    m=(prev['g']-g)//H
    Dgrid=2*(g&-g);pool=[]
    if m>=2:
     for start in range(left['i']+H,right['i']-H+1,Dgrid):
      p=next(e for e in prev['events'] if e['i']==start)
      assert right['b']<p['A']<right['A'] and (p['j'],p['A']) in right['middle']
      pool.append(p)
    original=[next(e for e in prev['events'] if e['i']==left['i']+k*H) for k in range(m)]
    for p in {p['id']:p for p in pool+original}.values():
     token=(right['id'],p['A']);assert token not in expanded;expanded.add(token)
     pair=(H,g&-g,right['i'],p['j']);assert pair not in expanded_donors;expanded_donors.add(pair)
    assert len(pool)==max(0,(m-2)*(H//Dgrid)+1)
    if m>=4:dense_weight+=Fraction(m*H,2*Dgrid)
    for k in range(m):
     p=next(e for e in prev['events'] if e['i']==left['i']+k*H)
     token=(right['id'],p['A']);assert token not in bt;bt.add(token)
     donor=(H,(g&-g),right['i'],p['j'])
     assert donor not in physical_donors;physical_donors.add(donor)
   oldshared=prev.get('shared',{})
   block['b']+=len(blocked)
   block['tokens']+=q*len(blocked)
   block['F']+=len(events)-(2*(len(prev['events'])-len(blocked)-len(shared))+len(shared))
   if oldshared:
    # Current root shared between two events that were themselves shared.
    oldsrc=prev['previous']['events'];oldby={e['i']:e for e in oldsrc}
    m=q;s=m*H
    for i,(parentleft,parentright) in shared.items():
     if parentleft['i'] not in oldshared or parentright['i'] not in oldshared:continue
     root=bychild[i];leaf=[oldby[i-k*s] for k in (3,2,1,0)]
     lmid,rmid=leaf[1],leaf[2]
     assert lmid['b']<rmid['b']<lmid['A']<rmid['A']
     assert (root['A'],root['b'])==(lmid['A'],rmid['b'])
     assert leaf[0]['A']<rmid['b'] # hence no BT blocked lower port at the bigger offset
     assert rmid['id'] not in receivers;receivers.add(rmid['id'])
     Dgrid=2*(g&-g);pool=[]
     if m>=2:
      for start in range(lmid['i']+H,rmid['i']-H+1,Dgrid):
       p=oldby[start]
       assert rmid['b']<p['A']<rmid['A'] and (p['j'],p['A']) in rmid['middle']
       pool.append(p)
     original=[oldby[lmid['i']+k*H] for k in range(m)]
     for p in {p['id']:p for p in pool+original}.values():
      token=(rmid['id'],p['A']);assert token not in expanded;expanded.add(token)
      pair=(H,g&-g,rmid['i'],p['j']);assert pair not in expanded_donors;expanded_donors.add(pair)
     assert len(pool)==max(0,(m-2)*(H//Dgrid)+1)
     if m>=4:dense_weight+=Fraction(m*H,2*Dgrid)
     for k in range(m):
      donor=oldby[lmid['i']+k*H]
      assert donor['id']<rmid['id']
      assert (donor['j'],donor['A']) in rmid['middle']
      token=(rmid['id'],donor['A']);assert token not in new;new.add(token)
      pair=(H,(g&-g),rmid['i'],donor['j'])
      assert pair not in physical_donors;physical_donors.add(pair)
     stats['fully_shared_depth2']+=1;stats['new_tokens']+=m
     block['Z']+=1
     block['tokens']+=q
   current=dict(H=H,r=r,q=q,g=g,events=events,shared=shared,previous=prev)
  else:current=dict(H=H,r=r,q=q,g=g,events=events)
  if elig:
   block['W']+=len(events);block['terminal']=len(events)
   assert q*block['W']<=6*q*block['terminal']+6*block['tokens']
   stats['truncated_prefix_checks']+=1
   stats['all_record_moves']+=len(events)
   stats['all_nonshared_record_moves']+=len(events)-len(current.get('shared',{}))
  last=current if elig and q>=2 else None
 assert not (bt&new)
 assert bt|new<=expanded
 assert len(expanded)==len(expanded_donors)
 assert len(expanded)<=stats['actual_triples'] and dense_weight<=len(expanded)
 stats['expanded_distinct_tokens']=len(expanded)
 stats['expanded_distinct_physical_donors']=len(expanded_donors)
 if block is not None:
  assert block['W']<=6*block['terminal']+6*block['b']+block['Z']
  assert block['W']<=6*block['terminal']-3*block['initial']+6*block['b']-3*block['F']+block['Z']
  stats['whole_record_block_checks']+=1
 assert len(bt)+len(new)<=stats['actual_triples']
 assert len(new)==stats['new_tokens']
 assert stats['all_record_moves']<=3*stats['all_nonshared_record_moves']+stats['fully_shared_depth2']
 D=sum(q for q,d in weighted if d>=2)
 assert D==len(new)
 maxdepth=max((d for q,d in weighted),default=0)
 for k in range(2,maxdepth+1):
  assert 2**(k-2)*sum(q for q,d in weighted if d>=k)<=D
  stats['exponential_tail_checks']+=1
 moment=sum((q*Fraction(3,2)**(d-2) for q,d in weighted if d>=2),Fraction())
 assert moment<=2*D
 stats['max_complete_shared_depth']=maxdepth
 stats['moment_numerator']=moment.numerator
 stats['moment_denominator']=moment.denominator
 stats['old_BT_tokens']=len(bt);stats['combined_distinct_tokens']=len(bt)+len(new)
 stats['distinct_physical_donor_pairs']=len(physical_donors)
 assert len(physical_donors)==len(bt)+len(new)
 assert a==list(range(len(a)))
 return dict(n=len(a),bits=bits,**stats)
def main():
 rng=Random(2710729);rows=[]
 for line in Path('scratch-root-oct27-gray-wholeword-witnesses.jsonl').read_text(encoding='utf-8-sig').splitlines():
  x=json.loads(line);rows.append(analyze(x['input'],x['B'].bit_length()-1))
 for n in (33,64,65,128,129,256,512):
  for bits in (3,4,5,6):
   for _ in range(8):
    x=list(range(n));rng.shuffle(x);rows.append(analyze(x,bits))
 for exponent in range(7,12):
  n=1<<exponent;offset=4*((n+5)//6)
  raw=[2*i+2*offset if i%2==0 else 2*i+1 for i in range(n)]
  rank={v:k for k,v in enumerate(sorted(raw))};source=[rank[v] for v in raw]
  row=analyze(source,exponent-2)
  row['constructed_offset']=offset
  assert row['max_complete_shared_depth']==exponent-3
  rows.append(row)
 counts=Counter()
 for row in rows:counts.update({k:v for k,v in row.items() if k not in ('n','bits','max_complete_shared_depth','moment_numerator','moment_denominator','constructed_offset')})
 counts['max_complete_shared_depth']=max(row['max_complete_shared_depth'] for row in rows)
 Path('scratch-agent-oct27-joint-geometry-shared-ancestry-audit.json').write_text(json.dumps(dict(histories=len(rows),counts=dict(counts),rows=rows),indent=2),encoding='utf-8')
 print(json.dumps(dict(histories=len(rows),**counts)))
if __name__=='__main__':main()
