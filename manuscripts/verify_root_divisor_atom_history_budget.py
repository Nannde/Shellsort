from pathlib import Path
from random import Random
from fractions import Fraction as F
from itertools import product
import json
from scratch_root_divisor_atom_history_budget import atom_transport,actual_history
from scratch_root_multiperiod_energy_transport import atom_energies,energy
from scratch_root_periodic_odd_gap_annealing import sampled_word


def main():
    rng=Random(498);A={};growth=[]
    def add(key,n=1):A[key]=A.get(key,0)+n
    def checkplan(before,after,plan):
        for f in before:assert sum(m for (src,dst),m in plan.items() if src==f)==before[f]
        for e in after:assert sum(m for (src,dst),m in plan.items() if dst==e)==after[e]
        assert all(dst==0 or dst<=src for src,dst in plan)
    # Exhaustively all nonnegative small abstract tails: verifier is independent
    # of a particular actual history and exercises zero/death/splitting cases.
    levels=[1,2,4]
    states=[dict(zip(levels,x)) for x in product(range(4),repeat=3)]
    for before in states:
        for after in states:
            ordered=all(sum(after[f] for f in levels if f>=e)<=sum(before[f] for f in levels if f>=e)
                        for e in levels)
            if not ordered:continue
            checkplan(before,after,atom_transport(before,after))
            add('exhaustive_abstract_monotone_atom_transports')
    for k in [2,4,8,16,32]:
        for sample in range(24):
            pi=list(range(k));rng.shuffle(pi)
            z=[rng.randrange(-8,9) for _ in range(k-1)];z.append(-sum(z))
            v=tuple(pi[r]-r+k*z[r] for r in range(k))
            words=[tuple(rng.randrange(1,3*k) for _ in range(25))+(1,),
                   tuple(2**rng.randrange(k.bit_length())*rng.choice([1,3,5,7])
                         for _ in range(25))+(1,)]
            if sample<3:words.append(sampled_word(1024,k,498+k+sample)['word'])
            for word in words:
                for alpha in [1,2,3]:
                    data=actual_history(v,word,alpha)
                    assert all(x==0 for x in data['output'])
                    before=data['initial']
                    for row in data['rows']:
                        after={e:sum(m for (src,dst),m in row['plan'].items() if dst==e) for e in before}
                        checkplan(before,after,row['plan']);before=after
                        add('actual_complete_pass_monotone_transports')
                    assert before==data['final']
                    add('same_history_all_atom_regeneration_and_variation')
                    if alpha==1 and any(x>0 for x in data['production'].values()):
                        growth.append(dict(k=k,v=v,word=word,
                                           production={str(d):str(x) for d,x in data['production'].items()}))
    assert growth
    result=dict(status='passed',counts=A,lean_verified=False,
                witnessed_actual_positive_production_histories=len(growth),
                positive_production_example=growth[0],
                scope='actual full-word weighted moves/production; atoms may grow but every renewal is paid')
    Path('scratch-root-divisor-atom-history-budget-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({k:v for k,v in result.items() if k!='positive_production_example'},ensure_ascii=False))


if __name__=='__main__':main()
