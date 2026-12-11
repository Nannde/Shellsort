"""Independent literal and Dijkstra checks, no old audit mains."""
from random import Random
from collections import Counter
from pathlib import Path
import json
from scratch_root_oct27_contracting_clock_selector import construct
from scratch_root_oct27_sparse_geometric_root_cover import apery
from verify_root_oct27_variable_base_acquisition import held,insertion


def main():
    rng=Random(271044);counts=Counter();cases=[]
    for h in range(3,9):
        H=1<<h
        for menu in (tuple(range(3,h+1)),(3,),(h,)):
            pg=construct(h,menu)
            w=apery(H,[H,H+1]+pg['word'])
            assert max(w)-H+1==pg['conductor'];counts['independent_apery']+=1
            for n in (H+3,3*H+1,H*H+3):
                for mode in ('random','reverse'):
                    x=list(range(n))
                    if mode=='reverse':x.reverse()
                    else:rng.shuffle(x)
                    counts['entry_total_separate']+=sum(sum(insertion(x,g)) for g in (H,H+1))
                    cost=[0,0,0]
                    for row in pg['rows']:
                        for g in row['word']:
                            assert held(x,2*g) and held(x,3*g)
                            counts['true_parents']+=2
                            f=insertion(x,g);assert f[0]<=n//2
                            cost=[a+b for a,b in zip(cost,f)];counts['actual_passes']+=1
                        assert row['M']==row['old_M']//row['B']
                        for v in range(h):
                            g=H*(row['M']+1)+row['c']*(1<<v)%H
                            assert held(x,g);counts['clock_table_premises']+=1
                    assert sum(cost)<=3*n*pg['passes']
                    assert all(held(x,g) for g in pg['near_table'])
                    assert 4*sum((i-v)**2 for i,v in enumerate(x))<=n*pg['four_gaussian_proxy']
                    assert max(abs(i-v) for i,v in enumerate(x))<=max(0,pg['conductor']-1)
                    for k,v in zip(('moves','comparisons','scans'),cost):counts[k]+=v
                    counts['ordinary_histories']+=1
            cases.append({'h':h,'menu':menu,'bases':pg['bases'],'passes':pg['passes']})
    out={'counts':dict(counts),'cases':cases,'scope':'All-size proof in CS; independent finite implementation checks, not an asymptotic fee proof.'}
    Path(__file__).with_name('scratch-root-oct27-contracting-clock-selector-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
