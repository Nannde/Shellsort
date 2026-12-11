from verify_agent_pratt_primitive_affine_bands_61 import affine_band
from verify_agent_pratt_static_eligible_inventory_61 import birth,pratt_word

def audit(h):
 b=sorted(affine_band(h));M=max(b);_,_,H=birth(M+1);G={};order=[]
 def rec(T,c,off):
  order.append(off);group={}
  for t in T:
   if t:group.setdefault(H[t],[]).append(t)
  for q,L in sorted(group.items(),reverse=True):
   G.setdefault(q,set()).update(M-off-t for t in L)
   rec([t-q for t in L],q,off+q)
 rec([M-u for u in b],h,0)
 x={M-t:r for r,t in enumerate(order)};maximum=0;counter=None;extra=0
 for q in pratt_word(M+1):
  if q<=h:continue
  gre=G.get(q,set())
  for u in b:
   v=u+q
   if v in x and x[u]>x[v]:
    if u not in gre:
     extra+=1
     maximum=max(maximum,q)
     if q>=3*h and counter is None:counter=(q,u,v,x[u],x[v])
    x[u],x[v]=x[v],x[u]
 return maximum,counter,extra
if __name__=='__main__':
 for h in (3**9,3**10,2**15):
  print(h,audit(h),flush=True)
