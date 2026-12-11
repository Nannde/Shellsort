"""Independent direct-action exhaustive check of a one-step optimizer."""
from pathlib import Path
import json
from scratch_root_oct28_fold_best_prepend import best_prepend,greedy


def direct_action(e,w):
    result=0
    for g in w:
        # Centered nearest multiple, with g odd: no integer tie.
        d=(abs(e)+(g-1)//2)//g
        residual=abs(abs(e)-d*g)
        result+=d;e=residual
    return result


def direct_first(w,K):
    e=0
    while direct_action(e,w)<=K:e+=1
    return e


if __name__=='__main__':
    cases=candidates=0
    for mask in range(1<<7):
        w=[g for g in range(15,1,-2) if mask>>((g-3)//2)&1]+[1]
        for K in range(9):
            b=direct_first(w,K);expected=(b,0)
            # Every q>=2b+1 fixes the old first bad point and cannot improve.
            for q in range(w[0]+2,2*b,2):
                value=direct_first([q]+w,K);candidates+=1
                if value>expected[0]:expected=(value,q)
            actual=best_prepend(w,K)
            assert (actual['best_first_bad'],actual['prepend'] or 0)==expected
            assert actual['candidates_evaluated']<=3*w[0]
            cases+=1
    huge=best_prepend([1],10**100)
    assert huge['candidates_evaluated']<=2
    local=[dict(K=K,**greedy(K,steps=10)) for K in range(1,7)]
    record=dict(status='PASS',exhaustive_word_budgets=cases,
                exhaustive_prepend_candidates=candidates,
                huge_budget=huge,local_diagnostics=local,
                scope='one prepend only; greedy global optimality not claimed')
    Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',cases=cases,candidates=candidates,
                         greedy=[dict(K=r['K'],word=r['word'],status=r['status'],
                                      radius=direct_first(r['word'],r['K'])-1) for r in local])))
