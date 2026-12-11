import z3

def median_order(H,upper=False):
    out=[]
    def rec(lo,hi):
        if lo>hi:return
        mid=(lo+hi+(1 if upper else 0))//2
        out.append(mid);rec(lo,mid-1);rec(mid+1,hi)
    rec(0,H-1);return out

def bitreverse(H):
    bits=(H-1).bit_length()
    return sorted(range(H),key=lambda d:int(f'{d:0{bits}b}'[::-1],2))

def solve(H,order):
    solver=z3.Optimize();solver.set(timeout=15000)
    initial=[z3.Int(f'x{i}') for i in range(2*H)]
    solver.add(*(z3.And(v>=0,v<=2) for v in initial))
    solver.add(z3.Sum([z3.If(v==1,1,0) for v in initial])==1)
    x=list(initial);moves=[]
    for d in order:
        for i in range(H-d):
            j=H+i+d;a,b=x[i],x[j]
            moves.append(z3.If(z3.Or(z3.And(a==1,b==0),z3.And(a==2,b==1)),1,0))
            k=len(moves);lo=z3.Int(f'L{k}');hi=z3.Int(f'R{k}')
            solver.add(lo==z3.If(a<b,a,b),hi==z3.If(a<b,b,a))
            x[i],x[j]=lo,hi
    objective=z3.Sum(moves);solver.maximize(objective)
    status=solver.check()
    if status!=z3.sat:return status
    model=solver.model();values=[model.eval(v).as_long() for v in initial]
    current=list(values);path=[current.index(1)]
    for d in order:
        for i in range(H-d):
            j=H+i+d
            if current[i]>current[j]:
                if 1 in (current[i],current[j]):path.append(j if current[i]==1 else i)
                current[i],current[j]=current[j],current[i]
    assert len(path)==len(set(path))
    return dict(H=H,order=order,moves=len(path)-1,initial=values,path=path)

if __name__=='__main__':
    for H in (4,8,16):
        print('median',solve(H,median_order(H)),flush=True)
        print('bitreverse',solve(H,bitreverse(H)),flush=True)
