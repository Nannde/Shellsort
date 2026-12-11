"""Fresh finite exact all-unit network discovery, UNKNOWN not an upper.
No registered verifier is imported or executed.
"""
import z3,json,time,sys,importlib.util
s=importlib.util.spec_from_file_location('U','scratch-route-inverse-pressure-unit-grid.py')
U=importlib.util.module_from_spec(s);s.loader.exec_module(U)
n=int(sys.argv[1])if len(sys.argv)>1 else 16
goal=int(sys.argv[2])if len(sys.argv)>2 else n
so=z3.Solver();so.set(timeout=45000)
x=[z3.Int('x'+str(i))for i in range(n)]
so.add(z3.Distinct(x),*[z3.And(v>=0,v<n)for v in x]);a=x[:];hits=[]
for t,(i,j)in enumerate(U.network(n)):
    b=z3.Bool('b'+str(t));u=z3.Int('u'+str(t));v=z3.Int('v'+str(t))
    so.add(b==(a[i]>a[j]),z3.Implies(b,a[i]==a[j]+1))
    so.add(u==z3.If(b,a[j],a[i]),v==z3.If(b,a[i],a[j]))
    a[i]=u;a[j]=v;hits.append(z3.If(b,1,0))
so.add(z3.Sum(hits)>=goal);start=time.time();st=so.check()
out=dict(n=n,goal=goal,status=str(st),seconds=time.time()-start)
if st==z3.sat:
    model=so.model();p=[model.eval(v).as_long()for v in x]
    w=U.unit_history(p,U.network(n));assert w>=goal
    out.update(source=p,moves=w)
elif st==z3.unknown:out['reason']=so.reason_unknown()
print(out,flush=True)
open('scratch-route-inverse-pressure-unit-grid-smt-'+str(n)+'-'+str(goal)+'.json','w').write(json.dumps(out,indent=2))
