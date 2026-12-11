"""Read-only old-certificate audit and new near-bound rigidity deduction.

Does NOT rerun or rewrite frozen registered verifiers/audits.
"""
from pathlib import Path
import hashlib
import json
from itertools import combinations
from scratch_root_oct28_fold_move_optimizer import optimize
from verify_root_oct28_fold_move_optimizer import action,price


if __name__=='__main__':
    old=json.loads(Path('scratch-root-backward-quotient-capacity-five-audit.json').read_text())
    hashes=old['hashes']|old['frozen_dependency_hashes']
    for file,expected in hashes.items():
        assert hashlib.sha256(Path(file).read_bytes()).hexdigest()==expected
    rows=old['first_record_six']
    assert [r['j'] for r in rows]==list(range(6,123,2))
    assert all(r['complete'] for r in rows)
    assert max(r['max_deficit'] for r in rows if r['j']<122)==318
    assert rows[-1]['max_deficit']==321
    critical=old['normalized_critical_profiles']
    assert critical['complete'] and critical['unique_normal_profiles']==1
    assert critical['min_area']==405
    ternary=[action(e,[81,27,9,3,1]) for e in range(122)]
    assert sum(ternary)==405 and max(ternary)==5
    assert rows[-1]['profile'][:122]==ternary
    comparisons=0
    for m in range(3,10):
        fixed=[action(e,[3,1]) for e in range(min(4,m)+1)]
        best=None
        for mask in range(1<<(m-1)):
            word=[g for g in range(2*m-1,1,-2) if mask>>((g-3)//2)&1]+[1]
            # Normalization is required because fixed equality constraints
            # need not survive arbitrary move-domination. Compare same domain.
            if word[0]==2*m-1 or any(a-b==2 and b!=1 for a,b in zip(word,word[1:])):continue
            if any(action(e,word)!=v for e,v in enumerate(fixed)):continue
            val=price(m,word);best=val if best is None else min(best,val)
        result=optimize(m,fixed_prefix=fixed)
        if best is not None:
            assert result['status']=='EXACT_CONSTRAINED_MOVE_OPTIMUM'
            assert result['move_upper']==best;comparisons+=1
    # These are the two candidates at the true first unresolved size.
    assert 6*770-321==4299 and price(770,[729,243,81,27,9,3,1])==4300
    assert 6*771-321==4305 and price(771,[729,243,81,27,9,3,1])==4307
    result=dict(status='PASS',unchanged_frozen_hashes=len(hashes),
                completed_first_six_record_cases=len(rows),
                max_deficit_before_122=318,deficit_at_122=321,
                constrained_small_search_checks=comparisons,
                frontier_m770=dict(lower=4299,upper=4300,status='UNRESOLVED'),
                new_lemma='Within2 of 6m-321, a globally normalized candidate has ternary action on0..121',
                scope='reuses old exhaustive certificates; not a new capacity proof')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
