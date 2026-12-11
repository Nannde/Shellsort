"""Exact rational finite-game certificate; no optimizer/probe imports.

Independent masked standard insertion counts actual successful shifts.
"""
from itertools import permutations
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json
import numpy as np


def actual_cost(originals,word):
    a=originals.copy();n=a.shape[1];cost=np.zeros(len(a),dtype=np.int64)
    rows=np.arange(len(a))
    for g in word:
        for i in range(g,n):
            keys=a[:,i].copy();positions=np.full(len(a),i,dtype=np.int16)
            active=positions>=g
            while np.any(active):
                selected=rows[active];j=positions[active]
                good=a[selected,j-g]>keys[selected]
                selected=selected[good];j=j[good]
                active[:]=False
                if not len(selected):break
                a[selected,j]=a[selected,j-g]
                positions[selected]-=g;cost[selected]+=1
                active[selected]=positions[selected]>=g
            a[rows,positions]=keys
    assert np.all(a==np.arange(n))
    return cost


def audit(row):
    n=row['n'];inputs=np.array(list(permutations(range(n))),dtype=np.int16)
    words=[w for w in permutations(range(1,n))
           if w[-1]==1 and all(k*g>=n or w.index(k*g)<w.index(g)
                  for g in range(1,n) for k in [2,3])]
    assert set(words)=={tuple(w) for w in row['words']}
    primal={tuple(x['word']):F(x['weight']) for x in row['primal']}
    dual={tuple(x['input']):F(x['weight']) for x in row['dual']}
    value=F(row['randomized_value'])
    assert all(x>=0 for x in list(primal.values())+list(dual.values()))
    assert sum(primal.values())==sum(dual.values())==1
    denominator=lcm(value.denominator,*[p.denominator for p in primal.values()],
                    *[p.denominator for p in dual.values()])
    numerators={w:int(p*denominator) for w,p in primal.items()}
    indices={tuple(x):i for i,x in enumerate(inputs)}
    dual_indices=np.array([indices[x] for x in dual],dtype=np.int64)
    dual_numerators=np.array([int(p*denominator) for p in dual.values()],dtype=np.int64)
    payoff=np.zeros(len(inputs),dtype=np.int64)
    best=10**9;winner=None;witnesses=[]
    for word in words:
        costs=actual_cost(inputs,word)
        assert int(costs[dual_indices]@dual_numerators)>=value*denominator
        if word in numerators:payoff+=numerators[word]*costs
        maximum=int(costs.max());arg=int(costs.argmax())
        witnesses.append(dict(word=list(word),worst_moves=maximum,
                              input=list(map(int,inputs[arg]))))
        if maximum<best:best=maximum;winner=word
    assert best==row['deterministic_value']
    assert int(payoff.max())==value*denominator
    return dict(n=n,status='EXACT_RATIONAL_CERTIFICATE',deterministic=best,
                randomized=str(value),deterministic_word=list(winner),
                all_word_witnesses=witnesses,words=len(words),inputs=len(inputs),
                primal_checks=len(inputs),dual_checks=len(words),denominator=denominator)


if __name__=='__main__':
    discovered=json.loads(Path('scratch_root_oct28_matching_game_probe.json').read_text())
    rows=[]
    for row in discovered['rows']:
        result=audit(row);rows.append(result)
        print(json.dumps({k:v for k,v in result.items() if k!='all_word_witnesses'}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(status='PASS',rows=rows),indent=2)+'\n')
