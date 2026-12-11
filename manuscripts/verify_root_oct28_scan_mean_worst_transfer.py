"""Cost-model audit only; Poonen's asymptotic theorem is NOT tested at small N."""
from itertools import permutations
from fractions import Fraction
from pathlib import Path
import json


def run(original,word):
    a=list(original);W=C=B=0
    for g in word:
        for i in range(g,len(a)):
            B+=1;key,j=a[i],i
            while j>=g:
                C+=1
                if a[j-g]<=key:break
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
    assert a==sorted(original)
    return W,C,B


def main():
    counts=dict(original_histories=0,word_mean_checks=0,same_witness_transfers=0)
    records=[]
    for n in range(2,8):
        words=[[1],[n-1,1],list(range(n-1,0,-1)),
               [n+3,n,1],[n-1]*7+[1],[2,3,2,1],
               [max(1,n//2),n-1,2,1],
               [n-1,2,n-1,3,2,1,1,n+1]]
        for word in words:
            scans=sum(max(0,n-g) for g in word)
            small=sum(2*g<n for g in word)
            assert 2*scans>=n*small
            total=sumW=sumC=mass=0;maxW=maxC=0;witnessW=None
            for x in permutations(range(n)):
                W,C,B=run(x,word)
                assert B==scans and max(W,B)<=C<=W+B
                assert W+C+B>=2*B
                if witnessW is None or C>maxC:
                    maxC=C;witnessW=W
                maxW=max(maxW,W)
                total+=W+C+B;sumW+=W;sumC+=C;mass+=1
                counts['original_histories']+=1
            assert witnessW>=maxC-scans and maxW>=maxC-scans
            mean=Fraction(total,mass)
            assert mean>=2*scans and small<=mean/n
            counts['word_mean_checks']+=1;counts['same_witness_transfers']+=1
            records.append(dict(n=n,word=word,scans=scans,small_passes=small,
                                original_uniform_mean_TOTAL=str(mean),max_moves=maxW,max_comparisons=maxC))
    n=64;word=[63]*1024+[1]
    cost=run(list(range(n)),word)
    assert cost==(0,1087,1087) and len(word)*n==65600
    result=dict(status='PASS',counts=counts,cases=records,
                near_N_example=dict(n=n,passes=len(word),scans=1087,n_times_passes=65600,
                                    sorted_input_W_C_scans=cost),
                scope='exact costs/expectations/witness transfer only; no finite test of asymptotic lower')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='cases'}))


if __name__=='__main__':main()
