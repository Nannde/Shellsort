"""Independent vectorized TWO-MASK trace representation, fixed finite stress range.

No hashes are used to identify equal traces: both masks are compared exactly.
The 64-bit encoding is limited explicitly to at most64 band passes.
"""
from pathlib import Path
import json
import time
import numpy as np
from scratch_root_oct28_rough_cutoff_transducer import words


def run(m):
    R=1<<m;mask=R-1;band,_=words(m)
    assert len(band)<=64 and m<=20
    positions=np.arange(R,dtype=np.int64)
    inverse=pow(3,-1,R)
    v=np.zeros(R,dtype=np.int64);rows=[]
    for k in range(1,m+1):
        z=positions+3*v[(inverse*positions)&mask]
        v=z+R-1-2*((inverse*z)&mask)-positions
        moved=np.zeros(R,dtype=np.uint64);right=np.zeros(R,dtype=np.uint64)
        fee=0
        for index,g in enumerate(band):
            target=(positions+g)&mask
            starts=np.flatnonzero(v>g+v[target]);ends=(starts+g)&mask
            assert not np.intersect1d(starts,ends,assume_unique=True).size
            old=v[starts].copy()
            v[starts]=v[ends]+g;v[ends]=old-g
            bit=np.uint64(1)<<np.uint64(index)
            left_m=moved[starts].copy();left_r=right[starts].copy()
            moved[starts]=moved[ends]|bit;right[starts]=right[ends]
            moved[ends]=left_m|bit;right[ends]=left_r|bit
            fee+=len(starts)
        assert int(np.bitwise_count(moved).sum())==2*fee
        assert not np.any(right & ~moved)
        assert int(v.sum())==0
        pairs=np.empty(R,dtype=[('moved','<u8'),('right','<u8')])
        pairs['moved']=moved;pairs['right']=right
        unique,frequency=np.unique(pairs,return_counts=True)
        C=int(np.dot(frequency,frequency));f=int(frequency.max())
        max_bound=max(2,1<<(m-k))
        weaker=(C*C*(1<<m)<=R**4) if k>=(m+1)//2 and m>=2 else None
        rows.append(dict(m=m,k=k,moves=fee,distinct=len(unique),max_fiber=f,
                         collision_pairs=C,max_bound=max_bound,
                         max_hypothesis_holds=f<=max_bound,second_moment_holds=weaker))
    return rows


def main():
    started=time.monotonic();all_rows=[];cross=0
    old=json.loads(Path('verify_root_oct28_trace_pair_survival.json').read_text())
    old={(r['m'],r['k']):r for r in old['cases']}
    for m in [4,7,10,13,16,17,18,19,20]:
        rows=run(m);all_rows.extend(rows)
        for row in rows:
            if (row['m'],row['k']) in old:
                previous=old[row['m'],row['k']]
                assert row['moves']==previous['moves']
                assert row['collision_pairs']==previous['collision_pairs']
                assert row['max_fiber']==previous['max_fiber']
                cross+=1
        print(json.dumps(dict(m=m,last=rows[-1],
              failures=[r for r in rows if not r['max_hypothesis_holds'] or r['second_moment_holds'] is False])),flush=True)
        # Persist partial evidence after each completed size; not a claimed
        # completion if an external interruption prevents later sizes.
        output=dict(status='PARTIAL',completed_m=[r['m'] for r in all_rows if r['k']==r['m']],
                    reference_cross_checks=cross,cases=all_rows,
                    scope='finite stress test, not uniform proof')
        Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    output.update(status='COMPLETED',seconds=time.monotonic()-started)
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')


if __name__=='__main__':main()
