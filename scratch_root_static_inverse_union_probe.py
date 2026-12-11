"""Find a failure of UNION closure in a true fixed retained-image inverse fiber.
SAT has complete literal ordinary replay; UNKNOWN never asserts a property.
"""
from importlib.util import spec_from_file_location,module_from_spec
import z3

def load(n,p):
 s=spec_from_file_location(n,p);m=module_from_spec(s);s.loader.exec_module(m);return m
W=load('W','scratch-route-entropy-fee-continuation-window-sweep.py')

def seek(q,t,n,timeout=10000):
 word=W.build(q,q+1)['word'];g=word[t];S=sorted(set([q,q+1]+list(word[:t])));m=n-g
 if m<=0:return dict(status='VACUOUS')
 solver=z3.Solver();solver.set(timeout=timeout)
 y=[z3.Int('y'+str(i))for i in range(n)];b=[z3.Bool('b'+str(i))for i in range(m)];c=[z3.Bool('c'+str(i))for i in range(m)];d=[z3.Or(x,z)for x,z in zip(b,c)]
 solver.add(z3.Distinct(y));solver.add(*[z3.And(v>=0,v<n)for v in y]);solver.add(*[y[i]<y[i+h]for h in S+[g]for i in range(n-h)])
 def old(bits):
  return [z3.If(bits[i],y[i+g],z3.If(bits[i-g],y[i-g],y[i])) if g<=i<m else z3.If(bits[i],y[i+g],y[i]) if i<m else z3.If(bits[i-g],y[i-g],y[i]) if i>=g else y[i] for i in range(n)]
 for bits in (b,c):
  solver.add(*[z3.Not(z3.And(bits[i],bits[i+g]))for i in range(m-g)])
  x=old(bits);solver.add(*[x[i]<x[i+h]for h in S for i in range(n-h)])
 xx=old(d)
 solver.add(z3.Or([z3.And(d[i],d[i+g])for i in range(m-g)]+[xx[i]>xx[i+h]for h in S for i in range(n-h)]))
 status=solver.check();out=dict(q=q,t=t,g=g,n=n,S=S,status=str(status))
 if status==z3.sat:
  model=solver.model();yy=[model.eval(v).as_long()for v in y];bb=[i for i,v in enumerate(b)if z3.is_true(model.eval(v,model_completion=True))];cc=[i for i,v in enumerate(c)if z3.is_true(model.eval(v,model_completion=True))]
  def replay(B):
   x=yy[:]
   for i in B:x[i],x[i+g]=yy[i+g],yy[i]
   assert all(x[i]<x[i+h]for h in S for i in range(n-h))
   z=x[:]
   for r in range(g):z[r::g]=sorted(z[r::g])
   assert z==yy
   return x
  out.update(output=yy,mask_b=bb,mask_c=cc,preimage_b=replay(bb),preimage_c=replay(cc))
 elif status==z3.unknown:out['reason']=solver.reason_unknown()
 return out
if __name__=='__main__':
 import json
 rows=[]
 for q,t,n in [(4,0,24),(8,1,32),(8,2,32),(8,3,32),(16,4,80),(16,5,80)]:
  r=seek(q,t,n);rows.append(r);print(r,flush=True)
 open('scratch-root-static-inverse-union-probe.json','w').write(json.dumps(rows,indent=2))
