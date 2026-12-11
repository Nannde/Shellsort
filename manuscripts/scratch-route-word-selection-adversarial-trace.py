from pathlib import Path
import json,math
from scratch_root_median_compression_marker import dyadic_prefix

def read(q,mode):
 raw=Path(f'scratch-route-word-selection-adversarial-q{q}-{mode}.json').read_bytes()
 return json.loads(raw.decode('utf-16' if raw[:2]==b'\xff\xfe' else 'utf-8-sig'))

def inspect(q,mode):
 d=read(q,mode);z=tuple(d['chips']);r=d['marker_residue'];word,batches,c=dyadic_prefix(q)
 if mode=='bitreverse':
  k=q.bit_length()-1;order=tuple(int(f'{x:0{k}b}'[::-1],2) for x in range(q));word=tuple(C//2+s for C,H,L in batches for s in order)
 out=[];off=0
 for C,H,L in batches:
  row={'C':C,'left':0,'right':0,'left_rigid':0,'left_mass_equal':0,'left_mass_strict':0,'stationary_pile_loss':0,'events':[]}
  for g in word[off:off+L]:
   t,s=divmod(g,q);pp=[0]
   for x in z+z:pp.append(pp[-1]+x)
   e=tuple(s-t-(pp[q+j+1]-pp[q+j+1-s]) for j in range(q));u=tuple(max(0,x) for x in e)
   zp=tuple(z[j]+u[j]-u[(j-1)%q]-u[(j+s)%q]+u[(j+s-1)%q] for j in range(q))
   left=int(e[r]>=0);right=int(e[(r+s)%q]>0);rr=(r-s*left+s*right)%q
   if left:
    rigid=int(min(e[r],e[(r-1)%q])>=0 and max(e[r],e[(r-1)%q])>0)
    row['left']+=1;row['left_rigid']+=rigid;row['left_mass_equal']+=int(zp[rr]==z[r]);row['left_mass_strict']+=int(zp[rr]>z[r]);row['events'].append([g,'L',r,rr,z[r],zp[rr],e[r],e[(r-1)%q]])
   elif right:
    row['right']+=1;row['events'].append([g,'R',r,rr,z[r],zp[rr]])
   elif zp[rr]<z[r]:row['stationary_pile_loss']+=1
   z=zp;r=rr
  off+=L;out.append(row)
 assert sum(x['left'] for x in out)==d['marker_fee']
 return dict(q=q,mode=mode,fee=d['marker_fee'],trace=out)
if __name__=='__main__':
 ans=[inspect(q,m) for q,m in [(64,'median'),(128,'bitreverse'),(256,'median'),(256,'bitreverse')]]
 Path('scratch-route-word-selection-adversarial-traces.json').write_text(json.dumps(ans,indent=2))
 for a in ans:
  print(a['q'],a['mode'],a['fee'],[{k:v for k,v in x.items() if k!='events'} for x in a['trace']])
