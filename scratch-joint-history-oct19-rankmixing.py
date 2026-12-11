"""Independent numeric multiset recursion probe, not a sorting bound."""
from itertools import permutations
from fractions import Fraction
import random

def psi(word):
    return sum((Fraction(1,j-i) for i,a in enumerate(word) if a==0
                for j in range(i+1,len(word)) if word[j]==1),Fraction())

def parts(word):
    # 0=A source, 1=A sink, 2=B source, 3=B sink; numeric ascending.
    A=[i for i,x in enumerate(word) if x<2]
    B=[i for i,x in enumerate(word) if x>=2]
    h=len(A)//2
    parent=psi([1-x%2 for x in word])
    child=psi([1-word[i]%2 for i in A])+psi([1-word[i]%2 for i in B])
    late=Fraction()
    for left,right in ((A[:h],B[h:]),(B[:h],A[h:])):
        late+=psi([int(i in left) for i in sorted(left+right)])
    return parent,child,late

def main():
    rng=random.Random(19192026)
    for h in (1,2,3,4,8,16,32):
        worst=(Fraction(-10**9),None,None)
        if h<=2:
            words=set(permutations([0]*h+[1]*h+[2]*h+[3]*h))
        else:
            def sample():
                for _ in range(1000):
                    a=[0]*h+[1]*h+[2]*h+[3]*h;rng.shuffle(a);yield a
            words=sample()
        for a in words:
            p,c,l=parts(a);excess=c+l-p
            if excess>worst[0]:worst=(excess,a,(p,c,l))
        print(h,float(worst[0]),worst[1],tuple(map(float,worst[2])),flush=True)

if __name__=='__main__':main()
