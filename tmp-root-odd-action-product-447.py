"""UNREGISTERED exact-checked candidate: quadratic + linear-odd * actual action.

No all-H conclusion. Float solver only proposes candidates. Exact
primal/dual rechecks required; synthetic moments are certificate lower,
never a same-input source. Writes only this unregistered lab.
"""
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations
from math import factorial
from pathlib import Path
import json,sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.optimize import linprog


def solve(H,fixed_weights=None):
    N=2*H;half=(1<<H)-1;scale=factorial(H);full=(1<<N)-1
    @lru_cache(None)
    def action(B):
        L=B&half;R=B>>H;total=count=0
        for d in range(H):
            S=(~L)&(R>>d)&((1<<(H-d))-1)
            if S:
                total+=S.bit_count()*scale+action(B^S^(S<<(H+d)));count+=1
        assert not count or total%count==0
        return total//count if count else 0
    @lru_cache(None)
    def plus(B,z):
        U=B|1<<z;L=B&half;R=B>>H;UL=U&half;UR=U>>H;total=count=0
        for d in range(H):
            sites=(1<<(H-d))-1;S=(~L)&(R>>d)&sites;T=(~UL)&(UR>>d)&sites
            if not(S|T):continue
            lo=B^S^(S<<(H+d));up=U^T^(T<<(H+d));marker=lo^up
            assert marker and not(marker&(marker-1))
            total+=(S&~T).bit_count()*scale+plus(lo,marker.bit_length()-1);count+=1
        assert not count or total%count==0
        return total//count if count else 0
    A=[action(B) for B in range(1<<N)]
    pairs=list(combinations(range(N),2));pairidx={p:1+N+k for k,p in enumerate(pairs)}
    start=1+N+len(pairs);cols=start+H;rr=[];cc=[];dd=[];rhs=[];edges=[]
    for B in range(1<<N):
        for z in range(N):
            if B>>z&1:continue
            nxt=B|1<<z;delta=A[nxt]-A[B];r2=2*plus(B,z)+delta
            row=len(rhs);rr.extend((row,row));cc.extend((0,1+z));dd.extend((-1,-1))
            for i in range(N):
                if B>>i&1:rr.append(row);cc.append(pairidx[tuple(sorted((i,z)))]);dd.append(-1)
            features=[]
            for s in range(H):
                l=int(B>>s&1)+int(B>>(N-1-s)&1)-1
                d=l*delta+(A[nxt] if z in (s,N-1-s) else 0)
                features.append(d)
                if d:rr.append(row);cc.append(start+s);dd.append(-d/scale)
            rhs.append(-r2/(2*scale));edges.append((B,z,r2,features))
    matrix=coo_matrix((dd,(rr,cc)),shape=(len(rhs),cols)).tocsr()
    end=np.zeros((1,cols));end[0,1:start]=1;objective=np.zeros(cols);objective[0]=1
    bounds=[(None,None)]*cols
    if fixed_weights is not None:
        assert len(fixed_weights)==H
        for s,v in enumerate(fixed_weights):bounds[start+s]=(float(v),float(v))
    lp=linprog(objective,A_ub=matrix,b_ub=rhs,A_eq=end,b_eq=[0],bounds=bounds,method='highs')
    if not lp.success:return dict(H=H,status='UNKNOWN',reason='LP incomplete')
    p=[F(float(v)).limit_denominator(10000000) for v in lp.x]
    dual=[F(float(-v)).limit_denominator(10000000) for v in lp.ineqlin.marginals]
    exact=all(w>=0 for w in dual) and sum(dual,F(0))==1 and sum(p[1:start],F(0))==0
    moments=[F(0)]*(cols-1);dv=F(0)
    for (B,z,r2,features),w in zip(edges,dual):
        q=p[0]+p[1+z]+sum((p[pairidx[tuple(sorted((i,z)))]] for i in range(N) if B>>i&1),F(0))
        q+=sum((p[start+s]*F(d,scale) for s,d in enumerate(features)),F(0))
        exact &= q>=F(r2,2*scale)
        if w:
            moments[z]+=w
            for i in range(N):
                if B>>i&1:moments[pairidx[tuple(sorted((i,z)))]-1]+=w
            for s,d in enumerate(features):moments[start+s-1]+=w*F(d,scale)
            dv+=w*F(r2,2*scale)
    if fixed_weights is None:
        exact &= all(v==F(1,N) for v in moments[:start-1]) and all(v==0 for v in moments[start-1:]) and dv==p[0]
    else:
        # Fixed-weight probes only claim exact feasible PRIMAL upper.
        # These free-variable dual moments are not a restricted-class dual.
        exact &= all(v==F(1,N) for v in moments[:start-1])
    return dict(H=H,status='exact' if exact else 'UNKNOWN',candidatePrice=str(p[0]),
                candidateBudget=str(N*p[0]),candidateDualValue=str(dv),
                actionProductCoefficients=list(map(str,p[start:])),
                coefficients=list(map(str,p)),pairs=pairs,edges=len(edges),
                dualRows=[dict(lowMask=B,marker=z,centeredFee=str(F(r2,2*scale)),weight=str(w))
                          for (B,z,r2,features),w in zip(edges,dual) if w],
                scope='Exact feasible primal only with fixed weights' if fixed_weights is not None else 'Bounded quadratic + genuine odd linear-times-binary-action certificate class only')


if __name__=='__main__':
    rows=[]
    for H in map(int,sys.argv[1:] or (2,3,4,5,6)):
        row=solve(H);rows.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ('coefficients','pairs','dualRows')},ensure_ascii=False),flush=True)
        Path('tmp-root-odd-action-product-447-lab.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
