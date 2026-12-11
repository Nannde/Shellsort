"""Pure alternating Gray subsequences: necessary non-revisit geometry only.
Long paths are NOT asserted ordinary witnesses. This probe tests a lemma.
"""
from random import Random
from pathlib import Path
import importlib.util
s=importlib.util.spec_from_file_location('G',Path(__file__).with_name('scratch-route-global-word-continuation-gray-word.py'));G=importlib.util.module_from_spec(s);s.loader.exec_module(G)

def greedy(values,rng,skip=0,startR=True,cover=False,greedy_constraints=False):
 times={g:t for t,g in enumerate(values)};matched=[];uppermatched=[]
 role=startR;p=0;S={0}if role else set();T=set()if role else{0};events=[]
 for t,g in enumerate(values):
  dest=p+g if role else p-g
  seen=T if role else S
  if dest in seen or rng.random()<skip:continue
  if cover:
   other=S if role else T
   if role and any(not(0<=dest-x<len(values)) for x in other):continue
   if not role and any(not(0<=x-dest<len(values)) for x in other):continue
  if greedy_constraints:
   if role:
    if any(times.get(tt-p,-1)<oldtime or times.get(dest-ss,-1)<oldtime for ss,tt,oldtime in matched):continue
   else:
    if any(times.get(tt-dest,-1)<oldtime for ss,tt,oldtime in matched):continue
    if any(times.get(tt-dest,-1)<oldtime or times.get(p-ss,-1)<oldtime for ss,tt,oldtime in uppermatched):continue
   if role and any(times.get(dest-ss,-1)<oldtime for ss,tt,oldtime in uppermatched):continue
  if role:matched.append((p,dest,t))
  else:uppermatched.append((dest,p,t))
  seen.add(dest);events.append((t,g,'R'if role else'L',dest));p=dest;role=not role
 assert len(S)+len(T)==len(events)+1
 return events

def run(n,trials=300):
 rng=Random(17200+n);order=G.reflected_indices(n);best=[]
 for tr in range(trials):
  # For physical first-band walk H dominates source/sink span; translation H
  # cancels in each same-role step. Work in source p and sink p-H coordinates.
  skip=0 if tr==0 else rng.random()*.7
  events=greedy(order,rng,skip,cover=True,greedy_constraints=True)
  if len(events)>len(best):best=events
 print(dict(n=n,events=len(best),left=sum(e[2]=='L'for e in best),overlog=len(best)/n.bit_length(),path=best if n<=32 else None),flush=True)
 return best
if __name__=='__main__':
 import sys,json
 rows={str(n):run(n,300)for n in(tuple(map(int,sys.argv[1:]))or(8,16,32,64,128,256,512,1024,2048,4096))}
 Path(__file__).with_name('scratch-route-transport-fee-continuation-gray-walk-two-greedy.json').write_text(json.dumps(rows),encoding='utf8')
