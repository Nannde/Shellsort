"""Exact finite randomized/deterministic move separation and common source.

No optimization solver: rational dual lower and an explicit half mixture.
"""
from itertools import permutations,product
from fractions import Fraction as F
from pathlib import Path
import json
import random


def sort_word(original,word):
    a=list(original);W=0
    for g in word:
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g and a[j-g]>key:
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
    assert a==sorted(original)
    return W


def atom(h):return list(range(1,2*h,2))+list(range(0,2*h,2))


def fragment_cost(h,word):
    bank={h:1};total=0
    for g in word:
        new={}
        for size,count in bank.items():
            if g>size:new[size]=new.get(size,0)+count;continue
            a,r=divmod(size,g)
            total+=count*g*a*(a+1)//2
            for z,mult in [(r,a+1),(g-r-1,a)]:
                if z:new[z]=new.get(z,0)+count*mult
        bank=new
    assert not bank
    return total


def main():
    xs=list(permutations(range(4)))
    # Repeats and suffix after first1 are move-inert; these are ALL reduced
    # legal sorting words at size4.
    words=[(1,),(2,1),(3,1),(2,3,1),(3,2,1)]
    costs=[[sort_word(x,w) for x in xs] for w in words]
    u,v=costs[-2:]
    assert min(max(c) for c in costs)==4
    assert max(F(a+b,2) for a,b in zip(u,v))==3
    common=tuple(atom(2));idx=xs.index(common)
    assert min(c[idx] for c in costs)==3
    assert not any(all(c[i]<=min(u[i],v[i]) for i in range(24)) for c in costs)
    # The coefficient of the first word is uniquely1/2 at optimum3.
    left=xs.index((2,3,0,1));right=xs.index((2,1,3,0))
    assert (u[left],v[left])==(2,4)
    assert (u[right],v[right])==(4,2)
    rng=random.Random(19028);block_checks=0
    for k in range(1,33):
        for _ in range(10):
            blocks=[rng.choice(xs) for _ in range(k)]
            original=[4*j+key for j,b in enumerate(blocks) for key in b]
            for w in words:
                assert sort_word(original,w)==sum(sort_word(b,w) for b in blocks)
                block_checks+=1
            assert F(sort_word(original,words[-2])+sort_word(original,words[-1]),2)<=3*k
        lower=[4*j+key for j in range(k) for key in common]
        assert all(sort_word(lower,w)>=3*k for w in words)
        assert min(k*max(c) for c in costs)==4*k
    atom_checks=0
    for h in range(1,65):
        for _ in range(10):
            word=[rng.randrange(1,2*h) for _ in range(10)]+[1]
            assert sort_word(atom(h),word)==fragment_cost(h,word)
            atom_checks+=1
    result=dict(status='PASS',scope='finite game and exact common-source calibration',
                all_reduced_words=[list(w) for w in words],
                deterministic_move_minimax=4,randomized_move_minimax=3,
                optimal_mixture=[['2,3,1','1/2'],['3,2,1','1/2']],
                common_lower_input=list(common),block_checks=block_checks,
                atom_history_checks=atom_checks,
                witness_cost_pairs=[dict(input=list(x),costs=[u[i],v[i]])
                                    for i,x in enumerate(xs) if u[i]!=v[i]])
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='witness_cost_pairs'}))


if __name__=='__main__':main()
