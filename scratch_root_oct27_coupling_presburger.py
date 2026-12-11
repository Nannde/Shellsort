"""All-parameter six-mode closure, reduced to quantifier-free LINEAR arithmetic.

Uses exact four-runner affine sort formula from the existing fold module.
Odd g>=3 is normalized by g mod4 and 0<=e<2g. No finite bound on g.
UNSAT is a symbolic solver result, not Lean verification or a fee theorem.
"""
import json
import z3
from scratch_root_oct24_multichain_fold import fold as numeric_fold


def sorted4(items):
    x=list(items)
    for i,j in ((0,1),(2,3),(0,2),(1,3),(1,2)):
        a,b=x[i],x[j];x[i]=z3.If(a<=b,a,b);x[j]=z3.If(a<=b,b,a)
    return x


def symbolic_fold(a,h,residue):
    g=4*h+residue
    order=[j*residue%4 for j in range(4)]
    shifts=[j*h+(j*residue)//4 for j in range(4)]
    zs=[shifts[j]-a[r] for j,r in enumerate(order)]
    # Validated below: -g<=z<=g, so quotient is one of -1,0,1.
    quotient=[z3.If(z<0,-1,z3.If(z>=g,1,0)) for z in zs]
    remainders=[z3.If(z<0,z+g,z3.If(z>=g,z-g,z)) for z in zs]
    rem=sorted4(remainders)
    turns=sum(quotient)
    base=z3.If(turns<0,-1,z3.If(turns>=4,1,0))
    rotation=turns-4*base
    base_times_g=z3.If(turns<0,-g,z3.If(turns>=4,g,0))
    out=[None]*4
    for j,r in enumerate(order):
        alternatives=[rem[(j+k)%4]+(g if j+k>=4 else 0) for k in range(4)]
        chosen=alternatives[-1]
        for k in range(2,-1,-1):chosen=z3.If(rotation==k,alternatives[k],chosen)
        out[r]=-chosen-base_times_g+shifts[j]
    side_conditions=[z>=-g for z in zs]+[z<=g for z in zs]
    side_conditions += [turns>=-4,turns<=4,rotation>=0,rotation<4]
    return out,side_conditions


def projected(a):
    even=a[0]+a[2];odd=a[1]+a[3]
    return [(even+1)/2,(odd+1)/2,even/2,odd/2]


def eq(a,b):return z3.And(*[x==y for x,y in zip(a,b)])


def prove():
    results=[];numeric_checks=0
    for residue in (1,3):
        for parity in (0,1):
            for even_hole,odd_hole in ((0,0),(1,0),(0,1),(1,1)):
                h=z3.Int('h');z=z3.Int('z');g=4*h+residue;e=2*z+parity
                assumptions=[h>=(1 if residue==1 else 0),e>=0,e<2*g]
                B=[z+parity,z3.IntVal(0),z,z3.IntVal(0)]
                A=B[:]
                if even_hole:
                    s=1 if parity==0 else -1;A[0]+=s;A[2]-=s
                if odd_hole:A[1]+=1;A[3]-=1
                X,sideA=symbolic_fold(A,h,residue)
                Y,sideB=symbolic_fold(B,h,residue)
                projectionX=projected(X);projectionY=projected(Y)
                delta=X[0]+X[2]-Y[0]-Y[2]
                conclusion=z3.And(eq(projectionY,Y),
                    z3.Or(eq(projectionX,Y),z3.And(eq(projectionX,X),z3.Or(delta==-1,delta==1))))
                # No unbounded products, variable divisors, or quantifiers.
                s=z3.SolverFor('QF_LIA');s.set(timeout=15000)
                s.add(*assumptions)
                assert s.check()==z3.sat
                s.push();s.add(z3.Not(z3.And(*(sideA+sideB))))
                side_status=s.check();assert side_status==z3.unsat,(residue,parity,even_hole,odd_hole,'side',side_status)
                s.pop();s.add(z3.Not(conclusion))
                status=s.check();assert status==z3.unsat,(residue,parity,even_hole,odd_hole,status,s.model() if status==z3.sat else None)
                results.append(dict(residue=residue,parity=parity,holes=[even_hole,odd_hole],
                                    side_conditions=str(side_status),closure=str(status)))
                # Independent numerical reference for the encoded fold itself.
                for hh in range(1 if residue==1 else 0,8):
                    gg=4*hh+residue
                    for ee in range(parity,2*gg,2):
                        env=[(h,z3.IntVal(hh)),(z,z3.IntVal(ee//2))]
                        evaluate=lambda a:tuple(z3.simplify(z3.substitute(t,*env)).as_long() for t in a)
                        assert evaluate(X)==numeric_fold(evaluate(A),gg)
                        assert evaluate(Y)==numeric_fold(evaluate(B),gg)
                        numeric_checks+=2
    return dict(symbolic_cases=len(results),results=results,numeric_fold_crosschecks=numeric_checks,
                solver_version=z3.get_version_string(),logic='QF_LIA',
                scope='all odd gap sizes in normalized two-hole case; no signed-fee or final complexity theorem')


if __name__=='__main__':
    result=prove()
    with open('scratch-root-oct27-coupling-presburger-audit.json','w',encoding='utf-8') as f:
        json.dump(result,f,indent=2)
    print(json.dumps(result))
