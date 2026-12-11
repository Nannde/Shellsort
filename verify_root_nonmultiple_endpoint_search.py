"""Bounded exhaustive search for endpoint-preserving nonmultiple refinements."""
from itertools import permutations, product
from pathlib import Path
import json


def run(a,word):
    a=list(a);n=len(a)
    for g in word:
        for i in range(g,n):
            v,j=a[i],i
            while j>=g and a[j-g]>v:
                a[j]=a[j-g];j-=g
            a[j]=v
    return tuple(a)


def main():
    rows=[]
    for n in range(3,7):
        perms=list(permutations(range(n)))
        tested=0;found=[]
        for g in range(2,n):
            target=tuple(run(x,(g,)) for x in perms)
            for L in range(1,5):
                hit=False
                for word in product(range(1,n),repeat=L):
                    if g not in word or not any(h%g for h in word):continue
                    tested+=1
                    if tuple(run(x,word) for x in perms)==target:
                        found.append(dict(g=g,word=word));hit=True;break
                if hit:break
        rows.append(dict(n=n,permutations=len(perms),tested=tested,found=found))
        assert not found
    x=(2,3,0,4,5,1)
    assert run(x,(3,))==x
    direct=run(x,(2,));helper=run(x,(5,2))
    assert direct==(0,1,2,3,5,4) and helper==(0,2,1,3,5,4)
    out=dict(status='PASS',rows=rows,conditional_counterexample=dict(input=x,prefix=[3],target=2,helper=5,direct=direct,refined=helper),
             scope='Exhaustive words of length<=4; all-size alphabet theorem is proved separately.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(out))


if __name__=='__main__':main()
