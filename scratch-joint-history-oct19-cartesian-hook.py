from importlib.machinery import SourceFileLoader
M=SourceFileLoader('sg','scratch-joint-history-oct19-saturated-sg.py').load_module()
from math import log

def hook(a,order):
 a=[a[i] for i in order]
 def rec(x):
  if not x:return 0
  k=min(range(len(x)),key=x.__getitem__)
  return log(len(x))+rec(x[:k])+rec(x[k+1:])
 return rec(a)
def run(a,m):
 G=M.gray(m);a=a[:];es=[]
 orders={'natural':list(range(m)),'reversebit':sorted(range(m),key=lambda i:int(f'{i:0{m.bit_length()-1}b}'[::-1],2)),'gray':G}
 phi={name:hook(a[:m],o)+hook([-x for x in a[m:]],o) for name,o in orders.items()};maxres={n:(0,None) for n in orders}
 for t,g in enumerate(G):
  c=(g+1)%m
  for i in range(m):
   j=m+(i+c)%m
   if a[i]>a[j]:
    A,B=a[i],a[j];a[i],a[j]=B,A
    for name,o in orders.items():
     p=hook(a[:m],o)+hook([-x for x in a[m:]],o);res=1+p-phi[name];phi[name]=p
     if res>maxres[name][0]:maxres[name]=res,(i,j,A,B)
 return maxres
for h in (8,16):
 b,K=M.sg(h);print(h,run(b,h*h),flush=True)
