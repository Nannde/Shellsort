"""Exact boundary eligibility and an invalid first-hit induction counter."""
from itertools import combinations
from pathlib import Path
import json


def action(e,word):
    cost=0
    for q in word:
        d=(e+(q-1)//2)//q
        cost+=abs(d);e=(-1 if d%2 else 1)*(e-q*d)
    return cost


def main():
    identities=extensions=0
    for q in range(3,32,2):
        r=(q-1)//2
        pool=list(range(3,q,2))
        # all suffixes when small, selected full/sparse suffixes when larger
        subsets=([tuple(pool[j] for j in range(len(pool)) if mask>>j&1)
                  for mask in range(1<<len(pool))] if q<=15
                 else [tuple(pool),tuple(pool[::2]),tuple(pool[1::2]),()])
        for subset in subsets:
            suffix=sorted(subset,reverse=True)+[1]
            word=[q]+suffix
            assert action(r+1,word)==1+action(r,suffix)
            assert action(r,word)==action(r,suffix);identities+=1
            for outer in [[],[q+2],[q+8,q+4,q+2],[5*q,3*q,q+2]]:
                assert action(r+1,outer+word)==action(r+1,word)
                extensions+=1
    word=[49,19,15,7,1]
    first=[next(e for e in range(1,1000) if action(e,word)>K) for K in range(1,7)]
    assert first==[2,3,4,15,26,75]
    assert first[3]>3*first[2]-1
    output=dict(status='PASS',boundary_identities=identities,
                immutable_extensions=extensions,
                per_word_induction_counter=dict(word=word,first_over_budget=first,
                    false_claim='b_K(word)<=3*b_(K-1)(word)-1',K=4,lhs=15,rhs=11),
                global_radius_formula='UNPROVED, not refuted by this per-word counter')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output))


if __name__=='__main__':main()
