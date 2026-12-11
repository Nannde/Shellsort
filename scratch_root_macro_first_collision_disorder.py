"""Exact random-color first-coalescence law for adjacent numerical ranks.

New subset/state DP; no factorial word enumeration inside this algorithm.
Reuses307 analytically, no old verifier imports. General all-H linear band
bound is NOT asserted. Input paths remain shared across the same word law.
"""
from fractions import Fraction
from functools import lru_cache


def collision_law(x,rank):
    N=len(x);assert N%2==0;H=N//2
    assert sorted(x)==list(range(N)) and 0<=rank<N-1
    initial=tuple(0 if value<rank else 1 if value==rank else
                  2 if value==rank+1 else 3 for value in x)
    @lru_cache(None)
    def recur(a,remaining):
        if remaining==0:return Fraction(0),Fraction(0),Fraction(1)
        plus=minus=none=Fraction(0);count=remaining.bit_count()
        for delta in range(H):
            if not remaining>>delta&1:continue
            b=list(a);sign=0
            for i in range(H-delta):
                j=H+i+delta
                if {b[i],b[j]}=={1,2}:
                    sign=1 if b[i]==1 else -1
                    break
                if b[i]>b[j]:b[i],b[j]=b[j],b[i]
            if sign:
                plus+=int(sign==1);minus+=int(sign==-1)
            else:
                p,m,z=recur(tuple(b),remaining^(1<<delta));plus+=p;minus+=m;none+=z
        return plus/count,minus/count,none/count
    plus,minus,none=recur(initial,(1<<H)-1)
    assert plus+minus+none==1
    return dict(plusProbability=str(plus),minusProbability=str(minus),
                noCollisionProbability=str(none),expectedMoveDifference=str(plus-minus),
                memoStates=recur.cache_info().currsize,
                scope='Exact adjacent-rank correction under ONE uniform macroband color law')


def shortest_rank_correction(x,target):
    assert sorted(x)==sorted(target)==list(range(len(x)))
    current=list(x);states=[list(current)];swaps=[]
    while current!=target:
        position={value:r for r,value in enumerate(current)}
        target_sequence=[target[position[value]] for value in range(len(x))]
        rank=next(r for r in range(len(x)-1) if target_sequence[r]>target_sequence[r+1])
        u=position[rank];v=position[rank+1]
        current[u],current[v]=current[v],current[u];swaps.append(rank);states.append(list(current))
    return swaps,states


def correction_report(x):
    H=len(x)//2;target=sorted(x[:H])+sorted(x[H:])
    swaps,states=shortest_rank_correction(x,target);laws=[];total=Fraction(0)
    for index,rank in enumerate(swaps):
        law=collision_law(states[index],rank);total+=Fraction(law['expectedMoveDifference'])
        laws.append(dict(rank=rank,inputBefore=states[index],inputAfter=states[index+1],law=law))
    return dict(original=x,sortedSameHalves=target,shortestCorrectionLength=len(swaps),
                expectedSortedMinusOriginal=str(total),steps=laws,
                scope='Exact additive correction along ONE rank-input path; no pathwise array sorting simulation')


if __name__=='__main__':
    import json
    from pathlib import Path
    x=[8,6,9,10,11,12,13,0,1,2,3,4,7,5]
    result=correction_report(x)
    assert result['expectedSortedMinusOriginal']=='-1/840'
    Path('scratch-root-macro-first-collision-disorder-lab.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))
