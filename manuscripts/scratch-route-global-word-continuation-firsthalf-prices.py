"""First-half complete word common-rank-cycle prices; finite exact only."""
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('D','scratch-route-word-selection-direct-quotient.py');D=module_from_spec(s);s.loader.exec_module(D)
for q in range(3,10):
 h=q*(q-1)//2;basis=[g for g in range(h,h+q)if g//q<g%q]
 for name,w in [('asc',basis),('desc',basis[::-1])]:
  G=D.direct_quotient((q,q+1),w,q=q,max_states=100000,max_edges=1000000,max_work=None)
  result=None
  if G['status']=='exact':
   for p in range(1,8):
    z=D.check_price(G,p,max_passes=300)
    if z['status']=='EXACT_ALL_EDGE_DUAL':result=p;break
  print(dict(q=q,word=name,passes=len(w),states=len(G.get('states',[])),price_integer_upper=result),flush=True)
