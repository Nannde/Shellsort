"""Forward smooth-prefix joint graph probe; exact integer dual checks.

Read-only import of existing pure graph builder. New outputs only.
LP is a candidate generator. Only integer all-edge tests certify prices.
"""
from collections import deque
from fractions import Fraction
from math import ceil
from pathlib import Path
import json
import sys
import time
import importlib.util
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_array
from scratch_root_rank_block_cycle_envelope import graph_at_modulus

HERE=Path(__file__).resolve().parent
_spec=importlib.util.spec_from_file_location('existing_direct_quotient',HERE/'scratch-route-word-selection-direct-quotient.py')
_module=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(_module)


def word_for(q):
    out=[];c=q*(q-1);p2=1
    while p2<c:
        g=p2
        while g<c:
            if g>=q and g//q<g%q:out.append(g)
            g*=3
        p2*=2
    return tuple(sorted(out,reverse=True))


def fast_trace(state,residue,word):
    a=tuple(state);q=len(a);r=residue;fee=0
    for g in word:
        t,s=divmod(g,q)
        e=tuple(a[v]-a[(v-s)%q]-t-(v<s) for v in range(q))
        u=tuple(max(0,x) for x in e)
        left=int(e[r]>=0);right=int(e[(r+s)%q]>0)
        assert left+right<=1
        fee+=left;r=(r-s*left+s*right)%q
        a=tuple(a[v]-u[v]+u[(v+s)%q] for v in range(q))
    return fee


def prove_dual(edges,V,rho,potential,max_rounds=1000):
    den,num=rho.denominator,rho.numerator
    H=[round(float(x)*den) for x in potential]
    H0=H[0];H=[x-H0 for x in H]
    for iteration in range(max_rounds):
        change=0
        for u,v,r,w in edges:
            z=H[u]+den*w-num
            if H[v]<z:H[v]=z;change+=1
        if not change:
            assert all(den*w<=num+H[v]-H[u] for u,v,r,w in edges)
            return H,iteration
    return None,max_rounds


def tight_cycle(edges,V,rho,H):
    den,num=rho.denominator,rho.numerator;adj=[[] for _ in range(V)]
    for i,(u,v,r,w) in enumerate(edges):
        if den*w==num+H[v]-H[u]:adj[u].append((v,i))
    color=bytearray(V);parent=[None]*V
    for root in range(V):
        if color[root]:continue
        color[root]=1;stack=[(root,0)]
        while stack:
            u,j=stack[-1]
            if j==len(adj[u]):color[u]=2;stack.pop();continue
            stack[-1]=(u,j+1);v,i=adj[u][j]
            if color[v]==1:
                cycle=[i];z=u
                while z!=v:
                    zz,ei=parent[z];cycle.append(ei);z=zz
                cycle.reverse()
                assert Fraction(sum(edges[k][3] for k in cycle),len(cycle))==rho
                return cycle
            if color[v]==0:color[v]=1;parent[v]=(u,i);stack.append((v,0))
    return None


def run(q,quotient=True):
    start=time.monotonic();word=word_for(q)
    if quotient:
        base=_module.direct_quotient((q,q+1),(),max_states=250000,max_edges=2000000,max_work=None)
    else:
        base=graph_at_modulus((q,q+1),(),max_modulus=16,max_states=200000,
                              max_work=None,max_window=10000)
    if base['status']!='exact':return dict(q=q,status='UNKNOWN',reason=base.get('reason'))
    states=base['states'];V=len(states)
    edges=[(u,v,r,fast_trace(states[u],r,word)) for u,v,r,w in base['edges']]
    print(dict(q=q,states=V,edges=len(edges),passes=len(word),phase='LP'),flush=True)
    rows=[];cols=[];data=[];rhs=[]
    for i,(u,v,r,w) in enumerate(edges):
        rows.extend((i,i,i));cols.extend((0,u+1,v+1));data.extend((-1.,1.,-1.));rhs.append(-w)
    A=coo_array((np.array(data),(np.array(rows,dtype=np.int32),np.array(cols,dtype=np.int32))),
                shape=(len(edges),V+1)).tocsc()
    objective=np.zeros(V+1);objective[0]=1
    bounds=[(0,None),(0,0)]+[(None,None)]*(V-1)
    sol=linprog(objective,A_ub=A,b_ub=np.array(rhs),bounds=bounds,method='highs',
                options=dict(time_limit=120.,dual_feasibility_tolerance=1e-8,
                             primal_feasibility_tolerance=1e-8))
    if not sol.success:return dict(q=q,status='UNKNOWN',reason=sol.message)
    approx=float(sol.x[0]);rho=Fraction(approx).limit_denominator(100000)
    H,rounds=prove_dual(edges,V,rho,sol.x[1:])
    if H is None:
        rho=Fraction(ceil(approx*1000000+1),1000000)
        H,rounds=prove_dual(edges,V,rho,sol.x[1:])
    if H is None:return dict(q=q,status='UNKNOWN',reason='candidate dual did not pass exact verification')
    cycle=tight_cycle(edges,V,rho,H)
    result=dict(q=q,quotient=quotient,status='EXACT_INTRINSIC' if cycle else 'EXACT_ALL_N_UPPER',
                word=word,states=V,edges=len(edges),rho=str(rho),
                cycle_length=None if cycle is None else len(cycle),
                cycle_fee=None if cycle is None else sum(edges[k][3] for k in cycle),
                max_marker=max(w for u,v,r,w in edges),dual_span=max(H)-min(H),
                repair_rounds=rounds,seconds=round(time.monotonic()-start,3),
                scope='Entire actual smooth prefix on original retained rank graph; no growing-q extrapolation.')
    (HERE/f'scratch-route-all-n-smooth-prefix-dual-q{q}.json').write_text(
        json.dumps(dict(result=result,potential=H,critical_cycle=cycle),indent=2)+'\n',encoding='utf-8')
    return result


if __name__=='__main__':
    for q in map(int,sys.argv[1:] or ('5','6','7','8','9')):print(json.dumps(run(q)),flush=True)
