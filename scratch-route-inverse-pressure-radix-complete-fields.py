"""Exact arbitrary-complete-pass marked-rank history and cyclic forest fields.
Standalone finite ordinary LOW-set update; no matching or period relaxation.
"""
import importlib.util,random,json,math,sys

def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
M=load('M','scratch-route-inverse-pressure-multiresolution-forest.py');R=load('R','scratch-route-global-positive-radix-window.py')
def field(a,r,compiled):
 q=len(a);B={s+q*j for s,h in enumerate(a)for j in range(h)};p=r+q*a[r];F=0;phasefees=[];last=0;checkpoint=[]
 for ph in compiled['phases']:
  for g in compiled['word'][ph['start']:ph['end']]:
   count={}
   before=0
   for x in B:
    rr=x%g;count[rr]=count.get(rr,0)+1
    if x<p and rr==p%g:before+=1
   fee=p//g-before;assert fee>=0;F+=fee;p=p%g+g*count.get(p%g,0)
   B={s+g*j for s,h in count.items()for j in range(h)};assert p not in B
  aa=[0]*q
  for x in B:aa[x%q]+=1
  assert p==p%q+q*aa[p%q]
  assert B=={s+q*j for s,h in enumerate(aa)for j in range(h)}
  checkpoint.append([M.eta_level(aa,p%q,j)for j in range(q.bit_length()-1)])
  phasefees.append(F-last);last=F
 return dict(fee=F,phasefees=phasefees,final_counts=aa,final_r=p%q,forest_checkpoints=checkpoint)
def run(q,radix):
 rng=random.Random(q*31+radix);compiled=R.build(q,q+1,radix);rows=[]
 for a in M.L.states(q,q<=4,trials=30):
  rs=[r for r in range(q)if a[r]<a[(r-1)%q]+1+int(r==0)]
  for r in rng.sample(rs,min(2,len(rs))):
   out=field(a,r,compiled);out.update(counts=a,r=r,initial_forest=[M.eta_level(a,r,j)for j in range(q.bit_length()-1)]);rows.append(out)
 best=max(rows,key=lambda x:x['fee']);result=dict(q=q,radix=radix,passes=len(compiled['word']),samples=len(rows),max_markerfee=best['fee'],fee_over_B_plus_log=best['fee']/(radix+math.log(q+1)),max_witness=best,word=compiled['word'])
 print({k:v for k,v in result.items()if k not in('max_witness','word')},flush=True);return result
if __name__=='__main__':
 specs=[(16,2),(16,4),(64,2),(64,4),(64,8),(256,4),(256,16)]
 rows=[run(q,b)for q,b in specs]
 open('scratch-route-inverse-pressure-radix-complete-fields.json','w').write(json.dumps(rows,indent=2))
