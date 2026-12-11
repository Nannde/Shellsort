import z3

def order(H):
    if H==1:return[0]
    smaller=order(H//2)
    return[2*d for d in smaller]+[2*d+1 for d in reversed(smaller)]

def witness(H,required):
    solver=z3.Solver();solver.set(timeout=10000)
    initial=[z3.Int(f'x{i}') for i in range(2*H)]
    solver.add(*(z3.And(v>=0,v<2*H) for v in initial),z3.Distinct(*initial))
    x=list(initial);moves=[]
    for d in order(H):
        for i in range(H-d):
            j=H+i+d;a,b=x[i],x[j];k=len(moves)
            moves.append(z3.If(a>b,1,0));lo=z3.Int(f'L{k}');hi=z3.Int(f'R{k}')
            solver.add(lo==z3.If(a>b,b,a),hi==z3.If(a>b,a,b));x[i],x[j]=lo,hi
    solver.add(z3.Sum(moves)>=required)
    status=solver.check()
    if status!=z3.sat:return str(status)
    model=solver.model();values=[model.eval(v).as_long() for v in initial]
    actual=list(values);count=0
    for d in order(H):
        for i in range(H-d):
            j=H+i+d
            if actual[i]>actual[j]:actual[i],actual[j]=actual[j],actual[i];count+=1
    return dict(H=H,order=order(H),initial=values,moves=count,threshold=required)

if __name__=='__main__':
    print(witness(8,16),flush=True)
    print(witness(8,20),flush=True)
