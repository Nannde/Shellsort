"""Independent literal insertion and same-original marker-position audit."""
from itertools import permutations
from math import factorial
from pathlib import Path
import json
import random
from scratch_root_oct28_marked_uniform_cost import marked_mean


def literal(x,word):
    a=list(x);W=[];C=[];R=[]
    for g in word:
        entry=a.copy();w=c=records=0
        for i in range(g,len(a)):
            if all(entry[i]<entry[j] for j in range(i-g,-1,-g)):records+=1
            key=a[i];j=i
            while j>=g:
                c+=1
                if a[j-g]<=key:break
                a[j]=a[j-g];j-=g;w+=1
            a[j]=key
        assert c==w+len(a)-g-records
        W.append(w);C.append(c);R.append(records)
    return a,W,C,R


def audit(n,word):
    result=marked_mean(n,word);sums=[[0]*len(word) for _ in range(3)]
    for x in permutations(range(n)):
        out,*costs=literal(x,word)
        if 1 in word:assert out==list(range(n))
        for target,cost in zip(sums,costs):
            for t,value in enumerate(cost):target[t]+=value
    assert sums==[result['move_numerators'],result['comparison_numerators'],
                  result['nonroot_record_numerators']]
    return result


def trajectory_audit():
    rng=random.Random(10029);checks=0
    for n in range(2,19):
        for trial in range(8):
            original=list(range(n));rng.shuffle(original)
            word=sorted(rng.sample(range(2,n),rng.randrange(n-1)),reverse=True)+[1]
            if trial==0 and n>3:word=[2,n-1,2,1]
            for v in range(n):
                x=original.copy();marker=original[v]
                low=[int(z<marker) for z in x]
                highlow=[int(z<=marker) for z in x]
                pos=v
                for g in word:
                    r=pos%g
                    predicted=r+g*sum(low[r::g])
                    contribution=sum(low[pos+g::g])
                    assert contribution==sum(x[i]<marker for i in range(pos+g,n,g))
                    x=literal(x,[g])[0]
                    for bits in [low,highlow]:
                        for residue in range(g):
                            indices=list(range(residue,n,g));count=sum(bits[i] for i in indices)
                            for j,i in enumerate(indices):bits[i]=int(j<count)
                    assert x.index(marker)==predicted
                    assert [i for i in range(n) if highlow[i]-low[i]]==[predicted]
                    assert all(highlow[i]>=low[i] for i in range(n))
                    pos=predicted;checks+=1
    return checks


if __name__=='__main__':
    cases=[]
    for n in range(2,8):
        for mask in range(1<<(n-2)):
            word=[g for g in range(n-1,1,-1) if mask>>(g-2)&1]+[1]
            cases.append((n,word))
    cases += [(8,[6,7,1]),(8,[7,6,1]),(8,[7,5,3,1]),(8,[6,4,3,1]),
              (7,[3,6,3,2,1]),(7,[6,5]),(7,[])]
    rows=[audit(*case) for case in cases]
    large=[marked_mean(12,[11,7,5,3,1]),marked_mean(12,[9,5,3,1]),
           marked_mean(16,[15,11,7,5,3,1]),marked_mean(16,[13,7,3,1])]
    trajectory_checks=trajectory_audit()
    output=dict(status='PASS',scope='exact fixed-word original-uniform costs',
                trajectory_checks=trajectory_checks,
                audited=rows,larger_exact_evaluations=large)
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',words=len(rows),
        original_permutations=sum(factorial(n) for n,_ in cases),
        marked_histories=sum(r['marked_originals'] for r in rows+large),
        trajectory_checks=trajectory_checks,
        larger_means=[dict(n=r['n'],word=r['word'],mean_total=r['mean_total']) for r in large])))
