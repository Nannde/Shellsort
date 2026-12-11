"""Read-only replay of saved real RK words with new root-cover certificates."""
from pathlib import Path
import json
from random import Random
from scratch_root_oct27_sparse_geometric_root_cover import best_cover
from scratch_root_oct27_interleaved_geometric_acquisition import adjoin
from scratch_root_oct27_op_direct_key_trajectory import load


def main():
    data=json.loads(Path('scratch-agent-oct27-algebra-global-residue-minimized-kernel-probe.json').read_text())
    results=[];counts={'checkpoints':0,'literal_inputs':0,'actual_passes':0}
    op=load();rng=Random(271042)
    for record in data['results']:
        h=record['h'];H=1<<h;p=(1<<record['t'])-3
        w=[r*(H+1) for r in range(H)];word=record['word'];position=0;checkpoints=[]
        for module in record['modules']:
            while position<module['word_end']:
                g=word[position]
                assert 2*g>=w[2*g%H] and 3*g>=w[3*g%H]
                w=adjoin(w,g,H);position+=1
            if module['valuation']:continue
            row=module['row'];weights=[w[pow(-p,-j,H)] for j in range(row+1)]
            M,indices,radices=best_cover(H,p,weights)
            C=max(0,M-H+1);exactC=max(w)-H+1
            assert C>=exactC
            checkpoints.append({'row':row,'paid_passes':position,'certificate_conductor':C,
                'exact_conductor':exactC,'selected_roots':indices,'radices':radices,
                'meets_H_power_7_over_5':C**5<=H**7,
                'all_consecutive_price':(p-1)*sum(weights)})
            counts['checkpoints']+=1
            if h<=10:
                # Physical input, uneven runners, true original entry acquisition.
                n=4*H+7;x=list(range(n));rng.shuffle(x)
                entry=sum(sum(op.rawpass(x,g)) for g in (H,H+1))
                total=0
                for g in word[:position]:
                    assert op.held(x,2*g) and op.held(x,3*g)
                    fees=op.rawpass(x,g);assert fees[0]<=n//2
                    total+=sum(fees);counts['actual_passes']+=1
                assert total<=3*n*position
                assert max(abs(i-v) for i,v in enumerate(x))<=max(0,C-1)
                checkpoints[-1]['literal_entry_fee_separate']=entry
                counts['literal_inputs']+=1
        assert position==len(word)
        results.append({'h':h,'t':record['t'],'policy':record['policy'],'cap_power':record['cap_power'],
                        'checkpoints':checkpoints})
        print(json.dumps({'h':h,'t':record['t'],'policy':record['policy'],
            'first_certified_row':next((x['row'] for x in checkpoints if x['meets_H_power_7_over_5']),None),
            'last':checkpoints[-1]}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({'counts':counts,'results':results,
        'scope':'Saved real words replayed; exact finite 7/5 threshold only, not uniform asymptotic success.'},indent=2),encoding='utf8')


if __name__=='__main__':main()
