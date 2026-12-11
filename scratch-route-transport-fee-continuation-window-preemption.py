"""Trace true numeric preemption/refund of a fixed aligned hard rank set."""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import numpy as np

def module(n,f):
 s=spec_from_file_location(n,Path(__file__).with_name(f));m=module_from_spec(s);s.loader.exec_module(m);return m
P=module('P','scratch-route-transport-fee-continuation-window-hard-periodic.py')
A=module('A','scratch-route-entropy-fee-continuation-adapted-hard.py')

def run(d):
 R=d+1;child=P.W.build(d//2,R,'gray');C=child['conductor'];K=max(C,R);gens=[d,R]+[2*g for g in child['word']];w=[r*R for r in range(d)]
 for h in gens[2:]:w=[min(w[r],h+w[(r-h)%d])for r in range(d)]
 full=P.W.build(d,R,'gray');odd=[g for g in full['word']if g%2];n=d//8
 choices=[lo for lo in range(K,K+d-2*n+2,2)if ((lo-1)//2)%n==0 and all(g<w[g%d]for g in range(lo,lo+2*n,2))]
 if not choices:return dict(d=d,status='nochoice')
 lo=choices[0];m=n//2;S=[2*i for i in range(m)];T=[lo+2*(m-1+j)for j in range(m)];colors=[g for g in odd if lo<=g<lo+2*n];perm=A.hard_order(S,T,colors)
 data=P.complete(d,gens,w,S+T,perm,odd);assert data['status']=='actualnumeric_periodic'
 v=np.array(data['source'],dtype=np.int64);ids=np.arange(d);selected={int(v[p%d]+d*(p//d)) for p in S+T};selectedmod={x%d for x in selected};counts=[0,0,0];events=[]
 for step,g in enumerate(odd):
  tt=(ids+g)//d;rr=(ids+g)%d;mask=v>v[rr]+d*tt;L=ids[mask];U=rr[mask];old=v.copy()
  for r,s,t in zip(L,U,tt[mask]):
   # qperiod translates of selectedlabels are distinct physical keys;
   # this count marks the selected residue-family, preserving actual lift.
   x=int(old[r]);y=int(old[s]+d*t);kind=int(x%d in selectedmod)+int(y%d in selectedmod);counts[kind]+=1
   if kind==1:events.append(dict(step=step,g=g,left=int(r),right=int(r+g),larger=x,smaller=y,span=x-y,selected_larger=x%d in selectedmod,
    held_from_selected_sources=[int(p)for p in S if (int(r)+(next((a for a in selected if a%d==y%d),y)-y)//d*d-p)>=w[(int(r)+(next((a for a in selected if a%d==y%d),y)-y)//d*d-p)%d]],
    held_to_selected_sources=[int(p)for p in S if (p-int(r))>=w[(p-int(r))%d]],
    held_from_selected_sinks=[int(p)for p in T if (int(r)-p)>=w[(int(r)-p)%d]],
    held_to_selected_sinks=[int(p)for p in T if (p-int(r))>=w[(p-int(r))%d]]))
  v[L]=old[U]+d*tt[mask];v[U]=old[L]-d*tt[mask]
 return dict(d=d,n=n,K=K,lo=lo,abstract=A.literal(S,T,colors,perm),actualfee=data['fee'],familycounts_none_one_two=counts,firstpreemptions=events[:8],selected_actual_values=sorted(selected))
if __name__=='__main__':
 import json,sys
 rows=[run(d)for d in(tuple(map(int,sys.argv[1:]))or(64,128,256,512,1024,2048))]
 for r in rows:print(r,flush=True)
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
