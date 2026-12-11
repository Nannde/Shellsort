"""Affine original/lift identity and exact failure at the first sorted exit."""
from pathlib import Path
import json
from scratch_root_oct28_rough_core_history_probe import source_displacements,requests
from scratch_root_oct28_rough_cutoff_transducer import words,transition


def main():
    original_checks=lift_checks=0
    for m in range(2,10):
        R=1<<m;iv=pow(3,-1,R);band,_=words(m);v=[0]*R
        for k in range(1,m+1):
            original=source_displacements(m,k)
            for i in range(-R,2*R):
                assert (i+original[i%R])%R==(pow(iv,k,R)*i-k)%R
                original_checks+=1
            for i in range(R):
                j=iv*i%R;z=i+3*v[j]
                raw=z+R-1-2*(iv*z%R)
                assert raw%R==(j+v[j]-1)%R
                lift_checks+=1
            v,_=transition(v,band)
    out,fee=transition([0]*4,words(2)[0])
    permutation=[(i+out[i])%4 for i in range(4)]
    assert out==[2,-2,-1,1] and fee==1 and permutation==[2,3,1,0]
    assert all(any(permutation[i]!=(a*i+b)%4 for i in range(4)) for a in range(4) for b in range(4))
    seq=[g for g,_ in requests(100,[1,5,11])]
    assert 5 in seq and 25 not in seq and 55 not in seq and seq.index(3)<seq.index(5)
    result=dict(status='PASS',signed_original_residue_checks=original_checks,
                actual_lift_residue_checks=lift_checks,first_exit=permutation,
                scope='identity and applicability audit; no uniform collision or move lower')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':main()
