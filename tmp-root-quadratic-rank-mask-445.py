"""UNREGISTERED discovery: quadratic rank-mask price, exact marginal table.

Only a fully checked rational primal/dual is a certificate. LP status
and synthetic edge ensembles are not actual-input cost witnesses.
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


def solve(H):
    N=2*H;mask=(1<<H)-1;scale=factorial(H)
    @lru_cache(None)
    def fee(low,z):
        upper=low|(1<<z);L=low&mask;R=low>>H;UL=upper&mask;UR=upper>>H
        total=active=0
        for d in range(H):
            sites=(1<<(H-d))-1;S=(~L)&(R>>d)&sites;T=(~UL)&(UR>>d)&sites
            if not(S|T):continue
            lo=low^S^(S<<(H+d));up=upper^T^(T<<(H+d));mark=lo^up
            assert mark and not(mark&(mark-1)) and not(lo&~up)
            total+=(S&~T).bit_count()*scale+fee(lo,mark.bit_length()-1);active+=1
        assert not active or total%active==0
        return total//active if active else 0
    pairs=list(combinations(range(N),2));pairidx={p:1+N+k for k,p in enumerate(pairs)}
    rr=[];cc=[];dd=[];rhs=[];edges=[]
    for low in range(1<<N):
        for z in range(N):
            if low>>z&1:continue
            row=len(rhs);value=fee(low,z);edges.append((low,z,value))
            rr.extend((row,row));cc.extend((0,1+z));dd.extend((-1,-1))
            for i in range(N):
                if low>>i&1:rr.append(row);cc.append(pairidx[tuple(sorted((i,z)))]);dd.append(-1)
            rhs.append(-value/scale)
    A=coo_matrix((dd,(rr,cc)),shape=(len(rhs),1+N+len(pairs))).tocsr()
    end=np.ones((1,A.shape[1]));end[0,0]=0;obj=np.zeros(A.shape[1]);obj[0]=1
    result=linprog(obj,A_ub=A,b_ub=rhs,A_eq=end,b_eq=[0],bounds=[(0,None)]+[(None,None)]*(A.shape[1]-1),method='highs')
    if not result.success:return dict(H=H,status='UNKNOWN',reason='LP incomplete')
    primal=[F(float(v)).limit_denominator(10000000) for v in result.x]
    dual=[F(float(-v)).limit_denominator(10000000) for v in result.ineqlin.marginals]
    exact=not any(w<0 for w in dual) and sum(dual,F(0))==1 and sum(primal[1:],F(0))==0
    masses=[F(0)]*(N+len(pairs));dualvalue=F(0)
    for (low,z,value),w in zip(edges,dual):
        grad=primal[1+z]+sum((primal[pairidx[tuple(sorted((i,z)))]] for i in range(N) if low>>i&1),F(0))
        exact &= primal[0]+grad>=F(value,scale)
        if w:
            masses[z]+=w
            for i in range(N):
                if low>>i&1:masses[pairidx[tuple(sorted((i,z)))]-1]+=w
            dualvalue+=w*F(value,scale)
    exact &= all(v==F(1,N) for v in masses) and dualvalue==primal[0]
    # Uniform random tournament gives an independently moment-balanced
    # synthetic distribution: every LOW mask has weight1/(N*2^(N-1)).
    random_tournament=F(sum(v for _,_,v in edges),len(edges)*scale)
    out=dict(H=H,status='exact' if exact else 'UNKNOWN',candidatePrice=str(primal[0]),
             candidateDualValue=str(dualvalue),randomTournamentLower=str(random_tournament),
             edges=len(edges),memoStates=fee.cache_info().currsize,
             primal=list(map(str,primal)),pairs=pairs,
             dualRows=[dict(low=low,marker=z,scaledFee=v,weight=str(w)) for (low,z,v),w in zip(edges,dual) if w])
    if not exact:out['reason']='exact primal or dual reconstruction failed'
    return out


if __name__=='__main__':
    rows=[]
    for H in map(int,sys.argv[1:] or (2,3,4,5,6)):
        row=solve(H);rows.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ('primal','pairs','dualRows')},ensure_ascii=False),flush=True)
        Path('tmp-root-quadratic-rank-mask-445-lab.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
