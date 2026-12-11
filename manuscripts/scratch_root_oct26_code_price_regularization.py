"""PR1--4: deterministic price regularization with unchanged certificates."""
from fractions import Fraction as F
from scratch_root_oct26_circular_code_certificate import check
from scratch_root_oct26_chronological_grid_rounding import check_rounded


def regularize(code,relative_increase=F(1)):
    check(code)
    assert relative_increase>0
    p=[]
    for pair in code['parents']:
        p.append(max(F(1),*(sum((p[j] for j in P),F(0))/k
                              for k,P in zip((2,3),pair))))
    L=max(sum((p[j] for j in U),F(0)) for U in code['cover'])
    assert L>=1
    C=F(code['C'])
    epsilon=relative_increase*C/L
    alphas=list(map(F,code['costs']))
    betas=[a+epsilon*pi for a,pi in zip(alphas,p)]
    A=sum((1/b for b in betas),F(0))
    assert A<=len(p)/epsilon
    out=dict(points=code['points'],costs=list(map(str,betas)),
             parents=code['parents'],cover=code['cover'],C=str(C*(1+relative_increase)))
    check_rounded(out)
    return out,dict(coefficients=list(map(str,p)),L=str(L),epsilon=str(epsilon),
                    A=str(A),A_bound=str(len(p)/epsilon),
                    old_A=str(sum((1/a for a in alphas),F(0))),
                    source_C=str(C),regularized_C=out['C'])
