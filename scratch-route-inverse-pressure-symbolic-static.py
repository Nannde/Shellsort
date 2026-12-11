"""Fresh exact symbolic static wholeword marked-edge discovery.
An UNKNOWN is only UNKNOWN. No growing-q conclusion from any status.
"""
import z3,json,time,importlib.util,sys
s=importlib.util.spec_from_file_location('W','scratch-route-entropy-fee-continuation-window-sweep.py');W=importlib.util.module_from_spec(s);s.loader.exec_module(W)
def solve(q,goal):
 word=W.build(q,q+1)['word'];so=z3.Solver();so.set(timeout=45000);a=[z3.Int(f'a_0_{r}')for r in range(q)];mark=[z3.Bool(f'm_0_{r}')for r in range(q)];initial=a[:];initialmark=mark[:];hits=[]
 so.add(z3.Or([v==0 for v in a]))
 def constraints(a,m,anchors):
  so.add(z3.PbEq([(v,1)for v in m],1))
  so.add(*[z3.And(v>=0,v<=q)for v in a])
  for h in anchors:
   for r in range(q):
    j=(r+h)%q;k=(r+h)//q
    so.add(a[j]<=a[r]+k,a[j]+z3.If(m[j],1,0)<=a[r]+z3.If(m[r],1,0)+k)
 constraints(a,mark,[q+1]);checka=[a];checkmark=[mark]
 for t,g in enumerate(word):
  constraints(a,mark,[2*g,3*g]);s=g%q;e=[a[r]-a[(r-g)%q]+(r-g)//q for r in range(q)];u=[z3.Int(f'u_{t}_{r}')for r in range(q)]
  so.add(*[u[r]==z3.If(e[r]>0,e[r],0)for r in range(q)])
  left=[z3.And(mark[r],e[r]>=0)for r in range(q)];right=[z3.And(mark[r],e[(r+s)%q]>0)for r in range(q)];still=[z3.And(mark[r],e[r]<0,e[(r+s)%q]<=0)for r in range(q)]
  so.add(z3.Not(z3.And(z3.Or(left),z3.Or(right))))
  nxt=[z3.Int(f'a_{t+1}_{r}')for r in range(q)];nm=[z3.Bool(f'm_{t+1}_{r}')for r in range(q)]
  so.add(*[nxt[r]==a[r]-u[r]+u[(r+s)%q]for r in range(q)])
  so.add(*[nm[r]==z3.Or(left[(r+s)%q],right[(r-s)%q],still[r])for r in range(q)])
  hit=z3.Bool(f'L_{t}');so.add(hit==z3.Or(left));hits.append(hit);a,mark=nxt,nm;constraints(a,mark,[q+1]);checka.append(a);checkmark.append(mark)
 so.add(z3.PbGe([(v,1)for v in hits],goal));start=time.monotonic();st=so.check();out=dict(q=q,goal=goal,status=str(st),seconds=time.monotonic()-start,word=word)
 if st==z3.sat:
  model=so.model();out['counts']=[model.eval(v).as_long()for v in initial];out['r']=next(r for r in range(q)if z3.is_true(model.eval(initialmark[r])));out['fee']=sum(z3.is_true(model.eval(v))for v in hits)
 if st==z3.unknown:out['reason']=so.reason_unknown()
 print(out,flush=True);open(f'scratch-route-inverse-pressure-symbolic-static-q{q}-goal{goal}.json','w').write(json.dumps(out,indent=2))
if __name__=='__main__':solve(*(map(int,sys.argv[1:]or['16','3'])))
