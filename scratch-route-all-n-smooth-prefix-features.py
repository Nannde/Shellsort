"""Forward fit of same-trajectory convex-window potentials.

Existing rotation quotient is reused read-only. Exact integer potential
verification follows the floating LP; no growing-q fee is inferred.
"""
import importlib.util
import json
from fractions import Fraction
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('smooth_dual',HERE/'scratch-route-all-n-smooth-prefix-dual.py')
D=importlib.util.module_from_spec(spec);spec.loader.exec_module(D)


def moment(a):
    q=len(a);tau=sum(a)
    return sum(r*v+q*v*(v-1)//2 for r,v in enumerate(a))-tau*(tau-1)//2


def fields(a,word):
    q=len(a);lengths=[];L=1
    while L<q:lengths.append(L);L*=2
    thresholds=[];K=1
    while K<=q+1:thresholds.append(K);K*=2
    names=[];values=[];history=[];chip_history=[]
    for t in range(len(word)+1):
        history.append(tuple(a))
        names.append(('moment',t));values.append(moment(a))
        z=(2+a[-1]-a[0],)+tuple(1+a[r-1]-a[r] for r in range(1,q))
        chip_history.append(z)
        assert min(z)>=0 and sum(z)==q+1
        for L in lengths:
            loads=[sum(z[(r-j)%q] for j in range(L)) for r in range(q)]
            names.append(('window_quadratic',t,L));values.append(sum(x*(x-1)//2 for x in loads))
            for K in thresholds:
                names.append(('window_excess',t,L,K));values.append(sum(max(0,x-K) for x in loads))
        if t<len(word):
            g=word[t];d,s=divmod(g,q)
            e=tuple(a[r]-a[(r-s)%q]-d-(r<s) for r in range(q))
            u=tuple(max(0,x) for x in e)
            names.append(('pass_binary_swaps',t));values.append(sum(u))
            a=tuple(a[r]-u[r]+u[(r+s)%q] for r in range(q))
    for t in range(len(history)):
        beta=tuple(r+q*x for r,x in enumerate(history[t]));low=min(beta);high=max(beta)
        names.append(('boundary_span',t));values.append(high-low)
        names.append(('min_boundary_credit',t));values.append(sum(x-low for x in beta))
        names.append(('max_boundary_credit',t));values.append(sum(high-x for x in beta))
        for v in range(t+1,len(history)):
            delta=[x-y for x,y in zip(history[t],history[v])]
            names.append(('row_cross_l1',t,v));values.append(sum(abs(x) for x in delta))
            names.append(('row_cross_l2',t,v));values.append(sum(x*x for x in delta))
            top=[max(h[r] for h in history[t:v+1]) for r in range(q)]
            bot=[min(h[r] for h in history[t:v+1]) for r in range(q)]
            names.append(('trajectory_top',t,v));values.append(sum(top)-sum(history[t]))
            names.append(('trajectory_bottom',t,v));values.append(sum(history[t])-sum(bot))
            for L in lengths:
                loads=[sum(chip_history[t][(r-j)%q]-chip_history[v][(r-j)%q] for j in range(L)) for r in range(q)]
                names.append(('cross_window_l1',t,v,L));values.append(sum(abs(x) for x in loads))
                names.append(('cross_window_l2',t,v,L));values.append(sum(x*x for x in loads))
    return tuple(names),values


def run(q):
    word=D.word_for(q);base=D._module.direct_quotient((q,q+1),(),max_states=100000,max_edges=1000000,max_work=None)
    assert base['status']=='exact'
    states=base['states'];edges=[(u,v,r,D.fast_trace(states[u],r,word)) for u,v,r,w in base['edges']]
    names,_=fields(states[0],word);V=len(states)
    F=np.array([fields(a,word)[1] for a in states],dtype=np.int64)
    # Constant columns are irrelevant; this also removes duplicate columns.
    keep=[];seen=set()
    for j in range(F.shape[1]):
        col=F[:,j]-F[0,j];key=col.tobytes()
        if np.any(col) and key not in seen:keep.append(j);seen.add(key)
    F=F[:,keep];names=[names[j] for j in keep]
    U=np.array([u for u,v,r,w in edges]);T=np.array([v for u,v,r,w in edges]);W=np.array([w for u,v,r,w in edges])
    A=np.empty((len(edges),len(names)+1));A[:,0]=-1;A[:,1:]=F[U]-F[T]
    objective=np.zeros(len(names)+1);objective[0]=1
    print(dict(q=q,states=V,edges=len(edges),features=len(names),passes=len(word),phase='feature LP'),flush=True)
    sol=linprog(objective,A_ub=A,b_ub=-W,bounds=[(0,None)]+[(None,None)]*len(names),
                method='highs',options=dict(time_limit=120.))
    if not sol.success:return dict(q=q,status='UNKNOWN',reason=sol.message)
    scale=1000000;coeff=np.rint(sol.x[1:]*scale).astype(np.int64)
    H=F@coeff;H=H-H[0]
    price=int(np.max(scale*W+H[U]-H[T]));rho=Fraction(price,scale)
    assert all(scale*w<=price+int(H[v])-int(H[u]) for u,v,r,w in edges)
    nonzero=[dict(field=names[j],coefficient=str(Fraction(int(x),scale))) for j,x in enumerate(coeff) if x]
    result=dict(q=q,status='EXACT_ALL_N_FEATURE_DUAL',rho=str(rho),lp_price=float(sol.x[0]),
                states=V,edges=len(edges),features=len(names),nonzero_coefficients=nonzero,
                scope='Finite-q actual whole-prefix upper; no uniform asymptotic inference.')
    (HERE/f'scratch-route-all-n-smooth-prefix-features-q{q}.json').write_text(
        json.dumps(dict(result=result,potential=list(map(int,H))),indent=2)+'\n',encoding='utf-8')
    return result


if __name__=='__main__':
    for q in map(int,sys.argv[1:] or ('9',)):print(json.dumps(run(q)),flush=True)
