"""LP over genuine checkpoint laws, leaving only inter-time coupling relaxed.

Each state is an actual permutation sorted at the real retained gaps, so all
matching/odd-set/global-position facets automatically hold at each time.
Preserves rankwise chain membership marginals and all fixed-lag rank tails.
Not a real input ensemble unless full transition coupling is enforced.
"""
from pathlib import Path
from fractions import Fraction
import itertools
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix


def insertion(x,q):
    y=list(x);W=C=0
    for i in range(q,len(y)):
        value,j=y[i],i
        while j>=q:
            C+=1
            if y[j-q]<=value:break
            y[j]=y[j-q];j-=q;W+=1
        y[j]=value
    return tuple(y),W,C


def tail(x,L,u,v):
    return sum(x[i]>=v and x[i+L]<u for i in range(max(0,len(x)-L)))


def solve(n,Q,korder=1,objective='W'):
    allstates=list(itertools.permutations(range(n)))
    groups=[];retained=[]
    for j in range(len(Q)+1):
        groups.append([x for x in allstates if all(x[i]<x[i+g] for g in retained for i in range(n-g))])
        if j<len(Q):retained.append(Q[j])
    offsets=[0]
    for g in groups:offsets.append(offsets[-1]+len(g))
    costs={}
    for q in Q:
        for x in allstates:costs[q,x]=insertion(x,q)[1 if objective=='W' else 2]
    c=np.zeros(offsets[-1]);eq=[];ub=[]
    for j,group in enumerate(groups):
        eq.append(({offsets[j]+i:1 for i in range(len(group))},1))
    # Complete chain-residue joint laws for up to korder labeled ranks.
    for j,q in enumerate(Q):
        positions={x:[x.index(a) for a in range(n)] for x in groups[j]+groups[j+1]}
        for size in range(1,min(n,korder)+1):
            for selected in itertools.combinations(range(n),size):
                patterns=set(tuple(positions[x][a]%q for a in selected) for x in positions)
                for pattern in patterns:
                    row={}
                    for index,sign in [(j,1),(j+1,-1)]:
                        for i,x in enumerate(groups[index]):
                            if tuple(positions[x][a]%q for a in selected)==pattern:
                                row[offsets[index]+i]=sign
                    eq.append((row,0))
        for L in range(1,n):
            for u in range(1,n):
                for v in range(u,n):
                    row={}
                    for index,sign in [(j,-1),(j+1,1)]:
                        for i,x in enumerate(groups[index]):
                            z=tail(x,L,u,v)
                            if z:row[offsets[index]+i]=sign*z
                    if row:ub.append((row,0))
        for i,x in enumerate(groups[j]):c[offsets[j]+i]=-costs[q,x]
    def matrix(rows):
        A=lil_matrix((len(rows),offsets[-1]),dtype=float)
        b=[]
        for r,(values,rhs) in enumerate(rows):
            for col,value in values.items():A[r,col]=value
            b.append(rhs)
        return A.tocsr(),np.array(b,dtype=float)
    Ae,be=matrix(eq);Au,bu=matrix(ub)
    answer=linprog(c,A_ub=Au,b_ub=bu,A_eq=Ae,b_eq=be,bounds=(0,None),method='highs')
    assert answer.success,answer.message
    exact=[]
    for original in allstates:
        x=original;total=0
        for q in Q:
            y,W,C=insertion(x,q);total+=W if objective=='W' else C;x=y
        exact.append(total)
    maxcost=max(exact)
    weights=[Fraction(float(v)).limit_denominator(1000000) for v in answer.x]
    exactfeasible=all(sum(weights[i]*a for i,a in row.items())==rhs for row,rhs in eq)
    exactfeasible &= all(sum(weights[i]*a for i,a in row.items())<=rhs for row,rhs in ub)
    rationalcost=-sum(weights[i]*int(value) for i,value in enumerate(c))
    laws=[]
    if exactfeasible:
        for j,group in enumerate(groups):
            laws.append([dict(permutation=x,weight=str(weights[offsets[j]+i]))
                         for i,x in enumerate(group) if weights[offsets[j]+i]])
    return dict(n=n,word=Q,order=korder,objective=objective,trueWorst=maxcost,
                relaxedDiagnostic=-answer.fun,exactFeasible=bool(exactfeasible),
                rationalCost=str(rationalcost),laws=laws,
                variableCount=offsets[-1],equalityCount=len(eq),inequalityCount=len(ub))


def main():
    rows=[]
    for n,Q in [(4,[2,1]),(4,[3,2,1]),(5,[3,2,1]),(5,[4,2,1]),
                 (6,[4,3,1]),(6,[3,2,1]),(6,[5,3,2,1])]:
        row=solve(n,Q)
        rows.append(row)
        print(json.dumps({k:v for k,v in row.items() if k!='laws'}),flush=True)
        if row['exactFeasible'] and Fraction(row['rationalCost'])>row['trueWorst']:
            second=solve(n,Q,2);rows.append(second)
            print(json.dumps({k:v for k,v in second.items() if k!='laws'}),flush=True)
    Path('scratch-root-coherent-checkpoint-mixture-search.json').write_text(
        json.dumps(dict(rows=rows,scope='Genuine state mixtures with limited inter-time membership coupling; exact feasibility rechecked.'),indent=2),encoding='utf-8')


if __name__=='__main__':main()
