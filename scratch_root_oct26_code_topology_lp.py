"""Optimize a fixed chronological/cover topology; certify only a rational primal.

SciPy floats guide candidate selection. No numerical optimality statement:
exactly reconstructed positions receive exact parent prices and a fresh full
circle cover certificate checked by the independent CC verifier.
"""
from fractions import Fraction as F
from math import floor
from bisect import bisect_right
import json
import argparse
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
from scipy.linalg import qr
import sympy as sp
from scratch_root_oct26_circular_code_certificate import check
from scratch_root_oct26_circular_code_certificate import build
from scratch_root_oct26_rational_staircase import Profile


def exact_cover_height(xs,prices,cover):
    best={F(0):F(0)}
    for U in cover:
        center=sum((xs[j] for j in U),F(0))%1
        fee=sum((prices[j] for j in U),F(0))
        best[center]=min(best.get(center,fee),fee)
    centers=sorted(best)
    bases=[best[c]-c for c in centers]
    suffix=[F(10**10)]*(len(bases)+1)
    for i in range(len(bases)-1,-1,-1):
        suffix[i]=min(bases[i],suffix[i+1])
    C=F(0)
    prefix=bases[0]
    for i,left in enumerate(centers):
        prefix=min(prefix,bases[i])
        right=centers[i+1] if i+1<len(centers) else F(1)
        C=max(C,right+min(prefix,1+suffix[i+1]))
    return C


def certify_positions(code,positions):
    # Integer circle points have exactly zero true cost and may be deleted.
    mapping={}
    xs=[]
    prices=[]
    parents=[]
    for i,x in enumerate(positions):
        x%=1
        if not x:
            mapping[i]=None
            continue
        pair=[[mapping[j] for j in U if mapping[j] is not None] for U in code['parents'][i]]
        price=max((sum((prices[j] for j in U),F(0))+
                   (k*x-sum((xs[j] for j in U),F(0)))%1)/k
                  for k,U in zip((2,3),pair))
        assert price>0
        mapping[i]=len(xs)
        xs.append(x)
        prices.append(price)
        parents.append(pair)
    cover=[]
    for U in [[]]+code['cover']:
        V=[mapping[j] for j in U if mapping[j] is not None]
        if V not in cover:
            cover.append(V)
    C=exact_cover_height(xs,prices,cover)
    # Discard arcs with price>C; they cannot aid the proved union.
    cover=[U for U in cover if sum((prices[j] for j in U),F(0))<=C]
    cert=dict(points=list(map(str,xs)),costs=list(map(str,prices)),parents=parents,
              cover=cover,C=str(C))
    check(cert)
    return cert


