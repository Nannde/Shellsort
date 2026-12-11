from random import Random
import json
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('pf','scratch-joint-history-oct19-protected-ferrers.py').load_module()
def bins(src):
 m=len(src)//2;a=src[:];bs=[0]*(m.bit_length()+1)
 for i,j in M.gates(m):
  if a[i]>a[j]:
   A,B=a[i],a[j];a[i],a[j]=a[j],a[i]
   c=sum(a[i]>a[y] for y in range(m,2*m));d=sum(a[x]>a[j] for x in range(m))
   if A==B+1:bs[min(c,d).bit_length()]+=1
 return bs
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 a=json.loads(line.split('source=')[1]);print(len(a)//2,bins(a),flush=True)
