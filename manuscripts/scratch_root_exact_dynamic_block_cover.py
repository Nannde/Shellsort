"""Exact-certified bounded fractional block-cover LP; dynamic lab only.

SciPy proposes primal/dual values; Fraction checks certify ALL constraints
and exact dual equality. Failure/limit returns UNKNOWN without objective.
No frozen source or verifier imports. Still exponential in block subsets.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations


@lru_cache(None)
def pair_phi(left,right):
    return sum((F(1,max(p,j)) for p,a in enumerate(left,1)
                for j,b in enumerate(right,1) if a>b),F(0))


def phi(x,U,V):
    return pair_phi(tuple(sorted((x[i] for i in U),reverse=True)),
                    tuple(sorted(x[j] for j in V)))


def solve_cover(x,P,edges,max_blocks=4096,solver_seconds=3):
    E=set(map(tuple,edges));Q=len(x)-P
    assert P>=1 and Q>=1 and len(set(x))==len(x)
    assert all(0<=i<P<=j<len(x) for i,j in E)
    inverse=sorted(e for e in E if x[e[0]]>x[e[1]])
    if not inverse:
        return dict(status='exact',value=F(0),blocks=[],dual=[],inverse=[])
    if ((1<<P)-1)*((1<<Q)-1)>max_blocks:
        return dict(status='unknown',reason='explicit block-enumeration limit; no value')
    from scipy.optimize import linprog
    import numpy as np
    blocks=[]
    for a in range(1,1<<P):
        U=tuple(i for i in range(P) if a>>i&1)
        for b in range(1,1<<Q):
            V=tuple(P+j for j in range(Q) if b>>j&1)
            if any(x[i]>x[j] and (i,j) not in E for i in U for j in V):continue
            covered=[k for k,(i,j) in enumerate(inverse) if i in U and j in V]
            if not covered:continue
            blocks.append((U,V,phi(x,U,V),covered))
    matrix=np.zeros((len(inverse),len(blocks)))
    for j,(_,_,_,covered) in enumerate(blocks):matrix[covered,j]=1
    result=linprog([float(b[2]) for b in blocks],A_ub=-matrix,
                   b_ub=-np.ones(len(inverse)),bounds=(0,None),method='highs',
                   options={'time_limit':solver_seconds})
    if not result.success:
        return dict(status='unknown',reason='bounded numeric proposal incomplete; no value')
    weights=[F(float(v)).limit_denominator(1000000) for v in result.x]
    dual=[F(float(-v)).limit_denominator(1000000) for v in result.ineqlin.marginals]
    if any(v<0 for v in weights+dual):
        return dict(status='unknown',reason='exact nonnegative certificate failed; no value')
    for k in range(len(inverse)):
        if sum((weights[j] for j,b in enumerate(blocks) if k in b[3]),F(0))<1:
            return dict(status='unknown',reason='exact primal coverage failed; no value')
    for U,V,cost,covered in blocks:
        if sum((dual[k] for k in covered),F(0))>cost:
            return dict(status='unknown',reason='exact dual inequality failed; no value')
    primal=sum((w*b[2] for w,b in zip(weights,blocks)),F(0))
    if primal!=sum(dual,F(0)):
        return dict(status='unknown',reason='exact primal/dual equality failed; no value')
    selected=[dict(U=U,V=V,weight=w,cost=cost)
              for w,(U,V,cost,_) in zip(weights,blocks) if w]
    return dict(status='exact',value=primal,blocks=selected,dual=dual,inverse=inverse,
                candidateBlocks=len(blocks),exactPrimalDualCertified=True)
