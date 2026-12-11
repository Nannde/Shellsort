"""Fresh exact audit of the reachable-class Kendall-cover obstruction."""
from itertools import permutations,product
from math import comb,factorial
import json


def inv(p):
    return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))


def dnumeric(x,y):
    t=[0]*len(x)
    for a,b in zip(x,y):
        t[a]=b
    return inv(t)


def run(x,word):
    x=list(x);W=C=S=0
    for g in word:
        for i in range(g,len(x)):
            S+=1;key=x[i];j=i
            while j>=g:
                C+=1
                if x[j-g]<key:
                    break
                x[j]=x[j-g];j-=g;W+=1
            x[j]=key
    return tuple(x),W,C,S


def image_audit():
    checks=0
    for N,word in [(6,[5,4]),(6,[4,3]),(7,[6,4,3]),(7,[5,3,5])]:
        states=list(permutations(range(N)))
        image={run(x,word)[0] for x in states}
        fixed={x for x in states if all(x[i]<x[i+g]
                  for g in word for i in range(N-g))}
        assert image==fixed
        for x in fixed:
            y,W,C,S=run(x,word)
            assert y==x and W==0 and C==S==sum(N-g for g in word)
            checks+=1
    return checks


def blocks_audit():
    histories=0
    cases=[]
    for N,b,word in [(8,4,[7,5,4]),(9,3,[8,7,5,3]),(8,2,[7,5,3,2])]:
        blocks=[list(permutations(range(q*b,(q+1)*b))) for q in range(N//b)]
        size=0
        for pieces in product(*blocks):
            x=tuple(a for piece in pieces for a in piece)+tuple(range((N//b)*b,N))
            y,W,C,S=run(x,word)
            assert y==x and W==0 and C==S
            assert sum((a-i)**2 for i,a in enumerate(x))<=N*(b-1)**2
            histories+=1;size+=1
        assert size==factorial(b)**(N//b)
        cases.append(dict(N=N,b=b,word=word,reachable_block_states=size))
    return histories,cases


def balls_audit():
    checks=0;cases=[]
    for N in range(2,8):
        states=list(permutations(range(N)))
        reference=[inv(x) for x in states]
        centers=[states[0],states[-1],states[len(states)//3]]
        radii=sorted({0,1,N,N*(N-1)//4,N*(N-1)//2})
        for center in centers:
            distances=[dnumeric(center,y) for y in states]
            assert sorted(distances)==sorted(reference)
            for r in radii:
                volume=sum(d<=r for d in distances)
                assert volume<=comb(N+r,N)
                checks+=1
        cases.append(dict(N=N,arbitrary_centers=len(centers),radii=radii))
    return checks,cases


if __name__=='__main__':
    fixed=image_audit()
    histories,blocks=blocks_audit()
    ballchecks,balls=balls_audit()
    output=dict(retraction_fixedpoint_histories=fixed,
                block_original_histories=histories,block_cases=blocks,
                arbitrary_center_ball_checks=ballchecks,ball_cases=balls,
                failures=0)
    with open('scratch-agent-oct28-global-reachable-cover-audit.json','w') as f:
        json.dump(output,f,indent=2)
    print(json.dumps(output,indent=2))
