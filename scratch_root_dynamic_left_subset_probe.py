"""Literal fixed three-pass branch constraints, never an upper oracle."""
import z3

def seek(q,word,timeout=800,initial_r=None):
    a0=[z3.Int(f'a{r}')for r in range(q)];a=list(a0);p=z3.Int('p');r=z3.Int('r')
    solver=z3.Solver();solver.set(timeout=timeout)
    solver.add(*[z3.And(v>=0,v<=q)for v in a0],z3.Or(*[v==0 for v in a0]))
    solver.add(r>=0,r<q)
    if initial_r is not None:solver.add(r==initial_r)
    def at(arr,j):return z3.Sum(*[z3.If(j==k,arr[k],0)for k in range(q)])
    def held(arr,g):
        t,s=divmod(g,q)
        return [arr[k]-arr[(k-s)%q]-t-int(k<s)<=0 for k in range(q)]
    solver.add(*held(a,q+1))
    solver.add(*held([v+z3.If(r==k,1,0)for k,v in enumerate(a)],q+1))
    for g in word:
        raw=[v+z3.If(r==k,1,0)for k,v in enumerate(a)]
        solver.add(*held(a,2*g),*held(a,3*g),*held(raw,2*g),*held(raw,3*g))
        t,s=divmod(g,q)
        e=[a[k]-a[(k-s)%q]-t-int(k<s)for k in range(q)]
        solver.add(at(e,r)>=0)
        u=[z3.If(v>0,v,0)for v in e]
        a=[a[k]-u[k]+u[(k+s)%q]for k in range(q)]
        r=(r-s)%q
    status=solver.check()
    if status==z3.sat:
        model=solver.model();return dict(q=q,word=word,a=[model.eval(v).as_long()for v in a0],r=model.eval(z3.Int('r')).as_long())
    return dict(status=str(status))

if __name__=='__main__':
    for q in range(4,17):
        holes=[g for g in range(q,q*(q-1))if g//q<g%q]
        checked=0;unknown=0;found=None
        for b in holes:
            for a in holes:
                if a>b or a+b not in holes:continue
                checked+=1;d=seek(q,(a+b,b,a))
                unknown+=d.get('status')=='unknown'
                if 'a' in d:found=d;break
            if found:break
        print(dict(q=q,checked=checked,unknown=unknown,witness=found),flush=True)
        if found:break
