import z3
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('P','scratch_root_static_inverse_graph_probe.py');P=module_from_spec(s);s.loader.exec_module(P)
def seek(n,g,S,cycle):
 y=[z3.Int('v'+str(i))for i in range(n)];s=z3.Solver();s.set(timeout=10000)
 s.add(z3.Distinct(y),*[z3.And(v>=0,v<n)for v in y]);s.add(*[y[i]<y[i+h]for h in S+[g]for i in range(n-h)])
 def x(B):
  z=y[:]
  for i in B:z[i],z[i+g]=y[i+g],y[i]
  return z
 for i in cycle:
  z=x([i]);s.add(*[z[j]<z[j+h]for h in S for j in range(n-h)])
 for a,b in zip(cycle,cycle[1:]+cycle[:1]):
  z=x([a,b]);s.add(z3.Or([z[j]>z[j+h]for h in S for j in range(n-h)]))
 status=s.check();out=dict(n=n,g=g,S=S,cycle=cycle,status=str(status))
 if status==z3.sat:
  M=s.model();v=[M.eval(z).as_long()for z in y];a,sz=P.graph(v,g,S);out.update(output=v,components={i:sz[i]for i in a},edges=[(i,j)for i in a for j in a[i]if i<j])
 elif status==z3.unknown:out['reason']=s.reason_unknown()
 print(out,flush=True)
seek(32,15,[8,9,19,22],[0,4,8,12,6])
