from itertools import product
from random import Random
from pathlib import Path
import json
R=Random(467)
def ins(x,g):
 a=list(x);w=c=0
 for i in range(g,len(a)):
  z=a[i];j=i
  while j>=g:
   c+=1
   if a[j-g]<z:break
   a[j]=a[j-g];j-=g;w+=1
  a[j]=z
 return tuple(a),w,c
def revblocks(N,H):
 t,r=divmod(N,H)
 return tuple(b*H+v for b in range(t) for v in range(H-1,-1,-1))+tuple(t*H+v for v in range(r-1,-1,-1))
def I(L,g):
 return sum(((L-u+g-1)//g)*((L-u+g-1)//g-1)//2 for u in range(min(g,L)))
cnt={'exhaustiveWords':0,'recordCases':0,'recordPassChecks':0,'randomWords':0,'randomRecordCases':0,'bad':0}
for N in range(6,15):
 alphabet=tuple(range(1,N))
 for length in range(1,5):
  for w in product(alphabet,repeat=length):
   cnt['exhaustiveWords']+=1; mn=N;rec=None
   for j,g in enumerate(w):
    if g<mn:
     if mn<N:rec=(j,mn,g)
     mn=g
   if rec is None:continue
   j,H,g=rec;cnt['recordCases']+=1;a=revblocks(N,H)
   for h in w[:j]:
    a,u,c=ins(a,h);cnt['recordPassChecks']+=1
    if u!=0:cnt['bad']+=1
   a,u,c=ins(a,g)
   if u!=(N//H)*I(H,g)+I(N%H,g):cnt['bad']+=1
   if c<u:cnt['bad']+=1
   if c+sum(N-h for h in w[:j])<u:cnt['bad']+=1
for N in range(15,201):
 for _ in range(100):
  w=tuple(R.randrange(1,N) for _ in range(R.randrange(1,12)))
  cnt['randomWords']+=1;mn=N;rec=None
  for j,g in enumerate(w):
   if g<mn:
    if mn<N:rec=(j,mn,g)
    mn=g
  if rec is None:continue
  cnt['randomRecordCases']+=1;j,H,g=rec;a=revblocks(N,H)
  for h in w[:j]:
   a,u,c=ins(a,h)
   if u!=0:cnt['bad']+=1
  a,u,c=ins(a,g)
  if u!=(N//H)*I(H,g)+I(N%H,g) or c<u:cnt['bad']+=1
assert cnt['bad']==0
Path('scratch-root-record-low-escape-interface-audit.json').write_text(json.dumps(dict(section=467,counts=cnt,status='all_checks_passed',scope='record-low branch only; nonrecord branch delegated to §433'),ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(cnt,ensure_ascii=False))


