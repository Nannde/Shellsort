"""Finite event geometry on actual marked smooth-prefix paths."""
import importlib.util,json
from pathlib import Path
import numpy as np
s=importlib.util.spec_from_file_location('smooth',Path(__file__).with_name('scratch-route-transport-fee-continuation-smooth-directed.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def events(z,r,ww):
 q=len(z);a=m.counts(np.array(z));out=[];p=r+q*a[r]
 for g in ww:
  t,s=divmod(g,q);ids=np.arange(q);e=a-np.roll(a,s)-t-(ids<s);u=np.maximum(e,0);L=e[r]>=0;R=e[(r+s)%q]>0
  if L or R:out.append(dict(g=g,d='L' if L else 'R',p=int(p),r=int(r),e=int(e[r]),eR=int(e[(r+s)%q])))
  p+=g*(int(R)-int(L));r=(r+s*(int(R)-int(L)))%q;a=a-u+np.roll(u,-s)
 return out
if __name__=='__main__':
 rows=json.loads(Path(__file__).with_name('scratch-route-transport-fee-continuation-marker-hill.json').read_text());results=[]
 for row in rows:
  q=row['q'];ee=events(row['chips'],row['r'],m.word(q));changes=[]
  for a,b in zip(ee,ee[1:]):
   if a['d']!=b['d']:changes.append((a['g'],b['g'],a['g']-b['g']))
  results.append(dict(q=q,events=ee,signchange_differences=changes))
 Path(__file__).with_suffix('.json').write_text(json.dumps(results,indent=2))
 print([(r['q'],len(r['events']),len(r['signchange_differences'])) for r in results])
