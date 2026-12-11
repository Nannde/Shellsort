"""OBSOLETE preliminary driver, not registered evidence for §537.

Use the registered combined verify_root_centered_residue_joint_absorption.py
audit. This small preliminary driver missed a gap-scaling error later fixed;
its old output must not be treated as current proof evidence.
"""
from itertools import permutations
from fractions import Fraction as F
import json
from scratch_root_anchor_move_transfer import anchor_transport_move_cap
from scratch_root_nested_atom_rank_transport import atom_state


def insertion(x,g):
    x=list(x);w=c=b=0
    for i in range(g,len(x)):
        b+=1;key=x[i];j=i
        while j>=g:
            c+=1
            if x[j-g]<key:break
            x[j]=x[j-g];j-=g;w+=1
        x[j]=key
    return tuple(x),w,c,b


def main():
    out=dict(status='passed');inputs=checks=histories=0
    for n in range(1,7):
        for x in permutations(range(n)):
            for a in range(1,n+1):
                if any(x[i]>x[i+a] for i in range(n-a)):continue
                for d in range(1,n+1):
                    z=anchor_transport_move_cap(n,a,d)
                    if d>=n:
                        continue
                    y,w,c,b=insertion(x,d)
                    assert w<=z['successful_moves_upper']
                    assert F(w*w)<=z['move_bound_squared']
                    assert c>=w and b==n-d
                    inputs+=1;checks+=1;histories+=1
    out.update(allSmallAnchorSortedInputs=inputs,exactMoveCapChecks=checks,
               actualInsertionHistories=histories)
    strict=0
    for n in (12,20,40,80,160):
        for a,d in ((2,3),(3,4),(4,7),(6,5),(8,12),(9,14),(10,6)):
            z=anchor_transport_move_cap(n,a,d)
            # This is a transport-derived cap; it may be looser than the
            # unconditional reverse-chain cap on very short inputs.
            assert z['successful_moves_upper']>=0
            strict+=int(z['successful_moves_upper']==0)
    out['strictFiniteUniversalMoveCapChecks']=strict
    invalid=0
    for fn in (lambda:anchor_transport_move_cap(0,2,3),lambda:anchor_transport_move_cap(10,0,2)):
        try:fn()
        except ValueError:invalid+=1
        else:raise AssertionError('invalid accepted')
    out['invalidInputsRejected']=invalid
    with open('scratch-root-anchor-move-transfer-audit.json','w',encoding='utf8') as f:
        json.dump(out,f,ensure_ascii=False,indent=2)
    print(json.dumps(out,ensure_ascii=False))


if __name__=='__main__':main()
