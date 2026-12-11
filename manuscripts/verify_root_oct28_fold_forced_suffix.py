"""Independent checks of forced unit gaps and entire terminal suffix replacement."""
from itertools import combinations
from pathlib import Path
import json


def action(e,word):
    total=0
    for q in word:
        d=(e+(q-1)//2)//q
        total+=abs(d);e=(-1 if d%2 else 1)*(e-q*d)
    return total


def insertion(a,word):
    a=list(a);moves=0
    for q in word:
        for i in range(q,len(a)):
            key=a[i];j=i
            while j>=q and a[j-q]>key:
                a[j]=a[j-q];j-=q;moves+=1
            a[j]=key
    return a,moves


if __name__=='__main__':
    replacements=integer_checks=literal_checks=0;examples=[]
    for mask in range(1<<10):
        word=[g for g in range(21,1,-2) if mask>>((g-3)//2)&1]+[1]
        for tail in [[3,1],[9,3,1]]:
            q=tail[0];r=q//2
            if q not in word:continue
            if action(q,word)!=1:continue
            if any(action(e,word)!=action(e,tail) for e in range(r+1)):continue
            outer=word[:word.index(q)]
            assert all(p>=2*q+1 for p in outer)
            oldtail=word[word.index(q):];replacement=outer+tail
            for e in range(-100,101):
                assert action(e,oldtail)==action(e,tail)
                assert action(e,word)==action(e,replacement);integer_checks+=1
            replacements+=1
            if oldtail!=tail and len(examples)<8:
                examples.append(dict(original=word,replaced=replacement))
                n=12
                for even in combinations(range(n),n//2):
                    x=[0]*n;x[::2]=even;x[1::2]=[v for v in range(n) if v not in even]
                    y,a=insertion(x,word);z,b=insertion(x,replacement)
                    assert y==z==list(range(n)) and a==b;literal_checks+=1
    record=dict(status='PASS',replacements=replacements,
                signed_integer_checks=integer_checks,literal_histories=literal_checks,
                examples=examples,scope='terminal move equality, not intermediate states or comparisons')
    Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({k:v for k,v in record.items() if k!='examples'}))
