"""Independent numerical first-gate/coalescence/path audit for389.

Imports NEW event DP only; references enumerate ALL words, actual numeric
arrays, and complete adjacent-input fee differences. No old kernel import.
"""
from pathlib import Path
from itertools import permutations
from fractions import Fraction
import random
import json
from scratch_root_macro_first_collision_disorder import collision_law,shortest_rank_correction


def reference_pair(x,rank,word):
    H=len(x)//2;a=list(x);b=list(x)
    u=b.index(rank);v=b.index(rank+1);b[u],b[v]=b[v],b[u]
    sign=0;Wa=Wb=0;meeting=False
    for delta in word:
        for i in range(H-delta):
            j=H+i+delta
            if not meeting and {a[i],a[j]}=={rank,rank+1}:
                sign=1 if a[i]==rank else -1;meeting=True
            if a[i]>a[j]:a[i],a[j]=a[j],a[i];Wa+=1
            if b[i]>b[j]:b[i],b[j]=b[j],b[i];Wb+=1
            if meeting:assert a==b
            else:
                renamed=[rank+1 if t==rank else rank if t==rank+1 else t for t in a]
                assert renamed==b
    assert Wb-Wa==sign
    return sign,Wa,Wb


def mean_cost(x,H,words):
    total=0
    for word in words:
        a=list(x);W=0
        for delta in word:
            for i in range(H-delta):
                j=H+i+delta
                if a[i]>a[j]:a[i],a[j]=a[j],a[i];W+=1
        total+=W
    return Fraction(total,len(words))


def main():
    rng=random.Random(389061);paircases=wordpairs=pathcases=pathsteps=0
    for H in range(1,6):
        words=list(permutations(range(H)));N=2*H
        if H<=3:inputs=list(permutations(range(N)))
        else:
            inputs=[]
            for trial in range(16):
                x=list(range(N));rng.shuffle(x);inputs.append(x)
        for x in inputs:
            for rank in range(N-1):
                plus=minus=none=0
                for word in words:
                    sign,Wa,Wb=reference_pair(x,rank,word)
                    plus+=int(sign==1);minus+=int(sign==-1);none+=int(sign==0);wordpairs+=1
                law=collision_law(x,rank)
                assert Fraction(law['plusProbability'])==Fraction(plus,len(words))
                assert Fraction(law['minusProbability'])==Fraction(minus,len(words))
                assert Fraction(law['noCollisionProbability'])==Fraction(none,len(words))
                assert Fraction(law['expectedMoveDifference'])==Fraction(plus-minus,len(words))
                paircases+=1
            if H<=3:
                target=sorted(x[:H])+sorted(x[H:])
                swaps,states=shortest_rank_correction(x,target)
                initialpos={v:r for r,v in enumerate(x)}
                mapping=[target[initialpos[v]] for v in range(N)]
                distance=sum(mapping[r]>mapping[s] for r in range(N) for s in range(r+1,N))
                assert len(swaps)==distance and states[0]==list(x) and states[-1]==target
                delta=sum((Fraction(collision_law(states[j],rank)['expectedMoveDifference'])
                           for j,rank in enumerate(swaps)),Fraction(0))
                assert delta==mean_cost(target,H,words)-mean_cost(x,H,words)
                pathcases+=1;pathsteps+=len(swaps)

    H=7;x=[8,6,9,10,11,12,13,0,1,2,3,4,7,5]
    target=sorted(x[:H])+sorted(x[H:]);swaps,states=shortest_rank_correction(x,target)
    assert swaps==[6,5,7,6];words=list(permutations(range(H)))
    rows=[];expected=['-1/12','23/560','23/560','0'];numerators=[-420,207,207,0]
    for j,rank in enumerate(swaps):
        plus=minus=none=delta=0
        for word in words:
            sign,Wa,Wb=reference_pair(states[j],rank,word)
            plus+=int(sign==1);minus+=int(sign==-1);none+=int(sign==0);delta+=Wb-Wa
        law=collision_law(states[j],rank)
        assert Fraction(law['expectedMoveDifference'])==Fraction(expected[j])==Fraction(delta,len(words))
        assert delta==numerators[j]
        assert Fraction(law['plusProbability'])==Fraction(plus,len(words))
        assert Fraction(law['minusProbability'])==Fraction(minus,len(words))
        assert Fraction(law['noCollisionProbability'])==Fraction(none,len(words))
        rows.append(dict(rank=rank,inputBefore=states[j],inputAfter=states[j+1],
                         allWordEventCounts=dict(plus=plus,minus=minus,none=none),
                         totalMoveDifference=delta,law=law))
    assert sum(Fraction(v) for v in expected)==Fraction(-1,840)
    audit=dict(scope='Exact signed internal-disorder corrections under a shared RANDOM WORD '
                     'law; all reference probabilities direct numeric coalescence. No all-H signed budget.',
               leanVerified=False,adjacentRankInputCases=paircases,
               allWordAdjacentPairHistories=wordpairs,
               completeSmallInputCorrectionPaths=pathcases,totalShortestCorrectionEdges=pathsteps,
               H7CorrectionEdges=4,H7WordHistoriesPerEdge=5040,
               H7ExactCorrectionTotal='-1/840',H7Rows=rows)
    Path('scratch-root-macro-first-collision-disorder-compensation-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='H7Rows'},ensure_ascii=False))


if __name__=='__main__':main()
