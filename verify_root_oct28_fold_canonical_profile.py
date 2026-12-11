"""Exact canonical profile and domination conditions, no C++ imports."""
from pathlib import Path
from itertools import combinations
import json


def action(e,word):
    total=0
    for q in word:
        d=(e+(q-1)//2)//q;total+=abs(d)
        e=(-1 if d%2 else 1)*(e-q*d)
    return total


def main():
    reconstruction=unit_checks=extension_checks=affine_checks=slope_checks=0
    words=[]
    for mask in range(1<<8):
        word=[q for q in range(17,1,-2) if mask>>((q-3)//2)&1]+[1]
        words.append(word);q=word[0];r=(q-1)//2
        center=[action(e,word) for e in range(r+1)]
        assert action(q,word)==1;unit_checks+=1
        for e in range(101):
            d=(e+r)//q;v=abs(e-q*d)
            value=d+center[v]
            assert action(e,word)==value
            for K in [1,3,5]:
                assert min(K+1,value)==min(K+1,d+min(K+1,center[v]))
            reconstruction+=1
            assert action(e+q,word)==action(e,word)+1;affine_checks+=1
            assert abs(action(e+1,word)-action(e,word))==1;slope_checks+=1
        assert max(action(e,word) for e in range(q+1))==1+max(center)
        # Exactly the gaps whose larger predecessor leaves their start fixed.
        expected={g for j,g in enumerate(word) if j==0 or word[j-1]>=2*g+1}
        assert {e for e in range(1,101) if action(e,word)==1}==expected
    M=20;K=4
    profiles=[tuple(min(K+1,action(e,w)) for e in range(M+1)) for w in words]
    for i in range(len(words)):
        for j in range(len(words)):
            if words[i][0]>words[j][0]:continue
            if not all(a<=b for a,b in zip(profiles[i],profiles[j])):continue
            for outer in [[19],[23,19],[37,29,19]]:
                for e in range(M+1):
                    assert min(K+1,action(e,outer+words[i]))<=min(K+1,action(e,outer+words[j]))
                extension_checks+=1
    record=dict(status='PASS',words=len(words),reconstruction_checks=reconstruction,
                unit_action_checks=unit_checks,dominated_common_extensions=extension_checks,
                affine_period_checks=affine_checks,unit_slope_checks=slope_checks)
    Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(record))


if __name__=='__main__':main()
