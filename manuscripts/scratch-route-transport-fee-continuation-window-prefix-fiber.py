"""Actual inverse fibers of the SAME last-phase hard output.
Greedily rewind true matching gaps preserving every earlier retained order.
A successful rewind is independently verified by whole-prefix forward replay.
This is a constructive lower/locking probe, not a maximum-prefix oracle.
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from random import Random
import numpy as np,json
s=spec_from_file_location('W',Path(__file__).with_name('scratch-route-entropy-fee-continuation-window-sweep.py'));W=module_from_spec(s);s.loader.exec_module(W)

def held(v,g):
 q=len(v);i=np.arange(q);return np.all(v<v[(i+g)%q]+q*((i+g)//q))

def reverse(prefix,output,rng):
 q=len(output);v=output.copy();paid=0;history=[]
 for t in range(len(prefix)-1,-1,-1):
  g=prefix[t];pri=np.array(sorted(set([q,q+1]+prefix[:t])),dtype=np.int64);used=set();order=list(range(q));rng.shuffle(order);count=0
  for r in order:
   s=(r+g)%q;turn=(r+g)//q
   if r in used or s in used or v[r]>=v[s]+q*turn:continue
   oldr,olds=int(v[r]),int(v[s]);v[r]=olds+q*turn;v[s]=oldr-q*turn
   # Only inequalities incident to changed physical residue-families need checking.
   ok=True
   for i in(r,s):
    after=(i+pri)%q;lift=(i+pri)//q
    before=(i-pri)%q;blift=(i-pri)//q
    if np.any(v[i]>=v[after]+q*lift)or np.any(v[before]+q*blift>=v[i]):ok=False;break
   if ok:used|={r,s};paid+=1;count+=1
   else:v[r]=oldr;v[s]=olds
  history.append((g,count))
 return v,paid,history

def replay(v,word):
 q=len(v);ids=np.arange(q);fee=0
 for g in word:
  assert held(v,2*g)and held(v,3*g);s=(ids+g)%q;lift=(ids+g)//q;mask=v>v[s]+q*lift;L=ids[mask];R=s[mask];assert len(set(L.tolist()+R.tolist()))==2*len(L)
  old=v.copy();v[L]=old[R]+q*lift[mask];v[R]=old[L]-q*lift[mask];fee+=len(L)
 return v,fee

if __name__=='__main__':
 import sys
 rows=json.loads(Path('scratch-route-transport-fee-continuation-window-isolation.json').read_text());results=[]
 for q in(tuple(map(int,sys.argv[1:]))or(32,64,128,256)):
  item=next(r for r in rows if r['d']==q);out=np.array(item['source'],dtype=np.int64);word=list(W.build(q,q+1)['word']);prefix=[g for g in word if not g%2];rng=Random(6117+q);best=None
  for trial in range(10):
   x,fee,hist=reverse(prefix,out,rng);y,actual=replay(x.copy(),prefix);assert np.array_equal(y,out)and fee==actual
   assert held(x,q)and held(x,q+1)
   if best is None or fee>best['prefixfee']:best=dict(q=q,prefixfee=fee,prefixrho=fee/q,lastfee=item['fee'],lastrho=item['rho'],totalrho=fee/q+item['rho'],history=hist,source=x.tolist())
  print({k:v for k,v in best.items()if k not in('source','history')},flush=True);results.append(best)
 Path(__file__).with_suffix('.json').write_text(json.dumps(results,indent=2),encoding='utf8')
