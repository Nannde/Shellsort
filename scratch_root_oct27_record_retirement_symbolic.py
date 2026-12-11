"""Unbounded finite-left-boundary record correction via QF_LIA.

Tracks whether a marked key has a lower key on its left g-chain.
The opposite-parity count can have arbitrarily many 2g turns.
"""
import json
import z3
from scratch_root_oct27_coupling_presburger import symbolic_fold,projected,eq
from scratch_root_oct27_retiring_edge_symbolic import valid,one_step_edge


def left_low(A,r,g,res,turns):
    p=r+4*A[r];s=(r-res)%4
    lower=z3.Or(turns>=1,p-g<s+4*A[s])
    return z3.If(p<g,0,z3.If(p>=2*g,1,z3.If(lower,1,0)))


def at_position(A,p,r,g,res,other_turns):
    s=(r-res)%4
    lower=z3.Or(other_turns>=1,p-g<s+4*A[s])
    return z3.If(p<g,0,z3.If(p>=2*g,1,z3.If(lower,1,0)))


def boundary_potential(A,B,parities,marker_parity,g,res,turns):
    values=[]
    for parity in (0,1):
        count=A[parity]+A[parity+2]
        r=(2*parities[parity]+parity)%4
        high=2*count+parity;low=high-2
        shift=turns if parity==marker_parity else z3.IntVal(0)
        phi=at_position(A,high,r,g,res,shift)-at_position(B,low,(r-2)%4,g,res,shift)
        if parity!=marker_parity:phi=z3.If(turns>=1,0,phi)
        values.append(z3.If(A[parity]!=B[parity],phi,0))
    return sum(values)


def run():
    rows=[]
    for res in (1,3):
      for even_parity in (0,1):
       for odd_parity in (0,1):
        for ev,od in ((0,0),(1,0),(0,1),(1,1)):
         for r in range(4):
            h=z3.Int('h');u=z3.Int('u');v=z3.Int('v');turns=z3.Int('turns')
            g=4*h+res;a=2*u+even_parity;b=2*v+odd_parity
            A=[u+even_parity,v+odd_parity,u,v]
            if ev:
                s=1 if even_parity==0 else -1;A[0]+=s;A[2]-=s
            if od:
                s=1 if odd_parity==0 else -1;A[1]+=s;A[3]-=s
            T=A[:];T[r]+=1
            B=projected(A);U=projected(T)
            X,sx=symbolic_fold(A,h,res);Y,sy=symbolic_fold(T,h,res)
            p=r+4*A[r]
            other=b if r%2==0 else a
            marker_count=a if r%2==0 else b
            solver=z3.SolverFor('QF_LIA');solver.set(timeout=20000)
            solver.add(h>=(1 if res==1 else 0),turns>=0,other>=0,other<2*g,
                       marker_count>=0,p>=0,p<=2*g+1,valid(A),valid(T))
            for s in range(4):
                solver.add(A[s]>=0 if s%2==r%2 else z3.Or(turns>=1,A[s]>=0))
            status=solver.check()
            if status==z3.unsat:
                rows.append(dict(case=[res,even_parity,odd_parity,ev,od,r],status='EMPTY'))
                continue
            assert status==z3.sat
            pre=z3.And(*(sx+sy),one_step_edge(X,Y),one_step_edge(B,U),
                *[z3.Implies(U[s]==B[s]+1,z3.And(s%2==r%2,s+4*B[s]>=p-2,s+4*B[s]<=p+2)) for s in range(4)])
            solver.push();solver.add(z3.Not(pre));ps=solver.check();solver.pop()
            if ps!=z3.unsat:return dict(status='NOT_PROVED',phase='preconditions',case=[res,even_parity,odd_parity,ev,od,r],solver=str(ps))
            chiA=left_low(A,r,g,res,turns)
            chiB=sum(z3.If(U[s]==B[s]+1,left_low(B,s,g,res,turns),0) for s in range(4))
            da=z3.And(z3.Not(eq(A,B)),eq(X,projected(X)))
            dt=z3.And(z3.Not(eq(T,U)),eq(Y,projected(Y)))
            psA=[even_parity,odd_parity];psT=psA[:];psT[r%2]=1-psT[r%2]
            phiA=boundary_potential(A,B,psA,r%2,g,res,turns)
            phiT=boundary_potential(T,U,psT,r%2,g,res,turns)
            exception=z3.And(turns==0,z3.Or(
                z3.And(a==g,2*b==g-3,ev==1,od==0,p==g),
                z3.And(2*a==g-1,b==g,ev==0,od==1,p==g+1)))
            solver.add(chiA-chiB>z3.If(da,1,0)+z3.If(dt,1,0)+phiT-phiA+z3.If(exception,1,0))
            out=solver.check()
            if out!=z3.unsat:
                return dict(status='NOT_PROVED',phase='retirement_support',case=[res,even_parity,odd_parity,ev,od,r],
                            solver=str(out),model=str(solver.model()) if out==z3.sat else '')
            rows.append(dict(case=[res,even_parity,odd_parity,ev,od,r],preconditions=str(ps),support=str(out)))
        print(json.dumps(dict(completed=len(rows))),flush=True)
    return dict(status='UNSAT_ALL_CASES',cases=rows,logic='QF_LIA',solver=z3.get_version_string(),
                scope='record edge bound with telescoping boundary potential and two incompatible exceptional edges')


if __name__=='__main__':
    result=run()
    with open('scratch-root-oct27-record-retirement-symbolic-audit.json','w',encoding='utf-8') as f:json.dump(result,f,indent=2)
    print(json.dumps({k:v for k,v in result.items() if k!='cases'}))
