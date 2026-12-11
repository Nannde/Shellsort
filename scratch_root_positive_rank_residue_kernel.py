"""Positive entrywise rank-pair reserves for the complete actual Shellsort orbit.

Rank basis includes tau=M (the block-boundary stair). Its inclusion is
essential: v is the AVERAGE of all basis fields. Kernel positivity is
entrywise; no PSD claim is made or needed.
"""
from fractions import Fraction as F
from scratch_root_ordinary_divisor_energy_bridge import validate_input,pass_literal,cut_moments


def rank_fields(x):
    validate_input(x);M=len(x)
    return tuple(tuple(M*int(a>=tau)-i for i,a in enumerate(x))
                 for tau in range(1,M+1))


def gram_tail(fields,d):
    M=len(fields)
    if d<1 or M%d:raise ValueError('positive physical divisor required')
    L=M//d;res=[]
    for v in fields:
        z=[sum(v[i] for i in range(r,M,d)) for r in range(d)]
        res.append(tuple(L*v[i]-z[i%d] for i in range(M)))
    return tuple(tuple(F(sum(a*b for a,b in zip(u,v)),L*L) for v in res) for u in res)


def reserve(x,d):
    M=len(x);before=gram_tail(rank_fields(x),d);base=gram_tail(rank_fields(tuple(range(M))),d)
    K=tuple(tuple(before[i][j]-base[i][j] for j in range(M)) for i in range(M))
    assert all(a>=0 for row in K for a in row)
    return K


def reserve_from_joint_charges(x,d):
    M=len(x);fields=rank_fields(x);target=rank_fields(tuple(range(M)));mom=cut_moments(x)
    z=[tuple(sum(v[i] for i in range(a,M,d)) for a in range(d)) for v in fields]
    z0=[tuple(sum(v[i] for i in range(a,M,d)) for a in range(d)) for v in target]
    return tuple(tuple(M*(mom[t+1]+mom[s+1])-F(d,M)*sum(z[t][a]*z[s][a]-z0[t][a]*z0[s][a]
                    for a in range(d)) for s in range(M)) for t in range(M))


def rank_crossings(x,g):
    M=len(x);I=[0]*M
    for i in range(M):
        for j in range(i+g,M,g):
            if x[i]>x[j]:
                for tau in range(x[j]+1,x[i]+1):I[tau-1]+=1
    return tuple(I)


def weighted_kernel(kernels,alpha=1):
    M=len(kernels[1]);levels=sorted(d for d in kernels if d<M)
    return tuple(tuple(sum((F(d**alpha)*(kernels[d][i][j]-kernels[2*d][i][j])
                           for d in levels),F(0)) for j in range(M)) for i in range(M))


def actual_rank_pair_history(x,word,alpha=1):
    validate_input(x);M=len(x)
    if M<2 or M&(M-1):raise ValueError('power-two ordinary rank permutation required')
    if not isinstance(alpha,int) or alpha<1:raise ValueError('positive integer alpha required')
    levels=[1<<i for i in range(M.bit_length())]
    current=tuple(x);K={d:reserve(current,d) for d in levels}
    P=weighted_kernel(K,alpha);P0=P
    paid=[[F(0) for _ in range(M)] for _ in range(M)];rows=[]
    for g in word:
        I=rank_crossings(current,g);out,W,C,B=pass_literal(current,g)
        newK={d:reserve(out,d) for d in levels};newP=weighted_kernel(newK,alpha)
        D=min(M,g&-g)
        for d in levels:
            assert all(K[d][i][j]>=newK[d][i][j] for i in range(M) for j in range(M))
        for i in range(M):
            for j in range(M):
                exact=M*g*(I[i]+I[j])
                assert K[1][i][j]-newK[1][i][j]==exact
                if D<M:
                    fee=D**alpha*exact
                    assert P[i][j]-newP[i][j]>=fee
                    paid[i][j]+=fee
                assert paid[i][j]<=P0[i][j]-newP[i][j]
        rows.append(dict(g=g,W=W,C=C,scans=B,crossings=I))
        current=out;K=newK;P=newP
    return dict(output=current,initial_kernel=P0,final_kernel=P,
                paid=tuple(map(tuple,paid)),rows=rows)
