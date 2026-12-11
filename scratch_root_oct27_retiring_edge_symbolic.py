"""Symbolic move-commutator edge bounds; no comparison theorem inferred.

All-size conclusion additionally requires the documented normalization.
QF_LIA counterexample checks are not Lean verification.
"""
import json
import z3
from scratch_root_oct27_coupling_presburger import symbolic_fold,projected,eq


def valid(a):
    return z3.And(a[0]-a[2]>=-1,a[0]-a[2]<=2,a[1]-a[3]>=-1,a[1]-a[3]<=2)


def fee2(a,r):
    s=(r+2)%4
    return z3.If(r+4*a[r]+2 < s+4*a[s],1,0)


def marker_fee2(A,T):
    return sum(z3.If(T[r]==A[r]+1,fee2(A,r),0) for r in range(4))


def fee_g(a,r,g,res):
    p=r+4*a[r]
    return sum(z3.If(p+l*g < (r+l*res)%4+4*a[(r+l*res)%4],1,0) for l in range(1,9))


def marker_fee_g(A,T,g,res):
    return sum(z3.If(T[r]==A[r]+1,fee_g(A,r,g,res),0) for r in range(4))


def full_fee_g(a,r,g,res,turns):
    """Exact unbounded-e fee, e=e0+2*g*turns; no periodic-fee assumption."""
    fees=[];conditions=[]
    for first in range(1,5):
        s=(r+first*res)%4
        numerator=s+4*a[s]-(r+4*a[r])-first*g
        conditions += [numerator>=-12*g,numerator<=12*g]
        ceiling=z3.IntVal(3)
        for q in range(2,-4,-1):ceiling=z3.If(numerator<=4*q*g,q,ceiling)
        # Same parity shifts the threshold and marker equally. Cross parity
        # shifts the signed progression count by +turns or -turns.
        correction=0 if s%2==r%2 else (turns if r%2 else -turns)
        count=ceiling+correction
        fees.append(z3.If(count>0,count,0))
    return sum(fees),conditions


def full_marker_fee_g(A,T,g,res,turns):
    values=[];conditions=[]
    for r in range(4):
        value,side=full_fee_g(A,r,g,res,turns)
        values.append(z3.If(T[r]==A[r]+1,value,0))
        conditions += [z3.Implies(T[r]==A[r]+1,c) for c in side]
    return sum(values),conditions


def one_step_edge(A,T):
    return z3.And(sum(T)-sum(A)==1,*[z3.And(T[r]>=A[r],T[r]<=A[r]+1) for r in range(4)])


def retirement_potential(A,B,death,base_e,turns):
    h0=A[0]!=B[0];h1=A[1]!=B[1]
    nonpositive=z3.Or(turns<0,z3.And(turns==0,base_e<=0))
    return z3.If(death,z3.If(z3.And(h0,h1),1,
                   z3.If(h0,z3.If(nonpositive,1,-1),z3.If(nonpositive,-1,1))),0)


def run():
    rows=[]
    for res in (1,3):
      for parity in (0,1):
       for ev,od in ((0,0),(1,0),(0,1),(1,1)):
        for r in range(4):
            h=z3.Int('h');z=z3.Int('z');turns=z3.Int('turns');g=4*h+res;e=2*z+parity
            A=[z+parity,z3.IntVal(0),z,z3.IntVal(0)]
            if ev:
                change=1 if parity==0 else -1;A[0]+=change;A[2]-=change
            if od:A[1]+=1;A[3]-=1
            T=A[:];T[r]+=1
            X,sideX=symbolic_fold(A,h,res);Y,sideY=symbolic_fold(T,h,res)
            B=projected(A);U=projected(T)
            ga,gside=full_fee_g(A,r,g,res,turns)
            gb,bside=full_marker_fee_g(B,U,g,res,turns)
            solver=z3.SolverFor('QF_LIA');solver.set(timeout=20000)
            solver.add(h>=(1 if res==1 else 0),e>=-1,e<2*g-1,valid(A),valid(T))
            start=solver.check()
            if start==z3.unsat:
                rows.append(dict(case=[res,parity,ev,od,r],status='EMPTY_EDGE_TYPE'))
                continue
            assert start==z3.sat
            # Formula preconditions including the finite summation cutoff.
            cutoff=[r+4*A[r]+9*g>=s+4*A[s] for s in range(4)]
            for rr in range(4):
                cutoff += [z3.Implies(U[rr]==B[rr]+1,rr+4*B[rr]+9*g>=s+4*B[s]) for s in range(4)]
            pre=z3.And(*(sideX+sideY+cutoff+gside+bside),one_step_edge(X,Y),one_step_edge(B,U))
            solver.push();solver.add(z3.Not(pre));prestatus=solver.check()
            if prestatus!=z3.unsat:
                return dict(status='NOT_PROVED',phase='formula_precondition',case=[res,parity,ev,od,r],
                            solver=str(prestatus),model=str(solver.model()) if prestatus==z3.sat else '')
            solver.pop()
            K=ga+marker_fee2(X,Y)-fee2(A,r)-gb
            deathA=z3.And(z3.Not(eq(A,B)),eq(X,projected(X)))
            deathT=z3.And(z3.Not(eq(T,U)),eq(Y,projected(Y)))
            phiA=retirement_potential(A,B,deathA,e,turns)
            phiT=retirement_potential(T,U,deathT,e+(1 if r%2==0 else -1),turns)
            one_sided=2*K<=z3.If(deathA,1,0)+z3.If(deathT,1,0)+phiT-phiA
            conclusion=z3.And(K>=-1,K<=1,z3.Implies(z3.And(z3.Not(deathA),z3.Not(deathT)),K==0),one_sided)
            solver.add(z3.Not(conclusion));status=solver.check()
            if status!=z3.unsat:
                return dict(status='NOT_PROVED',phase='edge_bound',case=[res,parity,ev,od,r],
                            solver=str(status),model=str(solver.model()) if status==z3.sat else '')
            rows.append(dict(case=[res,parity,ev,od,r],preconditions=str(prestatus),edge_bound=str(status)))
        print(json.dumps(dict(completed=len(rows))),flush=True)
    return dict(status='UNSAT_ALL_CASES',cases=rows,logic='QF_LIA',solver=z3.get_version_string(),
                scope='all-gap/all-integer-turn move-edge retirement and one-sided telescoping bound; comparison fee not covered')


if __name__=='__main__':
    result=run()
    with open('scratch-root-oct27-retiring-edge-symbolic-audit.json','w',encoding='utf-8') as f:json.dump(result,f,indent=2)
    print(json.dumps({k:v for k,v in result.items() if k!='cases'}))
