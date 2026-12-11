from itertools import permutations,combinations
from pathlib import Path
from random import Random
import json
from scratch_root_odd_radix_grouped_schedule import merger_word,full_word,abs_digit_sum
from scratch_root_odd_radix_worst_stitching import merger_worst,full_worst_source,worst_leading,worst_radix_certificate


def literal(x,word):
    a=list(x);W=C=R=0
    for g in word:
        records=0
        for r in range(min(g,len(a))):
            previous=None
            for i in range(r,len(a),g):
                if previous is None or a[i]<previous:records+=1;previous=a[i]
        assert records<=2*g
        w=c=0
        for i in range(g,len(a)):
            v=a[i];j=i
            while j>=g:
                c+=1
                if a[j-g]<v:break
                a[j]=a[j-g];j-=g;w+=1
            a[j]=v
        assert c==w+len(a)-records
        W+=w;C+=c;R+=records
    return tuple(a),W,C,R


def inputs2(N):
    for chosen in combinations(range(N),(N+1)//2):
        used=set(chosen);out=[None]*N;out[::2]=chosen
        out[1::2]=[v for v in range(N) if v not in used]
        yield tuple(out)


def main():
    counts=dict(all_binary_entrance_histories=0,exact_merger_maxima=0,
                all_original_fullword_histories=0,exact_complete_move_maxima=0,
                same_original_recursive_sources=0,record_comparison_sandwiches=0,
                balanced_extreme_digit_sources=0,source_resource_UNKNOWN=0)
    for b in [3,5,7,11]:
        for N in range(1,15):
            word=merger_word(N,b);best=0
            for x in inputs2(N):
                out,W,C,R=literal(x,word)
                assert out==tuple(range(N));best=max(best,W)
                counts['all_binary_entrance_histories']+=1
            candidate=merger_worst(N,b)
            assert best==candidate['value']
            assert literal(candidate['input'],word)[1]==best
            counts['exact_merger_maxima']+=1
        for N in range(1,9):
            word=full_word(N,b);bestW=bestC=0
            for x in permutations(range(N)):
                out,W,C,R=literal(x,word)
                assert out==tuple(range(N));bestW=max(bestW,W);bestC=max(bestC,C)
                counts['all_original_fullword_histories']+=1
            cert=full_worst_source(N,b)
            assert bestW==cert['worst_moves']
            assert literal(cert['input'],word)[1]==bestW
            assert bestW+N*len(word)-2*sum(word)<=bestC<=bestW+N*len(word)
            counts['exact_complete_move_maxima']+=1
    for b in [3,5,7,9,11,13,17]:
        for N in list(range(1,100))+[127,128,129,250,511,777,1024]:
            cert=full_worst_source(N,b)
            out,W,C,R=literal(cert['input'],cert['word'])
            assert out==tuple(range(N)) and W==cert['worst_moves']
            assert W+N*len(cert['word'])-2*sum(cert['word'])<=C<=W+N*len(cert['word'])
            counts['same_original_recursive_sources']+=1
            counts['record_comparison_sandwiches']+=1
        s=(b-1)//2
        for k in range(1,10):
            j=(b**k-1)//2
            assert abs_digit_sum(j,b)==s*k
            counts['balanced_extreme_digit_sources']+=1
    assert full_worst_source(10001,5,max_size=10000)['status']=='UNKNOWN'
    counts['source_resource_UNKNOWN']+=1
    cert=worst_radix_certificate()
    counts['exact_fixed_radix_leading_optimality_certificates']=3
    result=dict(status='passed',counts=counts,lean_verified=False,
                optimal_radices=cert,
                numerical_leading={str(b):{k:v for k,v in worst_leading(b).items()
                                         if isinstance(v,(int,float,str))} for b in [3,5,7,11]})
    Path('scratch-root-odd-radix-worst-stitching-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
