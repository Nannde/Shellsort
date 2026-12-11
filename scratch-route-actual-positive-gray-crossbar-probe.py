from importlib.machinery import SourceFileLoader
M=SourceFileLoader('tb','scratch-route-global-positive-two-bank.py').load_module()
for k in range(1,11):
 m=2**k;d=4*m;R=d+1
 word=M.build(d,R)['word']; gs=[g for g in word if R<g<R+4*m and g%2]
 x=[2*m-1-2*i for i in range(m)]
 y=[2*m-2-2*j for j in range(m)]
 n=0; hist=[]
 for g in gs:
  z=(g-R)//2-m
  paid=0
  for i in range(m):
   j=i+z
   if 0<=j<m and x[i]>y[j]:
    x[i],y[j]=y[j],x[i];paid+=1
  n+=paid;hist.append(paid)
 print(k,m,n,3**k,n/m,flush=True)
