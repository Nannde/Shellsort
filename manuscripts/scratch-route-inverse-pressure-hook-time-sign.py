import importlib.util,math
s=importlib.util.spec_from_file_location('L','scratch-route-inverse-pressure-checkpoint-hook-lp.py');L=importlib.util.module_from_spec(s);s.loader.exec_module(L)
for q in [4,8,16]:
 word=L.P.W.build(q,q+1)['word'];mx=(-1,None);mn=(1,None)
 for a in L.states(q,q<=8,trials=100):
  for g in word:
   if not all(a[(r+h)%q]<=a[r]+(r+h)//q for h in (2*g,3*g)for r in range(q)):continue
   e=[a[r]-a[(r-g)%q]+(r-g)//q for r in range(q)];u=[max(x,0)for x in e];b=tuple(a[r]-u[r]+u[(r+g)%q]for r in range(q));dh=L.loghook(b)-L.loghook(a)
   if dh<mn[0]:mn=(dh,(a,g,b))
   if dh>mx[0]:mx=(dh,(a,g,b))
 print(q,'min',mn,'max',mx,flush=True)
