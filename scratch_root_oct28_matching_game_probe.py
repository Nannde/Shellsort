"""Finite complete-word game probe. Numerical discovery is not a proof.

All cost matrix entries are literal runner inversion counts. Saved rational
certificates are independently audited by the companion verifier.
"""
from itertools import permutations
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
from scipy.optimize import linprog


def ready_words(n):
    def visit(word,left):
        if not left:
            yield word;return
        for g in sorted(left):
            if g==1 and len(left)>1:continue
            if all(k*g not in left for k in [2,3]):
                yield from visit(word+[g],left-{g})
    return list(visit([],set(range(1,n))))


def matrix(n):
    inputs=np.array(list(permutations(range(n))),dtype=np.int16)
    words=ready_words(n);result=np.zeros((len(inputs),len(words)),dtype=np.int16)
    for t,word in enumerate(words):
        a=inputs.copy();cost=np.zeros(len(a),dtype=np.int16)
        for g in word:
            for i in range(n):
                for j in range(i+g,n,g):cost+=a[:,i]>a[:,j]
            for r in range(g):a[:,r::g]=np.sort(a[:,r::g],axis=1)
        assert np.all(a==np.arange(n))
        result[:,t]=cost
    return inputs,words,result


def solve(n):
    inputs,words,M=matrix(n)
    # Remove duplicate payoff rows only, preserving a real original witness.
    U,indices=np.unique(M,axis=0,return_index=True)
    objective=np.zeros(len(words)+1);objective[-1]=1
    lp=linprog(objective,A_ub=np.column_stack([U,-np.ones(len(U))]),
               b_ub=np.zeros(len(U)),A_eq=[np.r_[np.ones(len(words)),0]],
               b_eq=[1],bounds=[(0,None)]*(len(words)+1),method='highs')
    assert lp.success
    weights=[F(float(x)).limit_denominator(1000000) for x in lp.x[:-1]]
    dual=[F(float(-x)).limit_denominator(1000000) for x in lp.ineqlin.marginals]
    assert sum(weights)==sum(dual)==1
    value=F(float(lp.fun)).limit_denominator(1000000)
    # Exact integer arithmetic after clearing rational denominators in verifier.
    data=dict(n=n,words=words,inputs=len(inputs),distinct_cost_rows=len(U),
              deterministic_value=int(M.max(axis=0).min()),randomized_value=str(value),
              primal=[dict(word=words[j],weight=str(p)) for j,p in enumerate(weights) if p],
              dual=[dict(input=list(map(int,inputs[indices[i]])),weight=str(p))
                    for i,p in enumerate(dual) if p])
    return data


if __name__=='__main__':
    rows=[]
    for n in range(4,9):
        row=solve(n);rows.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ['words','primal','dual']}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(status='DISCOVERY_ONLY',rows=rows),indent=2)+'\n')
