from importlib.util import spec_from_file_location,module_from_spec
import random,math,json
s=spec_from_file_location('P','scratch-route-inverse-pressure-hook-samples.py');P=module_from_spec(s);s.loader.exec_module(P)
def eta(a,p):
 q=len(a);v=min(a);a=tuple(x-v for x in a);r=(p-q*v)%q
 t=P.H.from_counts(a);rr=(r+q*a[r])%(q+1);d=P.H.rank_edge_ratio(t,rr)
 return math.log(float(d['ratio']))
def trajectory(a,r,word):
 q=len(a);a=list(a);p=r+q*a[r];out=[]
 for t,g in enumerate(word):
  old=eta(a,p);e=[a[s]-a[(s-g)%q]+(s-g)//q for s in range(q)];u=[max(v,0) for v in e]
  s=p%q;L=e[s]>=0;R=e[(s+g)%q]>0
  assert not(L and R)
  if L:p-=g
  elif R:p+=g
  a=[a[s]-u[s]+u[(s+g)%q] for s in range(q)];new=eta(a,p)
  out.append(dict(t=t,g=g,role='L'if L else'R'if R else'S',before=old,after=new,drop=old-new))
 return out
rng=random.Random(831);result=[]
for q in [8,16,32]:
 word=P.W.build(q,q+1)['word'];best=None
 for it in range(60):
  z=[0]*(q+1)
  for j in range(q):z[rng.randrange(q+1)]+=1
  a=P.chips_to_counts(z)
  for r in range(q):
   b=list(a);b[r]+=1
   if not all(b[(s+q+1)%q]<=b[s]+(s+q+1)//q for s in range(q)):continue
   tr=trajectory(a,r,word);f=sum(t['role']=='L'for t in tr)
   if best is None or f>best['fee']:best=dict(q=q,fee=f,counts=a,r=r,trace=tr)
 print(dict(q=q,fee=best['fee'],initial=best['trace'][0]['before'],final=best['trace'][-1]['after'],Ldrop=[x['drop']for x in best['trace']if x['role']=='L'],Rdrop=[x['drop']for x in best['trace']if x['role']=='R']),flush=True);result.append(best)
open('scratch-route-inverse-pressure-hook-trajectory.json','w').write(json.dumps(result,indent=2))
