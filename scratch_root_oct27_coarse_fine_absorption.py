"""Fresh same-history coarse/fine donor checks; does not run earlier audits."""
import json
from collections import Counter
from itertools import permutations
from pathlib import Path
from scratch_root_oct27_known_order_transport import analyze
from scratch_root_oct27_gray_residue_record_compiler import word


def main():
    total=Counter()
    for n in range(2,7):
        for source in permutations(range(n)):
            for width in (2,3):
                for gaps in ((2,3,2,1),(3,2,3,1),(2,3)):
                    r=analyze(source,gaps,width)
                    total['exhaustive_histories']+=1
                    total['actual_moves']+=r['actual'][0]
                    total['forced_internal_moves']+=r.get('forced_W',0)
                    total['coarse_rebate']+=r['coarse_rebate']
                    total['same_color_donors']+=r['same_color_donors']
                    total['zero_rebate_coarse_events']+=r['zero_rebate_coarse_events']
                    total['zero_rebate_nonunit_events']+=r['zero_rebate_nonunit_events']
    rows=[]
    data=json.loads(Path('scratch-root-oct27-packet-rankpath-dp-audit.json').read_text(encoding='utf-8'))
    for old in data['rows']:
        r=analyze(old['input'],word(old['n'],old['bits'])[0],old['width'])
        rows.append(r)
        print(json.dumps(r),flush=True)
    result=dict(counts=dict(total),rows=rows,
                scope='Exact local one-donor-per-injection and global nonnegative rebate identity, on one original history. No uniform lower bound for total rebates; not the final asymptotic theorem.')
    Path(__file__).with_name('scratch-root-oct27-coarse-fine-absorption-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(total),flush=True)


if __name__=='__main__':main()
