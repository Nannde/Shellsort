from random import Random
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('pf','scratch-joint-history-oct19-protected-ferrers.py').load_module()
import json
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 src=json.loads(line.split('source=')[1]);m=len(src)//2;a=src[:];cnt=[0]*(2*m)
 for i,j in M.gates(m):
  if a[i]>a[j]:cnt[a[i]-a[j]]+=1;a[i],a[j]=a[j],a[i]
 print(m,'unit',cnt[1],'nonunit',sum(cnt[2:]),'spanhist',[(d,c) for d,c in enumerate(cnt) if c][:20],flush=True)
