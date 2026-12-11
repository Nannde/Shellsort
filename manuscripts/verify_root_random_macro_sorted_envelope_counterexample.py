"""Independent ALLword actual witness and ternary-rank Bellman audit.

Reads new C++ output only as data. No C++ algorithm/old kernel imported.
"""
from pathlib import Path
from itertools import permutations
from fractions import Fraction
from collections import Counter
import json


def insertion(a,g):
    a=list(a);W=C=0
    for i in range(g,len(a)):
        j=i
        while j>=g:
            C+=1
            if a[j-g]<a[j]:break
            a[j-g],a[j]=a[j],a[j-g];j-=g;W+=1
    return a,W,C


def run(x,H,word):
    a=list(x);W=C=0;checkpoints=[]
    for d in word:
        matching=list(a);w=0
        for i in range(H-d):
            j=H+i+d
            if matching[i]>matching[j]:matching[i],matching[j]=matching[j],matching[i];w+=1
        a,wreal,c=insertion(a,H+d)
        assert a==matching and wreal==w and c==H-d
        W+=wreal;C+=c;checkpoints.append(tuple(a))
    assert C==H*(H+1)//2
    return W,C,checkpoints


def marked_fee(I,u,H,word):
    a=[0 if I>>r&1 else 2 for r in range(2*H)];a[u]=1;fee=0
    for d in word:
        for i in range(H-d):
            j=H+i+d
            if a[i]>a[j]:
                if a[i]==1 and a[j]==0:fee+=1
                a[i],a[j]=a[j],a[i]
    return fee


def main():
    data=json.loads(Path('scratch-root-random-macroband-exact-rank-dp.json').read_text())['rows']
    dpchecks=edges=permutations_checked=wordhistories=0
    for row in data:
        H=row['H'];N=2*H;words=list(permutations(range(H)))
        total=sum(run(row['worstExpectedInput'],H,word)[0] for word in words)
        assert total==row['exactMaxInputSumWordMoves'];wordhistories+=len(words)
        if H<=4:
            states=1<<N;dp=[0]*states
            for I in range(states-2,-1,-1):
                values=[]
                for u in range(N):
                    if I>>u&1:continue
                    reward=sum(marked_fee(I,u,H,word) for word in words)
                    values.append(reward+dp[I|(1<<u)]);edges+=1
                dp[I]=max(values)
            assert dp[0]==total;dpchecks+=1
        if H<=3:
            maximum=0
            for x in permutations(range(N)):
                numerator=sum(run(x,H,word)[0] for word in words)
                maximum=max(maximum,numerator);permutations_checked+=1
            assert maximum==total

    H=7;x=[8,6,9,10,11,12,13,0,1,2,3,4,7,5]
    y=sorted(x[:H])+sorted(x[H:]);z=list(range(H,2*H))+list(range(H))
    sums=[0,0,0];histogram=Counter();count=passes=0
    positive=None
    for word in permutations(range(H)):
        costs=[]
        for a in [x,y,z]:
            W,C,checkpoints=run(a,H,word);costs.append(W);passes+=H
        for i,w in enumerate(costs):sums[i]+=w
        histogram[costs[0]-costs[2]]+=1;count+=1
        if costs[0]>costs[2] and positive is None:
            positive=dict(diagonalWord=list(word),moves=costs)
    assert sums==[53556,53550,53550] and count==5040
    assert Fraction(sums[0]-sums[2],count)==Fraction(1,840)
    assert Fraction(sums[1],count)==Fraction(85,8)
    assert dict(histogram)=={-3:197,-2:66,-1:802,0:2490,1:1462,3:23}
    assert sum(k*v for k,v in histogram.items())==6
    audit=dict(scope='Exact H7 ALLword actual input counterexample to general sorted-half '
                     'envelope. Full global DP independently crosschecked only through H4; no all-H upper.',
               leanVerified=False,independentTernaryRankDPCases=dpchecks,
               commonRankEdgeRewardsChecked=edges,
               allInputPermutationsExhaustedThroughH3=permutations_checked,
               reportedDPWitnessWholeWordChecks=wordhistories,
               H7ExactWordCount=count,H7ActualComparativeWholeHistories=3*count,
               H7ActualComparativePasses=passes,
               witnessInput=x,sortedSameHalves=y,halfRotation=z,
               sumMoves=sums,expectedWitnessMoves=str(Fraction(sums[0],count)),
               expectedSortedHalfMaximum='85/8',strictExpectationExcess='1/840',
               orderwiseDifferenceHistogram={str(k):v for k,v in sorted(histogram.items())},
               onePositiveOrder=positive)
    Path('scratch-root-random-macro-sorted-envelope-counterexample-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
