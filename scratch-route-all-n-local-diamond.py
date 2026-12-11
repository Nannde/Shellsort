from itertools import permutations
from collections import Counter

def run(values,word):
    values=list(values)
    moves=0
    for gap in word:
        for i in range(gap,len(values)):
            value=values[i];j=i
            while j>=gap and values[j-gap]>value:
                values[j]=values[j-gap];j-=gap;moves+=1
            values[j]=value
    return moves

for n in range(4,10):
    differences=Counter(); examples={}
    for p in permutations(range(n)):
        if not all(p[i]<p[i+g] for g in (4,6,9) for i in range(n-g)):
            continue
        difference=run(p,(3,2,1))-run(p,(2,3,1))
        differences[difference]+=1
        examples.setdefault(difference,p)
    print(n,dict(differences),examples.get(max(differences)))