def optimize(code):
    check(code)
    xs=list(map(F,code['points']))
    prices=list(map(F,code['costs']))
    hs=[x-a for x,a in zip(xs,prices)]
    n=len(xs)
    constraints=[]
    rhs=[]

    def row(terms,b):
        d={}
        for j,v in terms:
            d[j]=d.get(j,0)+v
        constraints.append(d)
        rhs.append(float(b))

    for i in range(n):
        row([(n+i,1),(i,-1)],0)
        for k,U in zip((2,3),code['parents'][i]):
            winding=floor(k*xs[i]-sum((xs[j] for j in U),F(0)))
            row([(n+i,k)]+[(n+j,-1) for j in U],winding)
            row([(i,k)]+[(j,-1) for j in U],winding+1)
            row([(i,-k)]+[(j,1) for j in U],-winding)
    centers={}
    for U in [[]]+code['cover']:
        s=sum((xs[j] for j in U),F(0))
        center=s%1
        fee=sum((prices[j] for j in U),F(0))
        if center not in centers or fee<centers[center][0]:
            centers[center]=(fee,U,floor(s))
    ordered=[centers[c] for c in sorted(centers)]
    for pos,(_,U,wu) in enumerate(ordered):
        row([(j,1) for j in U],wu+1)
        row([(j,-1) for j in U],-wu)
        _,V,wv=ordered[(pos+1)%len(ordered)]
        wrap=int(pos+1==len(ordered))
        # 0 <= center(V)+wrap-center(U).
        row([(j,1) for j in U]+[(j,-1) for j in V],wu-wv+wrap)
        # price(U)+center(V)+wrap-center(U) <= C.
        row([(j,1) for j in V]+[(n+j,-1) for j in U]+[(2*n,-1)],wv-wu-wrap)
    matrix=lil_matrix((len(rhs),2*n+1),dtype=float)
    for i,r in enumerate(constraints):
        for j,v in r.items():
            matrix[i,j]=v
    matrix=matrix.tocsr()
    original_exact=xs+hs+[F(code['C'])]
    original=np.array(list(map(float,original_exact)))
    # A topology whose every consecutive arc does not cover its next center
    # is outside this particular LP, rather than silently assumed feasible.
    assert np.max(matrix@original-np.array(rhs))<1e-7
    assert all(sum((v*original_exact[j] for j,v in terms.items()),F(0))<=int(b)
               for terms,b in zip(constraints,rhs))
    objective=np.zeros(2*n+1)
    objective[-1]=1
    result=linprog(objective,A_ub=matrix,b_ub=np.array(rhs),bounds=[(0,1)]*(2*n+1),
                   method='highs')
    if not result.success:
        return dict(status='UNKNOWN',message=result.message)
    # Independent rounding can cross a zero parent residual and cost nearly1.
    # Reconstruct a full rational vertex instead; verify ALL inequalities.
    variables=2*n+1
    active=[]
    for terms,b in zip(constraints,rhs):
        value=sum(v*result.x[j] for j,v in terms.items())
        if abs(value-b)<=1e-8:
            active.append(([terms.get(j,0) for j in range(variables)],int(b)))
    for j,v in enumerate(result.x):
        if min(abs(v),abs(v-1))<=1e-8:
            active.append(([int(i==j) for i in range(variables)],int(v>0.5)))
    assert len(active)>=variables
    _,upper,pivots=qr(np.array([r for r,b in active],dtype=float).T,pivoting=True,mode='economic')
    if min(abs(upper[i,i]) for i in range(variables))<1e-10:
        return dict(status='UNKNOWN',message='numerical active rows do not identify a full vertex')
    chosen=[active[j] for j in pivots[:variables]]
    exact=sp.Matrix([r for r,b in chosen]).inv()*sp.Matrix([b for r,b in chosen])
    exact=[F(int(v.p),int(v.q)) for v in exact]
    if not (all(0<=v<=1 for v in exact) and
            all(sum((v*exact[j] for j,v in terms.items()),F(0))<=int(b)
                for terms,b in zip(constraints,rhs))):
        return dict(status='UNKNOWN',message='reconstructed rational vertex violates a constraint')
    positions=exact[:n]
    cert=certify_positions(code,positions)
    return dict(status='EXACT_PRIMAL_ONLY',certificate=cert,old_C=code['C'],
                exact_C=cert['C'],exact_vertex_objective=str(exact[-1]),
                numerical_objective=float(result.fun),
                numerical_max_residual=float(np.max(matrix@result.x-np.array(rhs))),
                scope='exact feasible rational code, no exact LP/global optimality claim')


def tighten(code):
    """Recompute true chronological parent prices and witnesses, never reuse maxima."""
    check(code)
    profile=Profile()
    rows=[]
    for point in code['points']:
        x=F(point)
        h=min(profile.value(2*x)/2,profile.value(3*x)/3)
        if h<=profile.value(x):
            continue
        profile=profile.acquire(x,h)
        C,mass=profile.stats()
        rows.append(dict(x=str(x),h=str(h),gap_scale=str(x-h),
                         conductor_scale=str(C),genus_scale=str(mass)))
    result=build(rows)
    assert F(result['C'])<=F(code['C'])
    return result


def iterate(code,rounds=5):
    history=[]
    current=code
    for index in range(rounds):
        old=F(current['C'])
        lp=optimize(current)
        if lp['status']!='EXACT_PRIMAL_ONLY':
            return dict(status='UNKNOWN',history=history,certificate=current,reason=lp)
        assert F(lp['certificate']['C'])<=old
        current=tighten(lp['certificate'])
        row=dict(round=index+1,old_C=str(old),lp_C=lp['exact_C'],new_C=current['C'],
                 actions=len(current['points']),cover_subsets=len(current['cover']),
                 max_parent_cardinality={str(k):max(len(U) for pair in current['parents']
                       for kk,U in zip((2,3),pair) if kk==k) for k in (2,3)})
        history.append(row)
        print(json.dumps(row),flush=True)
        if F(current['C'])==old:
            break
    return dict(status='EXACT_PRIMAL_ONLY',history=history,certificate=current,
                scope='finite alternating topology/price search, no optimality or asymptotic bound')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('input')
    p.add_argument('output')
    args=p.parse_args()
    code=json.load(open(args.input,encoding='utf-8'))
    result=optimize(code)
    with open(args.output,'w',encoding='utf-8') as f:
        json.dump(result,f,indent=2)
    print(json.dumps({k:v for k,v in result.items() if k!='certificate'}))
