"""Fresh rank-edge wholeword fee versus directed hook discovery samples.
Only imports mathematical state constructors; no old verifier is run.
"""
import importlib.util,json,math,random

def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
H=load('hook','scratch-route-global-word-continuation-directed-hook.py')
W=load('win','scratch-route-entropy-fee-continuation-window-sweep.py')

def chips_to_counts(z):
 m=len(z);aa=[0]
 for i in range(m-1):aa.append(aa[-1]+z[i]-1)
 aa=[v-min(aa) for v in aa];q=m-1;a=[]
 for r in range(q):
  j=0
  while (r+q*j)//m<aa[(r+q*j)%m]:j+=1
  a.append(j)
 a=tuple(v-min(a) for v in a)
 assert all(a[(r+q+1)%q]<=a[r]+(r+q+1)//q for r in range(q))
 assert H.from_counts(a)['hook']==H.from_chips(z)['hook']
 return a

def fee(a,r,word):
 q=len(a);a=list(a);pos=r+q*a[r];w=0;trace=[]
 for g in word:
  # Exact LOW frontier excess across the g-edge ending at residue s.
  e=[a[s]-a[(s-g)%q]+(s-g)//q for s in range(q)]
  u=[max(v,0) for v in e]
  s=pos%q;t=(s+g)%q
  L=e[s]>=0;R=e[t]>0
  assert not(L and R)
  if L:w+=1;pos-=g;trace.append(('L',g))
  elif R:pos+=g;trace.append(('R',g))
  a=[a[s]-u[s]+u[(s+g)%q] for s in range(q)]
 return w,trace

def run(q,trials=500):
 rng=random.Random(7719+q);word=W.build(q,q+1)['word'];best=None;stable=0
 for trial in range(trials):
  z=[0]*(q+1)
  for _ in range(q):z[rng.randrange(q+1)]+=1
  a=chips_to_counts(z);tree=H.from_counts(a)
  rs=list(range(q))
  for r in rng.sample(rs,min(len(rs),4)):
   # Actual legality of increment under retained q+1.
   b=list(a);b[r]+=1
   if not all(b[(s+q+1)%q]<=b[s]+(s+q+1)//q for s in range(q)):continue
   rr=(r+q*a[r])%(q+1);rat=H.rank_edge_ratio(tree,rr);dh=math.log(float(rat['ratio']))
   f,tr=fee(a,r,word);score=(f-dh)/math.log(q+1)
   row=dict(q=q,fee=f,hook_delta=dh,residual=f-dh,normalized_residual=score,counts=a,r=r,remaining=rat['remaining_size'],ancestor_sizes=[tree['size'][u] for u in rat['growing_path']],trace=tr)
   if best is None or score>best['normalized_residual']:best=row
 print({k:v for k,v in best.items() if k not in ('counts','trace','ancestor_sizes')},flush=True);return best
if __name__=='__main__':
 import sys
 rows=[run(q) for q in map(int,sys.argv[1:] or ['16','32','64','128'])]
 open('scratch-route-inverse-pressure-hook-samples.json','w').write(json.dumps(rows,indent=2))

