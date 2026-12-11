from importlib.util import spec_from_file_location,module_from_spec
from random import Random
import json
s=spec_from_file_location('B','scratch-route-inverse-pressure-biclique-whole-fiber.py');B=module_from_spec(s)
def gray(n):
 if n==1:return [0]
 a=gray(n//2);return [2*x for x in a]+[2*x+1 for x in a[::-1]]
def trace(p):
 n=len(p);m=n//2;labels=p[:];per=[0]*n;events=[]
 for t,d in enumerate(gray(n)):
  for i in range(m):
   j=i+d-(m-1)
   if not 0<=j<m:continue
   j+=m
   if labels[i]>labels[j]:
    a,b=labels[i],labels[j];labels[i],labels[j]=b,a;per[b]+=1;events.append((t,d,i,j,a,b))
 return per,events
rows=[]
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 n=int(line.split()[0][2:]);p=json.loads(line.split('source=')[1]);per,E=trace(p)
 row=dict(n=n,moves=len(E),max_keyfee=max(per),keyfees=per,histogram={k:per.count(k)for k in sorted(set(per))})
 print({k:v for k,v in row.items()if k!='keyfees'},flush=True);rows.append(row)
open('scratch-route-inverse-pressure-biclique-keyfees.json','w').write(json.dumps(rows,indent=2))
