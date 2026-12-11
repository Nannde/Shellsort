from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('F','scratch-route-global-construction-oct19-dyadic-fold.py');F=module_from_spec(s);s.loader.exec_module(F)
for p in (7,17,31,61,127,251):
 for mode in (0,1,2):
  bits=60;D=(2**bits-1)//3;b=D;R=p*b+1
  if mode==0:v=[r-p*D*(r>=p//2) for r in range(p)]
  if mode==1:v=[r-p*D*(r%2) for r in range(p)]
  if mode==2:v=[r-p*D*r for r in range(p)]
  assert F.P.held(v,R)
  h=1
  while h<(p-1)*(R-1):h*=2
  W=0;fees=[]
  while h:
   v,w=F.fast(v,h);W+=w;fees.append(w/p);h//=2
  print(dict(p=p,mode=mode,total=W/p,slope=sum(fees[-bits+10:-10])/(bits-20),first=fees[-30:-20]),flush=True)
