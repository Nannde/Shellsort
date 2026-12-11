"""Independent full state graph and literal audit of optional-gap words."""
from collections import deque
from itertools import permutations,product
from pathlib import Path
import json
import random
from scratch_root_oct28_universal_matching_omission import generate,split


def closure(S,g,n):
    T=set(S)|{g}
    while True:
        U=T|{a+b for a in T for b in T if a+b<n}
        if U==T:return frozenset(T)
        T=U


def ready(S,g,n):
    return g not in S and all(t>=n or t in S for t in (2*g,3*g))


def possible(n,omit):
    omitted={omit} if isinstance(omit,int) else set(omit)
    queue=deque([frozenset({0})]);seen=set(queue)
    while queue:
        S=queue.popleft()
        if 1 in S:return True,len(seen)
        for g in range(1,n):
            if g in omitted or not ready(S,g,n):continue
            T=closure(S,g,n)
            if T not in seen:seen.add(T);queue.append(T)
    return False,len(seen)


def validate(row):
    n=row['n'];S=frozenset({0})
    for g in row['word']:
        assert ready(S,g,n)
        S=closure(S,g,n)
    assert S==frozenset(range(n)) and row['omitted'] not in row['word']
    assert row['scans']==sum(n-g for g in row['word'])
    smooth=set()
    for seed in [1]+row['split']:
        x=seed
        while x<n:
            y=x
            while y<n:smooth.add(y);y*=3
            x*=2
    assert set(row['word'])<=smooth


def literal(original,row):
    a=list(original);n=len(a);W=C=B=0
    for g in row['word']:
        assert all(a[i]<=a[i+t] for t in (2*g,3*g) for i in range(n-t))
        used=set();w=c=0
        for i in range(g,n):
            j=i
            while j>=g:
                c+=1
                if a[j-g]<=a[j]:break
                assert j-g not in used and j not in used
                used.update((j-g,j))
                a[j-g],a[j]=a[j],a[j-g];j-=g;w+=1
        b=n-g
        assert max(w,b)<=c and 2*c<=3*b and w+c+b<=3*b
        W+=w;C+=c;B+=b
    assert a==sorted(original) and B==row['scans']
    return W,C,B


def main():
    mandatory={1,2,3,4,6}
    counts=dict(exact_omission_decisions=0,constructive_words=0,
                literal_histories=0,literal_passes=0,integer_splits=0,
                exact_joint_omission_decisions=0)
    records=[];rng=random.Random(281033)
    for n in range(2,15):
        actual=[]
        for omitted in range(1,n):
            result,states=possible(n,omitted)
            assert result==(omitted not in mandatory)
            counts['exact_omission_decisions']+=1
            if not result:actual.append(omitted)
        records.append(dict(n=n,exact_mandatory=actual))
    joint=[]
    for n in range(9,17):
        feasible,states=possible(n,{8,9})
        assert feasible==(n==9)
        joint.append(dict(n=n,omit_8_and_9_possible=feasible,states=states))
        counts['exact_joint_omission_decisions']+=1
    for h in range(5,10001):
        if h==6:continue
        a,b=split(h)
        assert a+b==h and h%a and h%b
        counts['integer_splits']+=1
    for n in [6,8,9,12,17,24,49,81,128]:
        candidates=[g for g in range(1,n) if g not in mandatory]
        if n>24:candidates=candidates[:5]+candidates[-5:]
        for h in candidates:
            row=generate(n,h);validate(row);counts['constructive_words']+=1
            if n<=8:
                inputs=list(permutations(range(n)))+list(product((0,1),repeat=n))
            else:
                inputs=[list(range(n)),list(range(n-1,-1,-1)),
                        rng.sample(range(n),n),[rng.randrange(2) for _ in range(n)]]
            for original in inputs:
                literal(original,row);counts['literal_histories']+=1
                counts['literal_passes']+=len(row['word'])
    examples=[generate(16,h) for h in (5,8,9,12)]
    output=dict(status='PASS',counts=counts,finite_exact_intersections=records,joint=joint,
                examples=examples,scope='Single-gap optionality, not joint omission or improved optimum')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',counts=counts,examples=examples)))


if __name__=='__main__':main()
