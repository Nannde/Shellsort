import importlib.util,random,math
s=importlib.util.spec_from_file_location('M','scratch-route-inverse-pressure-multiresolution-forest.py');M=importlib.util.module_from_spec(s);s.loader.exec_module(M)
rng=random.Random(17)
for q in [4,8,16,32]:
 ratios=[];bestmin=None;bestmax=None
 for a in M.L.states(q,q<=8,trials=1000):
  H0=math.log(M.forest(q,q+1,a)['hook']);H1=sum(math.log(M.forest(q//2,q+1,tuple(a[c+2*t]for t in range(q//2)))['hook'])for c in(0,1))
  E=H0-H1
  if bestmin is None or E<bestmin[0]:bestmin=(E,a)
  if bestmax is None or E>bestmax[0]:bestmax=(E,a)
 print(q,bestmin,bestmax,flush=True)
