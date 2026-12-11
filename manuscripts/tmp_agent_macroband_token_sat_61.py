import z3
from tmp_agent_macroband_token_path_61 import median_order,bitreverse

def solve(H,order,threshold,start=None):
    solver=z3.Solver();solver.set(timeout=15000)
    initial=[z3.Int(f'x{i}') for i in range(2*H)]
    solver.add(*(z3.Or(v==0,v==1,v==2) for v in initial))
    solver.add(z3.Sum([z3.If(v==1,1,0) for v in initial])==1)
    if start is not None:solver.add(initial[start]==1)
    x=list(initial);moves=[]
    for d in order:
        for i in range(H-d):
            j=H+i+d;a,b=x[i],x[j]
            moves.append(z3.If(z3.Or(z3.And(a==1,b==0),z3.And(a==2,b==1)),1,0))
            k=len(moves);lo=z3.Int(f'L{k}');hi=z3.Int(f'R{k}')
            solver.add(lo==z3.If(a<b,a,b),hi==z3.If(a<b,b,a))
            x[i],x[j]=lo,hi
    solver.add(z3.Sum(moves)>=threshold)
    status=solver.check()
    if status!=z3.sat:return dict(H=H,threshold=threshold,start=start,status=str(status))
    model=solver.model();values=[model.eval(v).as_long() for v in initial]
    current=list(values);path=[current.index(1)]
    for d in order:
        for i in range(H-d):
            j=H+i+d
            if current[i]>current[j]:
                if 1 in (current[i],current[j]):path.append(j if current[i]==1 else i)
                current[i],current[j]=current[j],current[i]
    assert len(path)==len(set(path))
    return dict(H=H,threshold=threshold,start=start,status=str(status),moves=len(path)-1,initial=values,path=path)

if __name__=='__main__':
    for start in (24,0,None):print(solve(16,median_order(16),8,start),flush=True)
