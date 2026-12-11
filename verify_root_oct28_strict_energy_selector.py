"""Independent numeric and exact coarea audit of offline greedy selection."""
from itertools import permutations
from pathlib import Path
from fractions import Fraction as F
import json
from scratch_root_oct28_strict_energy_selector import select_intervals,production_select,H


def pass_numeric(a,g):
    a=list(a);W=C=0
    for i in range(g,len(a)):
        x=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<=x:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=x
    return a,W,C,len(a)-g


def check(n,intervals):
    result=select_intervals(n,intervals)
    assert result['status']=='EXACT'
    originals=list(permutations(range(n)));current=[list(x) for x in originals]
    transitions=0
    for row in result['trace']:
        for g,numerator in row['candidate_scores']:
            total=0
            for x in current:
                out=pass_numeric(x,g)[0]
                total+=sum((i-v)**2 for i,v in enumerate(out));transitions+=1
            assert total==numerator
        chosen=row['chosen']
        assert [chosen,row['energy_numerator']]==min(row['candidate_scores'],key=lambda pair:(pair[1],pair[0]))
        current=[pass_numeric(x,chosen)[0] for x in current]
    W=C=B=0
    for x in originals:
        for g in result['word']:
            x,w,c,b=pass_numeric(x,g);W+=w;C+=c;B+=b
        assert x==list(range(n))
    result.update(numeric_candidate_transitions=transitions,
                  original_inputs=len(originals),exact_mean_total=str(F(W+C+B,len(originals))))
    return result


if __name__=='__main__':
    cases=[(4,[(2,4)]),(5,[(2,5)]),(6,[(4,6),(2,4)]),
           (7,[(4,7),(2,4)]),(8,[(4,8),(2,4)]),(8,[(5,8),(2,5)])]
    rows=[check(*case) for case in cases]
    assert production_select(1)['word']==[]
    assert production_select(100)['word']==[1]
    assert production_select(2*H+1)['status']=='UNKNOWN'
    assert select_intervals(8,[(4,8)],max_states=128)['status']=='UNKNOWN'
    assert select_intervals(8,[(4,8)],max_candidates=1)['status']=='UNKNOWN'
    record=dict(status='PASS',scope='exact offline selection identity, not toy asymptotics',rows=rows,
                production_resource_unknown=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',cases=len(rows),
                          numeric_candidate_transitions=sum(r['numeric_candidate_transitions'] for r in rows),
                          original_inputs=sum(r['original_inputs'] for r in rows),
                          chosen_words=[r['word'] for r in rows])))
