import z3,json,time
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('B','scratch-route-inverse-pressure-biclique-whole-fiber.py');B=module_from_spec(s)
# Standalone definitions avoid running imported discovery enumerations.
def gray(n):
 if n==1:return [0]
 a=gray(n//2);return [2*x for x in a]+[2*x+1 for x in a[::-1]]
def solve(n,goal):
 E=[(i,n//2+j) for d in gray(n) for i in range(n//2) if 0<=(j:=i+d-(n//2-1))<n//2]
 so=z3.Solver();so.set(timeout=45000);x=[z3.Int('x'+str(i)) for i in range(n)]
 so.add(z3.Distinct(x),*[z3.And(k>=0,k<n) for k in x]);a=x[:];hits=[]
 for t,(i,j) in enumerate(E):
  b=z3.Bool('b'+str(t));u=z3.Int('u'+str(t));v=z3.Int('v'+str(t))
  so.add(b==(a[i]>a[j]),u==z3.If(b,a[j],a[i]),v==z3.If(b,a[i],a[j]));a[i]=u;a[j]=v;hits.append(z3.If(b,1,0))
 so.add(z3.Sum(hits)>=goal);t=time.time();st=so.check();out=dict(n=n,goal=goal,status=str(st),seconds=time.time()-t)
 if st==z3.sat:
  m=so.model();p=[m.eval(k).as_long() for k in x];out['source']=p;out['moves']=sum(m.eval(k).as_long() for k in hits)
 elif st==z3.unknown:out['reason']=so.reason_unknown()
 print(out,flush=True);open('scratch-route-inverse-pressure-biclique-goal-'+str(n)+'-'+str(goal)+'.json','w').write(json.dumps(out,indent=2))
solve(16,27)
