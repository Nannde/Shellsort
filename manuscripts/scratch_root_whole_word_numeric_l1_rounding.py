"""Mutable whole-fixed-word rounding, no audits or registered writes."""
from itertools import permutations, product
from random import Random


def actual(x, word):
    y=list(x);W=C=0
    for gap in word:
        for i in range(gap,len(y)):
            value=y[i];j=i
            while j>=gap:
                C+=1
                if y[j-gap]<=value: break
                y[j]=y[j-gap];j-=gap;W+=1
            y[j]=value
    return tuple(y),W,C


def label_distance(x,y):
    n=len(x)
    assert sorted(x)==sorted(y)==list(range(n))
    sigma=[0]*n
    for a,b in zip(x,y):sigma[a]=b
    kendall=sum(sigma[a]>sigma[b] for a in range(n) for b in range(a+1,n))
    footrule=sum(abs(a-b) for a,b in zip(x,y))
    return kendall,footrule


def test():
    counts=dict(all_input_word_pairs=0,large_whole_words=0)
    for n in range(2,6):
        words=[()]+[(g,) for g in range(1,n+2)]
        words+=list(product(range(1,n+1),repeat=2))
        if n<=4:words+=list(product(range(1,n+1),repeat=3))
        states=list(permutations(range(n)))
        for word in words:
            fees={x:actual(x,word)[1:] for x in states}
            for i,x in enumerate(states):
                for y in states[i:]:
                    K,D=label_distance(x,y)
                    assert D<=2*K and K<=D
                    assert abs(fees[x][0]-fees[y][0])<=K
                    assert abs(fees[x][1]-fees[y][1])<=K
                    counts['all_input_word_pairs']+=1
    rng=Random(20261017911)
    for _ in range(1000):
        n=rng.randrange(6,70)
        x=list(range(n));rng.shuffle(x)
        y=x[:]
        for _ in range(rng.randrange(1,n)):
            a=rng.randrange(n);b=rng.randrange(n)
            y[a],y[b]=y[b],y[a]
        word=tuple(rng.randrange(1,n+4) for _ in range(rng.randrange(1,80)))
        _,Wx,Cx=actual(x,word);_,Wy,Cy=actual(y,word)
        K,D=label_distance(x,y)
        assert max(abs(Wx-Wy),abs(Cx-Cy))<=K<=D<=2*K
        counts['large_whole_words']+=1
    print(dict(**counts,scope='wholeword numeric L1 bound; no small rounding hypothesis assumed'))


if __name__=='__main__':test()
