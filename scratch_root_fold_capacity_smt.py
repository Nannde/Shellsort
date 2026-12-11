"""Exact common-word peak feasibility; UNSAT/unknown are kept distinct."""
from pathlib import Path
import json,sys,time
import z3

def weight(e):
    out=0
    while e:
        d=(e+1)%3-1;e=(e-d)//3;out+=abs(d)
    return out

def build(M,K,timeout=45000):
    s=z3.Solver();s.set(timeout=timeout)
    selected={q:z3.Bool(f'u{q}') for q in range(3,2*M,2)}
    selected[1]=z3.BoolVal(True)
    if M>1:s.add(z3.Not(selected[2*M-1]))
    for p in range(5,2*M,2):s.add(z3.Or(z3.Not(selected[p]),z3.Not(selected[p-2])))
    A=[z3.IntVal(0)]
    variables=0
    for e in range(1,M+1):
        x=z3.IntVal(e);c=z3.IntVal(0)
        for q in range(2*e-1,2,-2):
            d=z3.Int(f'd{e}_{q}');y=z3.Int(f'x{e}_{q}');paid=z3.Int(f'c{e}_{q}');r=q//2
            s.add(d>=0,y>=0,y<=e,paid>=0,paid<=K)
            s.add(z3.If(selected[q],
                z3.And(q*d<=x+r,x+r<q*(d+1),
                       y==z3.If(x-q*d>=0,x-q*d,q*d-x),paid==c+d),
                z3.And(d==0,y==x,paid==c)))
            need=z3.If(y==0,0,z3.If(y%2==1,1,2))
            s.add(paid+need<=K)
            x,c=y,paid;variables+=3
        a=z3.Int(f'A{e}');s.add(a==c+x,a>=1,a<=K,a%2==e%2);A.append(a)
    for e in range(M):s.add(z3.Or(A[e+1]==A[e]+1,A[e+1]==A[e]-1))
    for e in range(1,M+1,2):
        guard=z3.And(selected[e],*[z3.Not(selected[q]) for q in range(e+2,2*e,2)])
        s.add((A[e]==1)==guard)
        for j in range((e-1)//2+1):s.add(z3.Implies(A[e]==1,A[e-j]==1+A[j]))
    for h in range(1,min(K,4)+1):
        C=(3**h-1)//2
        if C<=M:
            guard=z3.And(*[A[e]<=h for e in range(1,C+1)])
            for e in range(1,C+1):s.add(z3.Implies(guard,A[e]==weight(e)))
    if K>=5 and M>=41:s.add(z3.Or(*[A[e]==5 for e in range(5,42,2)]))
    return s,A,selected,variables

def run(M,K,timeout=45000):
    start=time.monotonic();s,A,U,n=build(M,K,timeout);result=s.check()
    out=dict(M=M,K=K,result=str(result),elapsed_seconds=time.monotonic()-start,integer_variables=n,assertions=len(s.assertions()),timeout_ms=timeout)
    if result==z3.sat:
        model=s.model();word=tuple(q for q in sorted(U,reverse=True) if z3.is_true(model.eval(U[q])))
        fees=[]
        for e in range(M+1):
            x=e;cost=0
            for q in word:
                d=(x+q//2)//q;cost+=d;x=abs(x-q*d)
            fees.append(cost)
        assert max(fees)<=K and fees==[model.eval(a).as_long() for a in A]
        out.update(word=word,fees=fees,literal_model_verified=True)
    elif result==z3.unknown:
        out['reason_unknown']=s.reason_unknown()
    return out
if __name__=='__main__':
    M=int(sys.argv[1]);K=int(sys.argv[2]);ms=int(sys.argv[3]) if len(sys.argv)>3 else 45000
    out=run(M,K,ms)
    target=Path(f'scratch-root-fold-capacity-smt-M{M}-K{K}-diagnostic.json')
    target.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(out))
