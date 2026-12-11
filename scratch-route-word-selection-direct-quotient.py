"""Direct exact LOW-rotation quotient, with checked mathematical gauge.
No original q-times-larger graph or files are written.
"""
from collections import deque
from scratch_root_anchored_rank_transfer import _ideal,_edge_fee

def direct_quotient(generators,word=(),*,q=None,max_states=100000,max_edges=1000000,max_work=100000000):
 gens=tuple(sorted(set(generators)));word=tuple(word)
 if not gens or any(type(g)is not int or g<1 for g in gens+word):raise ValueError("positive gaps")
 if q is None:q=min(gens)
 if q not in gens:raise ValueError("this direct constructor requires q among retained generators")
 # Physical LOW covariance gives the exact quotient. Representatives have
 # sum a=0 mod q. A rank edge increments this phase by one, hence one inverse
 # rotation restores the representative.
 states=[(0,)*q];index={states[0]:0};todo=deque([0]);edges=[];work=0
 while todo:
  u=todo.popleft();a=states[u]
  for r in range(q):
   raw=tuple(v+int(i==r) for i,v in enumerate(a))
   if not _ideal(raw,gens):continue
   shifted=raw[1:]+(raw[0]-1,);common=min(shifted);b=tuple(v-common for v in shifted)
   assert min(b)==0 and sum(b)%q==0 and _ideal(b,gens)
   if b not in index:
    if len(states)>=max_states:return dict(status="UNKNOWN",reason="quotient state budget")
    index[b]=len(states);states.append(b);todo.append(index[b])
   if len(edges)>=max_edges:return dict(status="UNKNOWN",reason="quotient edge budget")
   fee=_edge_fee(a,r,word)[0];work+=max(1,len(word))*q*(max(a)+1)
   if max_work is not None and work>max_work:return dict(status="UNKNOWN",reason="marked-fee work budget")
   edges.append((u,index[b],r,fee))
 return dict(status="exact",q=1,physical_modulus=q,generators=gens,word=word,
             states=states,edges=edges,start=0,objective="moves",work=work,
             scope="EXACT direct cyclic quotient; dual lifts by LOW covariance")

def check_price(graph,price,max_passes=1000):
 if graph.get("status")!="exact":return dict(status="UNKNOWN",reason="graph unavailable")
 h=[0]*len(graph["states"])
 for t in range(max_passes):
  change=False
  for u,v,r,f in graph["edges"]:
   z=h[u]+f-price
   if z>h[v]:h[v]=z;change=True
  if not change:
   assert all(f<=price+h[v]-h[u] for u,v,r,f in graph["edges"])
   return dict(status="EXACT_ALL_EDGE_DUAL",price=price,potential=h,passes=t+1)
 return dict(status="UNKNOWN",reason="relaxation budget",price=None,potential=None)
