import json,math
from pathlib import Path
from scratch_root_median_compression_marker import trace,dyadic_prefix
from scratch_root_halfband_marker_probe import state_from_chips
for q,mode in [(64,'median'),(128,'bitreverse'),(256,'median')]:
 p=Path(f'scratch-route-word-selection-adversarial-q{q}-{mode}.json')
 raw=p.read_bytes();encoding='utf-16' if raw[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8-sig'
 d=json.loads(raw.decode(encoding));z=d['chips'];a=state_from_chips(z)
 if mode=='median':word,batches,c=dyadic_prefix(q)
 else:
  k=q.bit_length()-1;order=tuple(int(f'{x:0{k}b}'[::-1],2) for x in range(q));C=q*q;word=[]
  while C>q**1.35:
   word.extend(C//2+s for s in order);C//=2
 f=trace(a,word);scores=[-sum(z[j]*((j-t)%q).bit_count() for j in range(q)) for t in range(q)];best=max(scores)
 r=d['marker_residue'];delta=max(scores[t]+((r-t)%q).bit_count()-((r+1-t)%q).bit_count() for t in range(q))-best
 assert f[r]==d['marker_fee'] and delta==d['rank_delta_Hdigit'] and f[r]-delta==d['dual_residual']
 print(q,mode,d['marker_fee'],delta,d['dual_residual'],'PASS')
