"""Independent Python replay/exhaustion of UNREGISTERED C++ band histories.

No old kernel/verifier import. Fully cross-exhausts N<=7; at8/9 validates
all reported worst witnesses and independent sampled inputs only.
"""
from pathlib import Path
from itertools import permutations
import random
import json


def run(x,word):
    a=list(x);W=C=0
    for g in word:
        for i in range(g,len(a)):
            j=i
            while j>=g:
                C+=1
                if a[j-g]<a[j]:break
                a[j-g],a[j]=a[j],a[j-g];j-=g;W+=1
    assert a==list(range(len(a)))
    return W,C


def main():
    data=json.loads(Path('scratch-root-dyadic-full-support-exact-order-lab.json').read_text())
    rng=random.Random(385611);literal=sampled=witnesses=words=0;histories=0
    for batch in data['rows']:
        N=batch['N'];reports=batch['rows'];words+=len(reports)
        for row in reports:
            word=row['word'];assert sorted(word)==list(range(1,N)) and word[-1]==1
            assert all((word[r]).bit_length()>=(word[r+1]).bit_length() for r in range(len(word)-1))
            W,C=run(row['worstMoveInput'],word);assert W==row['maxMoves'];witnesses+=1
            factorial=1
            for r in range(2,N+1):factorial*=r
            assert row['inputPermutations']==factorial
            histories+=factorial
            if N<=7:
                SW=SC=maxW=maxC=0
                for x in permutations(range(N)):
                    W,C=run(x,word);SW+=W;SC+=C;maxW=max(maxW,W);maxC=max(maxC,C);literal+=1
                assert [SW,SC,maxW,maxC]==[row['sumMoves'],row['sumComparisons'],row['maxMoves'],row['maxComparisons']]
            else:
                for experiment in range(32):
                    x=list(range(N));rng.shuffle(x);W,C=run(x,word)
                    assert W<=row['maxMoves'] and C<=row['maxComparisons'];sampled+=1
        assert min(r['maxMoves'] for r in reports)==batch['summary']['exactMinimaxWithinBandOrders']
    audit=dict(scope='C++ fully exhausts finite inputs/all band orders N<=9; independent '
                     'Python full cross-exhaustion N<=7, witnesses/sampled histories only N8/9. No all-N theorem.',
               cppExactWords=words,cppWholeHistories=histories,
               independentPythonCompleteHistories=literal,
               pythonN8N9SampledHistories=sampled,pythonWorstWitnesses= witnesses)
    Path('scratch-root-dyadic-full-support-exact-order-lab-independent-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit))


if __name__=='__main__':main()
